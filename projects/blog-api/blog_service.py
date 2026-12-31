"""Domain layer for the Blog API MVP.

All writes go through :class:`BlogService` so the HTTP layer stays thin. The
service works against one request-scoped SQLAlchemy session and relies on the
caller (or the request-scoped dependency) to commit/rollback.
"""

from __future__ import annotations

import re
import unicodedata
from datetime import UTC, datetime

from blog_models import Author, Comment, Post, Tag
from blog_security import (
    create_access_token,
    decode_access_token,
    hash_password,
    verify_password,
)
from sqlalchemy import or_
from sqlalchemy.orm import Session


class AuthorAlreadyExistsError(Exception):
    """Raised when a username is already taken."""


class UnknownUserError(Exception):
    """Raised when a username has no registered author."""


class InvalidCredentialsError(Exception):
    """Raised when the password does not match the author."""


class PostNotFoundError(Exception):
    """Raised when a post id does not exist."""


class ForbiddenError(Exception):
    """Raised when an author touches a post they do not own."""


class UnpublishedPostError(Exception):
    """Raised when a public-only operation targets an unpublished post."""


USERNAME_RE = re.compile(r"^[a-z0-9._-]{3,80}$")
TAG_RE = re.compile(r"^[\w. -]{1,50}$")


def _validate_username(username: str) -> str:
    username = username.strip().lower()
    if not USERNAME_RE.match(username):
        raise ValueError(
            "Username must be 3-80 characters: lowercase letters, digits, '.' , '-' or '_'."
        )
    return username


def slugify(title: str) -> str:
    """Turn a title into a URL-safe, unique-by-construction slug stem."""
    normalized = (
        unicodedata.normalize("NFKD", title).encode("ascii", "ignore").decode("ascii")
    )
    slug = re.sub(r"[^a-z0-9]+", "-", normalized.lower()).strip("-")
    return slug or "post"


