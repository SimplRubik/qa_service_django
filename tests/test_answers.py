import pytest
from rest_framework.test import APIClient
from questions.models import Question, Answer

@pytest.fixture
def api_client():
    return APIClient()

@pytest.mark.django_db
def test_create_answer(api_client):
    q = Question.objects.create(text="Вопрос")
    response = api_client.post(f"/api/questions/{q.id}/answers/", {
        "user_id": "user1",
        "text": "Ответ"
    })
    assert response.status_code == 201
    assert Answer.objects.count() == 1

@pytest.mark.django_db
def test_create_answer_nonexistent_question(api_client):
    response = api_client.post("/api/questions/999/answers/", {
        'user_id': 'user1',
        'text': 'Ответ'
    })
    assert response.status_code == 404

@pytest.mark.django_db
def test_delete_answer(api_client):
    q = Question.objects.create(text='Вопрос')
    a = Answer.objects.create(question=q, user_id='user1', text='Ответ')
    response = api_client.delete(f'/api/answers/{a.id}/')
    assert response.status_code == 204
    assert Answer.objects.count() == 0