"""
Testes para autenticação de usuários
"""
import pytest
from django.contrib.auth.models import User
from django.urls import reverse


@pytest.mark.django_db
class TestLogin:
    """Testes para funcionalidade de Login"""
    
    def test_login_page_accessible(self, client):
        """Teste: Página de login deve estar acessível"""
        response = client.get(reverse('quizzes:login'))
        assert response.status_code == 200
        assert 'login' in response.content.decode().lower()
    
    def test_login_form_rendered(self, client):
        """Teste: Formulário de login deve ser renderizado"""
        response = client.get(reverse('quizzes:login'))
        assert b'username' in response.content
        assert b'password' in response.content
        assert b'submit' in response.content.lower()
    
    def test_login_with_valid_credentials(self, client, test_user):
        """Teste: Login com credenciais válidas deve funcionar"""
        response = client.post(reverse('quizzes:login'), {
            'username': 'testuser',
            'password': 'testpass123'
        })
        # Deve redirecionar para index após login
        assert response.status_code == 302
        assert response.url == reverse('quizzes:index')
    
    def test_login_with_invalid_credentials(self, client):
        """Teste: Login com credenciais inválidas deve falhar"""
        response = client.post(reverse('quizzes:login'), {
            'username': 'invaliduser',
            'password': 'wrongpassword'
        })
        assert response.status_code == 401
        assert 'inválidos' in response.content.decode().lower() or 'invalid' in response.content.decode().lower()
    
    def test_login_requires_username_and_password(self, client):
        """Teste: Username e senha são obrigatórios"""
        response = client.post(reverse('quizzes:login'), {
            'username': 'testuser',
            'password': ''
        })
        assert response.status_code == 400
        assert 'obrigatório' in response.content.decode().lower() or 'required' in response.content.decode().lower()
    
    def test_authenticated_user_cannot_access_login_page(self, client, test_user):
        """Teste: Usuário autenticado não pode acessar página de login"""
        client.login(username='testuser', password='testpass123')
        response = client.get(reverse('quizzes:login'))
        # Deve redirecionar para index se já está autenticado
        assert response.status_code == 302
        assert response.url == reverse('quizzes:index')


@pytest.mark.django_db
class TestLogout:
    """Testes para funcionalidade de Logout"""
    
    def test_logout_page_requires_authentication(self, client):
        """Teste: Página de logout requer autenticação"""
        response = client.get(reverse('quizzes:logout'))
        # Deve redirecionar para login
        assert response.status_code == 302
        assert '/login' in response.url or 'login' in response.url.lower()
    
    def test_logout_removes_session(self, client, test_user):
        """Teste: Logout deve remover a sessão do usuário"""
        # Fazer login
        client.login(username='testuser', password='testpass123')
        
        # Verificar que está autenticado
        response = client.get(reverse('quizzes:profile'))
        assert response.status_code == 200
        
        # Fazer logout
        response = client.get(reverse('quizzes:logout'))
        assert response.status_code == 302
        
        # Verificar que não está mais autenticado
        response = client.get(reverse('quizzes:profile'))
        assert response.status_code == 302  # Redireciona para login
    
    def test_logout_redirects_to_index(self, client, test_user):
        """Teste: Logout deve redirecionar para página inicial"""
        client.login(username='testuser', password='testpass123')
        response = client.get(reverse('quizzes:logout'))
        assert response.status_code == 302
        assert response.url == reverse('quizzes:index')


@pytest.mark.django_db
class TestRegister:
    """Testes para funcionalidade de Registro"""
    
    def test_register_page_accessible(self, client):
        """Teste: Página de registro deve estar acessível"""
        response = client.get(reverse('quizzes:register'))
        assert response.status_code == 200
        assert 'registr' in response.content.decode().lower() or 'conta' in response.content.decode().lower()
    
    def test_register_form_rendered(self, client):
        """Teste: Formulário de registro deve ter todos os campos"""
        response = client.get(reverse('quizzes:register'))
        assert b'username' in response.content
        assert b'email' in response.content
        assert b'password' in response.content
        assert b'password_confirm' in response.content
    
    def test_register_with_valid_data(self, client):
        """Teste: Registro com dados válidos deve criar usuário"""
        response = client.post(reverse('quizzes:register'), {
            'username': 'newuser',
            'email': 'newuser@example.com',
            'password': 'securepass123',
            'password_confirm': 'securepass123'
        })
        # Deve redirecionar após registro bem-sucedido
        assert response.status_code == 302
        
        # Verificar que usuário foi criado
        assert User.objects.filter(username='newuser').exists()
        
        # Verificar que usuário está autenticado
        response = client.get(reverse('quizzes:profile'))
        assert response.status_code == 200
    
    def test_register_with_mismatched_passwords(self, client):
        """Teste: Senhas não correspondentes devem falhar"""
        response = client.post(reverse('quizzes:register'), {
            'username': 'newuser',
            'email': 'newuser@example.com',
            'password': 'securepass123',
            'password_confirm': 'differentpass123'
        })
        assert response.status_code == 400
        assert 'não coincidem' in response.content.decode().lower() or 'match' in response.content.decode().lower()
        
        # Verificar que usuário não foi criado
        assert not User.objects.filter(username='newuser').exists()
    
    def test_register_with_duplicate_username(self, client, test_user):
        """Teste: Username duplicado deve falhar"""
        response = client.post(reverse('quizzes:register'), {
            'username': 'testuser',  # Usuário já existe
            'email': 'newemail@example.com',
            'password': 'securepass123',
            'password_confirm': 'securepass123'
        })
        assert response.status_code == 400
        assert 'já existe' in response.content.decode().lower() or 'already' in response.content.decode().lower()
    
    def test_register_with_duplicate_email(self, client, test_user):
        """Teste: Email duplicado deve falhar"""
        response = client.post(reverse('quizzes:register'), {
            'username': 'newuser',
            'email': 'test@example.com',  # Email já existe
            'password': 'securepass123',
            'password_confirm': 'securepass123'
        })
        assert response.status_code == 400
        assert 'já' in response.content.decode().lower() or 'already' in response.content.decode().lower()
    
    def test_register_missing_required_fields(self, client):
        """Teste: Campos obrigatórios não preenchidos devem falhar"""
        response = client.post(reverse('quizzes:register'), {
            'username': 'newuser',
            'email': '',  # Falta email
            'password': 'securepass123',
            'password_confirm': 'securepass123'
        })
        assert response.status_code == 400
        assert 'obrigatório' in response.content.decode().lower() or 'required' in response.content.decode().lower()
