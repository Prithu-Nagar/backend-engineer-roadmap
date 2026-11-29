# News Feed Architecture

## Components

- **API layer:** Flask routes handle authentication, profiles, follows, posts,
  and feed retrieval.
- **Authentication:** HMAC-signed bearer tokens identify the caller. Passwords
  are stored as salted scrypt hashes.
- **Persistence:** SQLite stores users, directed follow edges, and posts.
  Foreign keys cascade when a user is removed.
- **Feed query:** A caller's own posts and posts from followed accounts are
  selected in one query and ordered newest-first with a stable post-ID
  tie-breaker.

## Data model

```text
users
  id (PK)
  username (UNIQUE, case-insensitive)
  password_salt
  password_hash
  bio
  created_at

follows
  follower_id (PK, FK -> users.id)
  followed_id (PK, FK -> users.id)
  created_at
  CHECK follower_id != followed_id

posts
  id (PK)
  author_id (FK -> users.id)
  body
  created_at
```

The composite primary key on `follows` prevents duplicate edges. An additional
index on `(followed_id, follower_id)` supports follower lookups. Posts have
indexes for author timelines and `(created_at DESC, id DESC)` feed ordering.

## Request flows

1. Registration validates the username/password and persists a salted password
   hash.
2. Login verifies the password and returns a signed, one-hour bearer token.
3. Follow/unfollow operations use the authenticated user as `follower_id`;
   clients cannot nominate another follower.
4. Post creation derives `author_id` from the authenticated identity.
5. Post retrieval returns the selected post to an authenticated user.
6. Feed retrieval selects the caller's posts and posts by followed accounts.
7. The feed orders by creation time descending and then post ID descending,
   providing deterministic tie-breaking. A versioned opaque cursor carries the
   last `(created_at, id)` pair; the next page uses a strict older-than predicate
   and fetches one extra row to determine whether another page exists.

## Current milestone boundary

The News Feed MVP now includes persistent users, directed follow relationships,
post creation/retrieval, feed assembly, and cursor pagination. Ranking is a
deterministic newest-first baseline, not a relevance or engagement model.

## Consistency and security

- Each mutation runs in an explicit transaction.
- Foreign keys and uniqueness constraints enforce relationship integrity.
- SQL parameters are bound rather than interpolated.
- All social graph, content, and feed endpoints require authentication.
- Users cannot follow themselves or create content on behalf of another user.

## Limitations

This is a single-process Flask/SQLite MVP. It does not implement relevance or
engagement ranking, likes, comments, media uploads, notifications, content
moderation, block lists, search, token revocation, or distributed caching.
Cursor pagination is deterministic for its ordering keys but does not provide
a cross-request database snapshot.
