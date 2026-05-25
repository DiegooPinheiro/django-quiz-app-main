"""
Testes simples e diretos para o Django Quiz App
"""
import pytest
from django.urls import reverse
from django.contrib.auth.models import User


@pytest.mark.django_db
class TestLoginFunctionality:
    """Testes para funcionalidade de Login"""
    
    def test_login_page_status_code(self, client):
        """Teste: Página de login deve retornar 200"""
        response = client.get(reverse('quizzes:login'))
        assert response.status_code == 200
    
    def test_login_page_contains_form(self, client):
        """Teste: Página de login deve conter formulário"""
        response = client.get(reverse('quizzes:login'))
        assert b'username' in response.content
        assert b'password' in response.content
    
    def test_successful_login(self, client, test_user):
        """Teste: Login bem-sucedido com credenciais válidas"""
        response = client.post(reverse('quizzes:login'), {
            'username': 'testuser',
            'password': 'testpass123'
        })
        # Redirecionado após login bem-sucedido
        assert response.status_code == 302


@pytest.mark.django_db
class TestRegisterFunctionality:
    """Testes para funcionalidade de Registro"""
    
    def test_register_page_status_code(self, client):
        """Teste: Página de registro deve retornar 200"""
        response = client.get(reverse('quizzes:register'))
        assert response.status_code == 200
    
    def test_register_page_contains_form(self, client):
        """Teste: Página de registro deve conter formulário"""
        response = client.get(reverse('quizzes:register'))
        assert b'username' in response.content
        assert b'email' in response.content
        assert b'password' in response.content
    
    def test_successful_registration(self, client):
        """Teste: Registro bem-sucedido cria novo usuário"""
        response = client.post(reverse('quizzes:register'), {
            'username': 'newuser',
            'email': 'newuser@test.com',
            'password': 'securepass123',
            'password_confirm': 'securepass123'
        })
        assert response.status_code == 302  # Redirecionado após registro
        assert User.objects.filter(username='newuser').exists()


@pytest.mark.django_db
class TestLogoutFunctionality:
    """Testes para funcionalidade de Logout"""
    
    def test_logout_redirect(self, client, test_user):
        """Teste: Logout deve redirecionar"""
        client.login(username='testuser', password='testpass123')
        response = client.get(reverse('quizzes:logout'))
        assert response.status_code == 302


@pytest.mark.django_db
class TestNavigationFunctionality:
    """Testes para navegação"""
    
    def test_index_page_accessible(self, client):
        """Teste: Página inicial deve estar acessível"""
        response = client.get(reverse('quizzes:index'))
        assert response.status_code == 200
    
    def test_index_has_login_link(self, client):
        """Teste: Página inicial deve ter link de login"""
        response = client.get(reverse('quizzes:index'))
        assert b'login' in response.content.lower()
    
    def test_index_has_register_link(self, client):
        """Teste: Página inicial deve ter link de registro"""
        response = client.get(reverse('quizzes:index'))
        assert b'registr' in response.content.lower() or b'conta' in response.content.lower()


@pytest.mark.django_db
class TestAdminAccess:
    """Testes para acesso administrativo"""
    
    def test_admin_inaccessible_without_login(self, client):
        """Teste: Admin não acessível sem login"""
        response = client.get('/admin/')
        assert response.status_code == 302  # Redireciona para login
    
    def test_admin_inaccessible_for_regular_user(self, client, test_user):
        """Teste: Admin não acessível para usuário comum"""
        client.login(username='testuser', password='testpass123')
        response = client.get('/admin/')
        assert response.status_code == 403  # Permissão negada
    
    def test_admin_accessible_for_superuser(self, client, admin_user):
        """Teste: Admin acessível para superuser"""
        client.login(username='admin', password='adminpass123')
        response = client.get('/admin/')
        assert response.status_code == 200


@pytest.mark.django_db
class TestQuizFunctionality:
    """Testes para funcionalidade do quiz"""
    
    def test_quiz_page_accessible(self, client, quiz_data):
        """Teste: Página do quiz deve estar acessível"""
        response = client.get(reverse('quizzes:display_quiz', args=[quiz_data.id]))
        # Redireciona para primeira pergunta
        assert response.status_code == 302
    
    def test_question_page_accessible(self, client, quiz_data):
        """Teste: Página de pergunta deve estar acessível"""
        question = quiz_data.question_set.first()
        response = client.get(
            reverse('quizzes:display_question', 
                    args=[quiz_data.id, question.id])
        )
        assert response.status_code == 200
    
    def test_question_contains_prompt(self, client, quiz_data):
        """Teste: Página deve conter o texto da pergunta"""
        question = quiz_data.question_set.first()
        response = client.get(
            reverse('quizzes:display_question',
                    args=[quiz_data.id, question.id])
        )
        assert question.prompt.encode() in response.content


@pytest.mark.django_db  
class TestSessionManagement:
    """Testes para gerenciamento de sessão"""
    
    def test_session_created_on_login(self, client, test_user):
        """Teste: Sessão criada após login"""
        client.login(username='testuser', password='testpass123')
        # A sessão deve estar criada
        assert '_auth_user_id' in client.session
    
    def test_session_cleared_on_logout(self, client, test_user):
        """Teste: Sessão limpa após logout"""
        client.login(username='testuser', password='testpass123')
        assert '_auth_user_id' in client.session
        
        client.get(reverse('quizzes:logout'))
        assert '_auth_user_id' not in client.session
    
    def test_profile_requires_authentication(self, client):
        """Teste: Perfil requer autenticação"""
        response = client.get(reverse('quizzes:profile'))
        # Redireciona para login
        assert response.status_code == 302


@pytest.mark.django_db
class TestUserAuthentication:
    """Testes para autenticação de usuários"""
    
    def test_authenticated_user_visible_in_context(self, client, test_user):
        """Teste: Usuário autenticado aparece no contexto"""
        client.login(username='testuser', password='testpass123')
        response = client.get(reverse('quizzes:index'))
        assert b'testuser' in response.content or b'Bem-vindo' in response.content
    
    def test_unauthenticated_user_not_in_context(self, client):
        """Teste: Usuário não autenticado não aparece"""
        response = client.get(reverse('quizzes:index'))
        # Deve ter links de login/registro
        content_lower = response.content.decode().lower()
        assert 'login' in content_lower or 'registr' in content_lower
