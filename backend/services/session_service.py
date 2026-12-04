"""Persistent SQLite storage for consultation sessions."""

import json
import sqlite3
from datetime import datetime, timezone
from uuid import UUID

from backend.database.database import connect
from backend.models.consultation import ConsultationSession


class SessionNotFoundError(LookupError):
    """Raised when a consultation id does not exist."""


class SessionService:
    def __init__(self) -> None:
        self.initialize()

    @staticmethod
    def initialize() -> None:
        with connect() as connection:
            connection.execute(
                """CREATE TABLE IF NOT EXISTS consultations (
                    id TEXT PRIMARY KEY,
                    payload TEXT NOT NULL,
                    created_at TEXT NOT NULL,
                    updated_at TEXT NOT NULL
                )"""
            )

    def create(self, session: ConsultationSession) -> ConsultationSession:
        payload = session.model_dump_json()
        with connect() as connection:
            connection.execute(
                "INSERT INTO consultations (id, payload, created_at, updated_at) VALUES (?, ?, ?, ?)",
                (str(session.id), payload, session.created_at.isoformat(), session.updated_at.isoformat()),
            )
        return session

    def get(self, session_id: UUID) -> ConsultationSession:
        with connect() as connection:
            row = connection.execute(
                "SELECT payload FROM consultations WHERE id = ?", (str(session_id),)
            ).fetchone()
        if row is None:
            raise SessionNotFoundError(str(session_id))
        return ConsultationSession.model_validate_json(row["payload"])

    def update(self, session: ConsultationSession) -> ConsultationSession:
        session.updated_at = datetime.now(timezone.utc)
        payload = session.model_dump_json()
        with connect() as connection:
            cursor = connection.execute(
                "UPDATE consultations SET payload = ?, updated_at = ? WHERE id = ?",
                (payload, session.updated_at.isoformat(), str(session.id)),
            )
        if cursor.rowcount == 0:
            raise SessionNotFoundError(str(session.id))
        return session

    def count(self) -> int:
        with connect() as connection:
            return int(connection.execute("SELECT COUNT(*) FROM consultations").fetchone()[0])
