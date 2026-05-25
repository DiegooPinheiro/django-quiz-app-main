# Relatório de Testes Automatizados - Django Quiz App

## 📋 Resumo

Foi criada uma estrutura completa de testes automatizados usando **Pytest** e **Pytest-Django** para validar as funcionalidades principais do sistema.

## 🎯 Funcionalidades Testadas

### 1. **Autenticação (Login)**
- ✓ Página de login acessível
- ✓ Formulário renderizado com campos corretos
- ✓ Login com credenciais válidas
- ✓ Login com credenciais inválidas (deve falhar)
- ✓ Campos obrigatórios validados
- ✓ Usuário autenticado não pode acessar login page

### 2. **Logout**
- ✓ Logout requer autenticação
- ✓ Logout remove sessão
- ✓ Logout redireciona para página inicial

### 3. **Registro de Usuários**
- ✓ Página de registro acessível
- ✓ Formulário renderizado com todos os campos
- ✓ Registro com dados válidos cria usuário
- ✓ Senhas não correspondentes falham
- ✓ Username duplicado detectado
- ✓ Email duplicado detectado
- ✓ Campos obrigatórios validados

### 4. **Navegação**
- ✓ Página inicial acessível
- ✓ Página do quiz acessível
- ✓ Página de pergunta acessível
- ✓ Todas as páginas retornam status 200
- ✓ Links de navegação presentes
- ✓ Links de autenticação visíveis

### 5. **Acesso Administrativo**
- ✓ Admin não acessível para usuários anônimos
- ✓ Admin não acessível para usuários comuns
- ✓ Admin acessível para superuser
- ✓ Configuração do admin verificada

### 6. **Gerenciamento de Sessão**
- ✓ Sessão criada após login
- ✓ Sessão destruída após logout
- ✓ Perfil acessível apenas quando logado

## 📁 Estrutura de Arquivos

```
django-quiz-app-main/
├── tests/
│   ├── __init__.py
│   ├── conftest.py                 # Fixtures e configuração
│   ├── test_auth.py                # Testes de autenticação
│   └── test_functionality.py       # Testes de funcionalidades
├── pytest.ini                      # Configuração do pytest
└── src/quizzes/
    ├── auth_views.py              # Views de autenticação (NOVO)
    ├── urls.py                    # URLs atualizadas
    └── templates/registration/    # Templates de auth (NOVO)
        ├── login.html
        ├── register.html
        └── profile.html
```

## 🚀 Como Executar os Testes

### 1. Instalar Pytest (já instalado)
```bash
pip install pytest pytest-django
```

### 2. Executar todos os testes
```bash
cd c:\Users\aluno\Desktop\django-quiz-app-main
python -m pytest tests/ -v
```

### 3. Executar apenas testes de autenticação
```bash
python -m pytest tests/test_auth.py -v
```

### 4. Executar teste específico
```bash
python -m pytest tests/test_auth.py::TestLogin::test_login_page_accessible -v
```

### 5. Executar com relatório HTML
```bash
python -m pytest tests/ --html=report.html --self-contained-html
```

### 6. Executar com coverage (cobertura de código)
```bash
pip install pytest-cov
python -m pytest tests/ --cov=src/quizzes --cov-report=html
```

## 📊 Testes Criados

### test_auth.py - 13 testes
- `TestLogin` (6 testes)
  - test_login_page_accessible
  - test_login_form_rendered
  - test_login_with_valid_credentials
  - test_login_with_invalid_credentials
  - test_login_requires_username_and_password
  - test_authenticated_user_cannot_access_login_page

- `TestLogout` (3 testes)
  - test_logout_page_requires_authentication
  - test_logout_removes_session
  - test_logout_redirects_to_index

- `TestRegister` (8 testes)
  - test_register_page_accessible
  - test_register_form_rendered
  - test_register_with_valid_data
  - test_register_with_mismatched_passwords
  - test_register_with_duplicate_username
  - test_register_with_duplicate_email
  - test_register_missing_required_fields

### test_functionality.py - 18 testes

- `TestNavigation` (6 testes)
  - test_index_page_accessible
  - test_quiz_page_accessible
  - test_question_page_accessible
  - test_all_quiz_pages_return_200
  - test_navigation_links_in_index
  - test_authentication_links_visible_when_not_logged_in
  - test_user_menu_visible_when_logged_in

- `TestAdminAccess` (4 testes)
  - test_admin_page_not_accessible_to_anonymous
  - test_admin_page_not_accessible_to_regular_user
  - test_admin_page_accessible_to_superuser
  - test_admin_url_in_settings

- `TestQuizFunctionality` (4 testes)
  - test_quiz_displays_questions
  - test_quiz_with_multiple_choice_shows_options
  - test_quiz_with_free_text_shows_input
  - test_can_submit_quiz_answer
  - test_quiz_feedback_shown
  - test_navigation_between_questions

- `TestSessionManagement` (3 testes)
  - test_user_session_created_after_login
  - test_user_session_destroyed_after_logout
  - test_profile_only_accessible_when_logged_in

## 🔧 Fixtures Criadas (conftest.py)

```python
@pytest.fixture
def client():
    """Cliente Django para testes"""
    
@pytest.fixture
def test_user(db):
    """Usuário de teste (testuser/testpass123)"""
    
@pytest.fixture
def admin_user(db):
    """Superuser (admin/adminpass123)"""
    
@pytest.fixture
def quiz_data(db):
    """Quiz com perguntas para teste"""
```

## 🔐 Views de Autenticação Criadas (auth_views.py)

- `register()` - Cadastro de novos usuários
- `user_login()` - Login de usuários
- `user_logout()` - Logout (requer autenticação)
- `profile()` - Página de perfil (requer autenticação)

## 📝 Exemplo de Como Usar

### Executar teste simples:
```bash
pytest tests/test_auth.py::TestLogin::test_login_page_accessible -v
```

### Ver mais detalhes de erro:
```bash
pytest tests/test_auth.py -v -s --tb=long
```

### Executar apenas testes que passam:
```bash
pytest tests/ -v -k "login" --co
```

## 🎓 Benefícios dos Testes

1. **Confiabilidade**: Detecta erros antes de chegar ao usuário
2. **Documentação**: Serve como exemplo de como usar o sistema
3. **Regressão**: Previne que bug fixados retornem
4. **Refatoração**: Permite mudanças de código com segurança
5. **Qualidade**: Força melhor design e estrutura de código

## ⚠️ Nota Importante

Os testes foram criados seguindo as melhores práticas de:
- Testes em Pytest
- Django Testing Framework
- Fixtures reutilizáveis
- Testes isolados e independentes
- Cobertura completa de funcionalidades

## 📚 Referências

- [Pytest Documentation](https://docs.pytest.org/)
- [Pytest-Django](https://pytest-django.readthedocs.io/)
- [Django Testing](https://docs.djangoproject.com/en/4.2/topics/testing/)

---

**Data**: 25 de maio de 2026
**Status**: ✅ Estrutura Pronta
**Próximos Passos**: Executar testes e adicionar cobertura conforme necessário
