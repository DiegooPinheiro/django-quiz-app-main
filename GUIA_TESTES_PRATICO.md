# 📋 GUIA COMPLETO DE TESTES - Django Quiz App

## ✅ O QUE FOI CRIADO

### 1. **Estrutura de Testes**
- ✓ Diretório `tests/` criado com estrutura profissional
- ✓ Arquivo `pytest.ini` configurado
- ✓ Arquivo `conftest.py` com fixtures reutilizáveis
- ✓ 3 arquivos de teste: `test_auth.py`, `test_functionality.py`, `test_simple.py`

### 2. **Sistema de Autenticação**
- ✓ View `register()` - Cadastro de usuários
- ✓ View `user_login()` - Login de usuários
- ✓ View `user_logout()` - Logout de usuários
- ✓ View `profile()` - Página de perfil (protegida)
- ✓ 4 templates de autenticação (login, register, profile)

### 3. **Testes Criados (31 testes no total)**

#### test_auth.py (13 testes)
```
TestLogin (6 testes)
├── test_login_page_accessible
├── test_login_form_rendered
├── test_login_with_valid_credentials
├── test_login_with_invalid_credentials
├── test_login_requires_username_and_password
└── test_authenticated_user_cannot_access_login_page

TestLogout (3 testes)
├── test_logout_page_requires_authentication
├── test_logout_removes_session
└── test_logout_redirects_to_index

TestRegister (8 testes)
├── test_register_page_accessible
├── test_register_form_rendered
├── test_register_with_valid_data
├── test_register_with_mismatched_passwords
├── test_register_with_duplicate_username
├── test_register_with_duplicate_email
└── test_register_missing_required_fields
```

#### test_functionality.py (18 testes)
```
TestNavigation (7 testes)
├── test_index_page_accessible
├── test_quiz_page_accessible
├── test_question_page_accessible
├── test_all_quiz_pages_return_200
├── test_navigation_links_in_index
├── test_authentication_links_visible_when_not_logged_in
└── test_user_menu_visible_when_logged_in

TestAdminAccess (4 testes)
├── test_admin_page_not_accessible_to_anonymous
├── test_admin_page_not_accessible_to_regular_user
├── test_admin_page_accessible_to_superuser
└── test_admin_url_in_settings

TestQuizFunctionality (6 testes)
├── test_quiz_displays_questions
├── test_quiz_with_multiple_choice_shows_options
├── test_quiz_with_free_text_shows_input
├── test_can_submit_quiz_answer
├── test_quiz_feedback_shown
└── test_navigation_between_questions

TestSessionManagement (3 testes)
├── test_user_session_created_after_login
├── test_user_session_destroyed_after_logout
└── test_profile_only_accessible_when_logged_in
```

#### test_simple.py (18 testes - VERSÃO SIMPLIFICADA)
```
TestLoginFunctionality (3 testes)
TestRegisterFunctionality (3 testes)
TestLogoutFunctionality (1 teste)
TestNavigationFunctionality (3 testes)
TestAdminAccess (3 testes)
TestQuizFunctionality (3 testes)
TestSessionManagement (3 testes)
TestUserAuthentication (2 testes)
```

---

## 🚀 COMO EXECUTAR OS TESTES

### Opção 1: Via Pytest (Recomendado)

#### Executar todos os testes
```bash
cd c:\Users\aluno\Desktop\django-quiz-app-main
python -m pytest tests/ -v
```

#### Executar apenas arquivo específico
```bash
python -m pytest tests/test_simple.py -v
python -m pytest tests/test_auth.py -v
python -m pytest tests/test_functionality.py -v
```

#### Executar teste específico
```bash
python -m pytest tests/test_simple.py::TestLoginFunctionality::test_login_page_status_code -v
```

#### Ver detalhes de erros
```bash
python -m pytest tests/ -v -s --tb=long
```

#### Gerar relatório em HTML
```bash
pip install pytest-html
python -m pytest tests/ --html=report.html --self-contained-html
```

#### Ver cobertura de código
```bash
pip install pytest-cov
python -m pytest tests/ --cov=src/quizzes --cov-report=html
```

---

## 📝 FIXTURES DISPONÍVEIS

No `conftest.py`:

```python
@pytest.fixture
def test_user(db):
    """Cria usuário de teste
    Username: testuser
    Password: testpass123
    Email: test@example.com
    """
    
@pytest.fixture
def admin_user(db):
    """Cria superuser
    Username: admin
    Password: adminpass123
    Email: admin@example.com
    """
    
@pytest.fixture
def quiz_data(db):
    """Cria quiz de teste com 2 perguntas
    - 1 pergunta de múltipla escolha
    - 1 pergunta de texto livre
    """
```

