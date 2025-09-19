import pytest
from rest_framework.test import APIClient
from questions.models import Question, Answer

@pytest.fixture
def  api_client():
    return APIClient()

@pytest.mark.django_db
def test_create_question(api_client):
    response = api_client.post("/api/questions/", {"text": "Первый вопрос"})
    assert response.status_code == 201
    assert Question.objects.count() == 1

@pytest.mark.django_db
def test_get_question_list(api_client):
    Question.objects.create(text='Вопрос 1')
    Question.objects.create(text='Вопрос 2')
    response = api_client.get("/api/questions/")
    assert response.status_code == 200
    assert len(response.data) == 2

@pytest.mark.django_db
def test_get_question_with_answers(api_client):
    q = Question.objects.create(text="Вопрос с ответами")
    Answer.objects.create(question=q, user_id='user1', text='Ответ 1')
    Answer.objects.create(question=q, user_id="user2", text='Ответ 2')
    response = api_client.get(f"/api/questions/{q.id}/")
    assert response.status_code == 200
    assert len(response.data['answers']) == 2

@pytest.mark.django_db
def test_delete_question_cascade_answers(api_client):
    q = Question.objects.create(text="Вопрос на удаление")
    Answer.objects.create(question=q, user_id='user1', text="Ответ")
    response = api_client.delete(f'/api/questions/{q.id}/')
    assert response.status_code == 204
    assert Question.objects.count() == 0
    assert Answer.objects.count() == 0
