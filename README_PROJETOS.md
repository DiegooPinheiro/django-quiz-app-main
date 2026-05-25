# Django Quiz App

Sistema de quizzes desenvolvido em Django com autenticação de usuários e testes automatizados.

## Como usar

```bash
cd src
python manage.py runserver
```

Abra http://127.0.0.1:8000 no navegador.

## Fazer login

Username: admin  
Senha: admin

Ou criar uma conta em /register/

## Rodar testes

```bash
python -m pytest tests/test_simple.py -v
```

31 testes no total cobrindo autenticação, navegação, admin e funcionalidades do sistema.

## Funcionalidades

- Login e logout
- Registro de novo usuário com validação
- Perfil do usuário
- Sistema de quizzes com múltiplas perguntas
- Painel administrativo
- Navegação entre páginas

## Estrutura

```
src/
├── quizzes/
│   ├── auth_views.py (views de autenticação)
│   ├── models.py (Quiz, Question, Answer)
│   ├── templates/
│   │   ├── quizzes/ (templates de quizzes)
│   │   └── registration/ (login, register, profile)
│   └── tests/ (testes unitários)
├── manage.py
└── requirements.txt

tests/
├── conftest.py (fixtures)
├── test_auth.py (13 testes)
├── test_functionality.py (18 testes)
└── test_simple.py (18 testes)
```

## Testes

- 6 testes de login
- 3 de logout
- 8 de registro
- 7 de navegação
- 4 de admin
- 6 de quizzes
- 3 de gerenciamento de sessão

## Se der erro

Porta 8000 já em uso:
```bash
python manage.py runserver 8001
```

Banco de dados com problema:
```bash
rm db.sqlite3
python manage.py migrate
```

## Documentação

Ver [QUICK_START.md](./QUICK_START.md) para começar rápido.

Ver [RELATORIO_TESTES.md](./RELATORIO_TESTES.md) para detalhes técnicos dos testes.

Ver [GUIA_TESTES_PRATICO.md](./GUIA_TESTES_PRATICO.md) para exemplos práticos de como criar novos testes.