class BlogService:
    """Author, post, tag, and comment operations against one session."""

    def __init__(self, session: Session, *, jwt_secret: str) -> None:
        self.session = session
        self.jwt_secret = jwt_secret

    # ----- authors --------------------------------------------------------

    def create_author(self, *, username: str, password: str) -> Author:
        username = _validate_username(username)
        if not 12 <= len(password) <= 128:
            raise ValueError("Password must be 12-128 characters.")
        if self.get_author_by_username(username) is not None:
            raise AuthorAlreadyExistsError(username)
        digest, salt = hash_password(password)
        author = Author(
            username=username,
            password_hash=digest,
            salt=salt,
        )
        self.session.add(author)
        self.session.flush()
        return author

    def get_author_by_username(self, username: str) -> Author | None:
        username = _validate_username(username)
        return self.session.query(Author).filter_by(username=username).first()

    def authenticate(self, *, username: str, password: str) -> Author:
        author = self.get_author_by_username(username)
        if author is None:
            raise UnknownUserError(username)
        if not verify_password(password, author.password_hash, author.salt):
            raise InvalidCredentialsError(username)
        return author

    def issue_access_token(self, author: Author, *, ttl_minutes: int = 60) -> str:
        return create_access_token(
            author.id,
            username=author.username,
            secret=self.jwt_secret,
            ttl_minutes=ttl_minutes,
        )

    def author_for_access_token(self, token: str) -> Author:
        payload = decode_access_token(token, secret=self.jwt_secret)
        author = self.session.get(Author, int(payload["sub"]))
        if author is None:
            raise UnknownUserError(payload["sub"])
        return author

    # ----- posts ----------------------------------------------------------

    def create_post(
        self,
        author: Author,
        *,
        title: str,
        body: str,
        tags: list[str] | None = None,
        published: bool = True,
    ) -> Post:
        title = title.strip()
        body = body.strip()
        if not 3 <= len(title) <= 200:
            raise ValueError("Title must be 3-200 characters.")
        if len(body) < 10:
            raise ValueError("Body must be at least 10 characters.")
        post = Post(
            author_id=author.id,
            title=title,
            slug=self._unique_slug(slugify(title)),
            body=body,
            published=published,
        )
        self.session.add(post)
        self._attach_tags(post, tags or [])
        self.session.flush()
        return post

    def _unique_slug(self, stem: str) -> str:
        taken = {
            row[0]
            for row in self.session.query(Post.slug)
            .filter(or_(Post.slug == stem, Post.slug.like(f"{stem}-%")))
            .all()
        }
        if stem not in taken:
            return stem
        suffix = 2
        while f"{stem}-{suffix}" in taken:
            suffix += 1
        return f"{stem}-{suffix}"

    def _attach_tags(self, post: Post, tags: list[str] | None) -> None:
        cleaned: list[str] = []
        for raw in tags or []:
            name = str(raw).strip().lower()
            if not TAG_RE.match(name):
                raise ValueError(
                    "Each tag must be 1-50 characters of letters, digits, '.', '-', '_'."
                )
            if name not in cleaned:
                cleaned.append(name)
        if len(cleaned) > 10:
            raise ValueError("At most 10 tags per post.")
        resolved = []
        for name in cleaned:
            tag = self.session.query(Tag).filter_by(name=name).first()
            if tag is None:
                tag = Tag(name=name)
                self.session.add(tag)
                self.session.flush()
            resolved.append(tag)
        post.tags = resolved

    def get_post(self, post_id: int, *, viewer: Author | None) -> Post:
        post = self.session.get(Post, post_id)
        if post is None:
            raise PostNotFoundError(post_id)
        if not post.published and (viewer is None or viewer.id != post.author_id):
            # A draft is visible only to its owner; everyone else sees 404.
            raise PostNotFoundError(post_id)
        return post

    def list_posts(self, *, tag_name: str | None = None) -> list[Post]:
        query = self.session.query(Post).filter(Post.published.is_(True))
        if tag_name:
            tag = (
                self.session.query(Tag).filter_by(name=tag_name.strip().lower()).first()
            )
            if tag is None:
                return []
            query = query.filter(Post.tags.any(Tag.id == tag.id))
        return query.order_by(Post.created_at.desc()).all()

    def update_post(
        self,
        author: Author,
        post_id: int,
        *,
        title: str | None = None,
        body: str | None = None,
        tags: list[str] | None = None,
        published: bool | None = None,
    ) -> Post:
        post = self._owned_post(author, post_id)
        if title is not None:
            title = title.strip()
            if not 3 <= len(title) <= 200:
                raise ValueError("Title must be 3-200 characters.")
            post.title = title
        if body is not None:
            body = body.strip()
            if len(body) < 10:
                raise ValueError("Body must be at least 10 characters.")
            post.body = body
        if published is not None:
            post.published = published
        if tags is not None:
            post.tags = []
            self._attach_tags(post, tags)
        post.updated_at = datetime.now(UTC)
        return post

    def delete_post(self, author: Author, post_id: int) -> None:
        post = self._owned_post(author, post_id)
        # Comments reference the post with a foreign key, so they must go first.
        self.session.query(Comment).filter(Comment.post_id == post_id).delete()
        self.session.delete(post)
        self.session.flush()

    def _owned_post(self, author: Author, post_id: int) -> Post:
        post = self.session.get(Post, post_id)
        if post is None:
            raise PostNotFoundError(post_id)
        if post.author_id != author.id:
            raise ForbiddenError(post_id)
        return post

    # ----- comments -------------------------------------------------------

    def add_comment(
        self,
        post_id: int,
        *,
        body: str,
        display_name: str = "",
        author: Author | None = None,
    ) -> Comment:
        post = self.session.get(Post, post_id)
        if post is None or not post.published:
            raise UnpublishedPostError(post_id)
        body = body.strip()
        if not 1 <= len(body) <= 2000:
            raise ValueError("Comment must be 1-2000 characters.")
        name = display_name.strip() or (author.username if author else "")
        if len(name) > 80:
            raise ValueError("Display name must be at most 80 characters.")
        comment = Comment(
            post_id=post_id,
            author_id=author.id if author else None,
            display_name=name,
            body=body,
        )
        self.session.add(comment)
        self.session.flush()
        return comment

    def list_comments(self, post_id: int) -> list[Comment]:
        return (
            self.session.query(Comment)
            .filter(Comment.post_id == post_id)
            .order_by(Comment.created_at.asc())
            .all()
        )

    # ----- payloads -------------------------------------------------------

    @staticmethod
    def author_payload(author: Author) -> dict:
        return {
            "id": author.id,
            "username": author.username,
            "created_at": author.created_at.isoformat(),
        }

    @staticmethod
    def comment_payload(comment: Comment) -> dict:
        return {
            "id": comment.id,
            "display_name": comment.display_name,
            "body": comment.body,
            "created_at": comment.created_at.isoformat(),
        }

    def post_payload(self, post: Post) -> dict:
        return {
            "id": post.id,
            "author": self.author_payload(self.session.get(Author, post.author_id)),
            "title": post.title,
            "slug": post.slug,
            "body": post.body,
            "published": post.published,
            "tags": [tag.name for tag in sorted(post.tags, key=lambda t: t.name)],
            "created_at": post.created_at.isoformat(),
            "updated_at": post.updated_at.isoformat() if post.updated_at else None,
        }
