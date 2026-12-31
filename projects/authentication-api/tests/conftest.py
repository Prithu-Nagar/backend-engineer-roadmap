"""Shared fixtures for the Authentication API test suite."""

from __future__ import annotations

import sys
from pathlib import Path

import pytest
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

PROJECT_DIR = Path(__file__).resolve().parents[1]
if str(PROJECT_DIR) not in sys.path:
    sys.path.insert(0, str(PROJECT_DIR))

from auth_models import Base
from auth_service import AuthService

SECRET = "test-secret-0123456789abcdef0123456789"


@pytest.fixture()
def session():
    engine = create_engine("sqlite://")
    Base.metadata.create_all(engine)
    factory = sessionmaker(bind=engine)
    with factory() as db:
        yield db
    engine.dispose()


@pytest.fixture()
def service(session) -> AuthService:
    return AuthService(session, jwt_secret=SECRET)


@pytest.fixture()
def registered_user(service, session):
    user = service.register_user(username="alice", password="password-one-123")
    session.commit()
    return user