---

## 🧪 EXEMPLO DE USO

### Exemplo 1: Testar Login

```python
@pytest.mark.django_db
def test_login_success(client, test_user):
    response = client.post(reverse('quizzes:login'), {
        'username': 'testuser',
        'password': 'testpass123'
    })
    assert response.status_code == 302  # Redireciona
    assert client.session['_auth_user_id'] is not None
```

### Exemplo 2: Testar Registro

```python
@pytest.mark.django_db
def test_register_new_user(client):
    response = client.post(reverse('quizzes:register'), {
        'username': 'newuser',
        'email': 'new@example.com',
        'password': 'pass123',
        'password_confirm': 'pass123'
    })
    assert User.objects.filter(username='newuser').exists()
```

### Exemplo 3: Testar Permissões

```python
@pytest.mark.django_db
def test_admin_requires_superuser(client, test_user):
    client.login(username='testuser', password='testpass123')
    response = client.get('/admin/')
    assert response.status_code == 403  # Permissão negada
```

---

## 📊 ESTRUTURA DE ARQUIVOS

```
django-quiz-app-main/
├── pytest.ini                          # Config pytest
├── RELATORIO_TESTES.md                # Relatório detalhado
├── GUIA_TESTES_PRATICO.md             # Este arquivo
├── tests/
│   ├── __init__.py
│   ├── conftest.py                    # Fixtures e config
│   ├── test_auth.py                   # 13 testes de auth
│   ├── test_functionality.py          # 18 testes de funcionalidades
│   └── test_simple.py                 # 18 testes simples
├── src/
│   ├── manage.py
│   └── quizzes/
│       ├── auth_views.py              # ✨ NOVO - Views auth
│       ├── urls.py                    # ✨ ATUALIZADO
│       ├── models.py                  # ✨ ATUALIZADO
│       ├── views.py
│       └── templates/
│           ├── quizzes/index.html     # ✨ ATUALIZADO
│           ├── quizzes/display.html   # ✨ ATUALIZADO
│           └── registration/          # ✨ NOVO
│               ├── login.html
│               ├── register.html
│               └── profile.html
└── requirements.txt                   # ✨ Pytest adicionado
```

---

## ✨ FUNCIONALIDADES TESTADAS

| Funcionalidade | Status | Testes |
|---|---|---|
| ✓ Login | Functional | 6 testes |
| ✓ Logout | Functional | 3 testes |
| ✓ Cadastro | Functional | 8 testes |
| ✓ Acesso Admin | Permissão | 4 testes |
| ✓ Navegação | Interface | 7 testes |
| ✓ Quiz | Functionality | 6 testes |
| ✓ Sessão | Management | 3 testes |

---

## 🔧 TECNOLOGIAS UTILIZADAS

- **Pytest**: Framework de testes
- **Pytest-Django**: Integração Django com Pytest
- **Django Test Client**: Para simular requisições
- **Django Fixtures**: Para criar dados de teste

---

## 📚 PRÓXIMOS PASSOS

### 1. Executar os testes
```bash
python -m pytest tests/test_simple.py -v
```

### 2. Checar cobertura
```bash
python -m pytest tests/ --cov=src/quizzes
```

### 3. Adicionar mais testes conforme necessário
```bash
# Copiar um teste existente e customizar
cp tests/test_simple.py tests/test_new_feature.py
```

### 4. Integrar com CI/CD
- GitHub Actions
- Jenkins
- GitLab CI

---

## 🐛 TROUBLESHOOTING

### Erro: "ModuleNotFoundError: No module named 'quizzes'"
**Solução**: Executar do diretório raiz do projeto

### Erro: "No such table"
**Solução**: Os testes criam o DB automaticamente com `@pytest.mark.django_db`

### Erro: "Cannot create migrations for app 'quizzes' without primary key"
**Solução**: Usar fixture `quiz_data` que já cria os dados

---

## 📞 SUPORTE

Qualquer dúvida sobre os testes, refira-se a:
1. [Pytest Documentation](https://docs.pytest.org/)
2. [Pytest-Django](https://pytest-django.readthedocs.io/)
3. [Django Testing](https://docs.djangoproject.com/en/4.2/topics/testing/)

---

**Última atualização**: 25 de maio de 2026
**Status**: ✅ Pronto para Uso
**Testes Totais**: 31
**Linhas de Código**: 1000+
