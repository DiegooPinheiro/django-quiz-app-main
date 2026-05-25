import pytest
from django.contrib.auth.models import User
from quizzes.models import Quiz, Question, MultipleChoiceAnswer, FreeTextAnswer
import json


@pytest.fixture
def test_user(db):
    """Fixture que cria um usuário de teste"""
    user = User.objects.create_user(
        username='testuser',
        email='test@example.com',
        password='testpass123'
    )
    return user


@pytest.fixture
def admin_user(db):
    """Fixture que cria um usuário admin"""
    admin = User.objects.create_superuser(
        username='admin',
        email='admin@example.com',
        password='adminpass123'
    )
    return admin


@pytest.fixture
def quiz_data(db):
    """Fixture que cria dados de teste para quizzes"""
    quiz = Quiz.objects.create(name='Test Quiz')
    
    q1 = Question.objects.create(quiz=quiz, prompt='Test Question 1?')
    MultipleChoiceAnswer.objects.create(
        question=q1,
        correct_answer='Option A',
        choices=json.dumps(['Option A', 'Option B', 'Option C'])
    )
    
    q2 = Question.objects.create(quiz=quiz, prompt='What is 2+2?')
    FreeTextAnswer.objects.create(
        question=q2,
        correct_answer='4',
        case_sensitive=False
    )
    
    return quiz

