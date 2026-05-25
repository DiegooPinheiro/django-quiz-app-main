# Quick Start

## Começar

```bash
cd src
python manage.py runserver
```

Abra http://127.0.0.1:8000

## Fazer login

Username: admin  
Senha: admin

Ou criar conta em /register/

## Rodar testes

```bash
python -m pytest tests/test_simple.py -v
```

31 testes cobrindo login, logout, registro, navegação, admin, quizzes e sessão.

## Funcionalidades

- Login e logout
- Registro de novo usuário
- Perfil do usuário
- Sistema de quizzes
- Painel admin
- Navegação entre páginas

## Se der erro

Porta em uso:
```bash
python manage.py runserver 8001
```

Banco de dados com problema:
```bash
rm db.sqlite3
python manage.py migrate
```

## Mais informações

[README_INICIO.md](./README_INICIO.md) - Visão geral  
[RELATORIO_TESTES.md](./RELATORIO_TESTES.md) - Documentação técnica  
[GUIA_TESTES_PRATICO.md](./GUIA_TESTES_PRATICO.md) - Como criar testes
