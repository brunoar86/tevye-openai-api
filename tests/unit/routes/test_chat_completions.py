from fastapi.testclient import TestClient
from tevye_openai_api.app.routes.chat_completions import router
from tevye_openai_api.app.main import app

app.include_router(router)

client = TestClient(app)


def test_chat_completion_success(monkeypatch):
    class MockChatCompletion:
        async def request(self, input):
            return {"response": "This is a mock response"}

    monkeypatch.setattr(
        "tevye_openai_api.app.routes.chat_completions.chat",
        MockChatCompletion()
    )

    payload = {
        "model": "gpt-4o-mini",
        "messages": [
            {"role": "user", "content": "Hello!"}
        ]
    }

    response = client.post("/chat/completion", json=payload)
    assert response.status_code == 200
    assert response.json() == {"response": "This is a mock response"}
