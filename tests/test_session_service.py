from backend.models.consultation import ConsultationSession
from backend.services.session_service import SessionService


def test_session_survives_service_recreation(tmp_path, monkeypatch):
    monkeypatch.setenv("SAMPRAPTIAI_DATABASE_PATH", str(tmp_path / "sessions.sqlite3"))
    original = ConsultationSession(language="hi", complaint="असुविधा", region="जयपुर")
    SessionService().create(original)

    restored = SessionService().get(original.id)

    assert restored.id == original.id
    assert restored.language == "hi"
    assert restored.complaint == "असुविधा"
    assert restored.answers == {}
