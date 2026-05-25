import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'quizsite.settings')
django.setup()

from quizzes.models import Quiz, Question, MultipleChoiceAnswer, FreeTextAnswer
import json

# Limpar dados antigos
Quiz.objects.all().delete()

# Criar um quiz
quiz = Quiz.objects.create(name='Python Basics')

# Criar pergunta 1 - Múltipla escolha
q1 = Question.objects.create(quiz=quiz, prompt='What is Python?')
choices1 = ['A high-level programming language', 'A type of snake', 'A web browser']
mca1 = MultipleChoiceAnswer.objects.create(
    question=q1,
    correct_answer='A high-level programming language',
    choices=json.dumps(choices1)
)

# Criar pergunta 2 - Múltipla escolha
q2 = Question.objects.create(quiz=quiz, prompt='What is the correct way to create a list in Python?')
choices2 = ['my_list = []', 'my_list = ()', 'my_list = {}']
mca2 = MultipleChoiceAnswer.objects.create(
    question=q2,
    correct_answer='my_list = []',
    choices=json.dumps(choices2)
)

# Criar pergunta 3 - Texto livre
q3 = Question.objects.create(quiz=quiz, prompt='What is the output of print(2 + 2)?')
fta = FreeTextAnswer.objects.create(
    question=q3,
    correct_answer='4',
    case_sensitive=False
)

print('✓ Quiz "Python Basics" criado com 3 perguntas!')
print(f'  - Pergunta 1: Múltipla escolha')
print(f'  - Pergunta 2: Múltipla escolha')
print(f'  - Pergunta 3: Texto livre')
