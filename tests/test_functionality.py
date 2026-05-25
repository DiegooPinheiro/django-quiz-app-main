"""
Testes para funcionalidades principais do sistema
"""
import pytest
from django.urls import reverse


@pytest.mark.django_db
class TestNavigation:
    """Testes para navegação entre páginas"""
    
    def test_index_page_accessible(self, client):
        """Teste: Página inicial deve estar acessível"""
        response = client.get(reverse('quizzes:index'))
        assert response.status_code == 200
        assert b'Quizzes' in response.content or b'quizzes' in response.content.lower()
    
    def test_quiz_page_accessible(self, client, quiz_data):
        """Teste: Página do quiz deve estar acessível"""
        response = client.get(reverse('quizzes:display_quiz', args=[quiz_data.id]))
        assert response.status_code == 302  # Redireciona para primeira pergunta
    
    def test_question_page_accessible(self, client, quiz_data):
        """Teste: Página de pergunta deve estar acessível"""
        question = quiz_data.question_set.first()
        response = client.get(
            reverse('quizzes:display_question', 
                    args=[quiz_data.id, question.id])
        )
        assert response.status_code == 200
        assert question.prompt.encode() in response.content
    
    def test_all_quiz_pages_return_200(self, client, quiz_data):
        """Teste: Todas as páginas de quiz devem retornar status 200"""
        for question in quiz_data.question_set.all():
            response = client.get(
                reverse('quizzes:display_question',
                        args=[quiz_data.id, question.id])
            )
            assert response.status_code == 200
    
    def test_navigation_links_in_index(self, client, quiz_data):
        """Teste: Links de navegação devem estar na página inicial"""
        response = client.get(reverse('quizzes:index'))
        assert response.status_code == 200
        # Verificar que há links para login/registro
        assert b'login' in response.content.lower() or b'Login' in response.content
    
    def test_authentication_links_visible_when_not_logged_in(self, client):
        """Teste: Links de login/registro visíveis quando não autenticado"""
        response = client.get(reverse('quizzes:index'))
        assert response.status_code == 200
        content = response.content.decode().lower()
        assert 'login' in content or 'registr' in content
    
    def test_user_menu_visible_when_logged_in(self, client, test_user):
        """Teste: Menu do usuário visível quando autenticado"""
        client.login(username='testuser', password='testpass123')
        response = client.get(reverse('quizzes:index'))
        assert response.status_code == 200
        content = response.content.decode()
        assert 'testuser' in content or 'Bem-vindo' in content or 'Welcome' in content


@pytest.mark.django_db
class TestAdminAccess:
    """Testes para acesso administrativo"""
    
    def test_admin_page_not_accessible_to_anonymous(self, client):
        """Teste: Página admin não acessível para usuário anônimo"""
        response = client.get('/admin/')
        assert response.status_code == 302  # Redireciona para login
    
    def test_admin_page_not_accessible_to_regular_user(self, client, test_user):
        """Teste: Página admin não acessível para usuário comum"""
        client.login(username='testuser', password='testpass123')
        response = client.get('/admin/')
        assert response.status_code == 403  # Permissão negada
    
    def test_admin_page_accessible_to_superuser(self, client, admin_user):
        """Teste: Página admin acessível para superuser"""
        client.login(username='admin', password='adminpass123')
        response = client.get('/admin/')
        assert response.status_code == 200
        assert b'Django administration' in response.content or b'admin' in response.content.lower()
    
    def test_admin_url_in_settings(self):
        """Teste: URL do admin deve estar configurada"""
        from django.conf import settings
        assert hasattr(settings, 'ADMIN_URL')
        assert settings.ADMIN_URL == 'admin/'


@pytest.mark.django_db
class TestQuizFunctionality:
    """Testes para funcionalidades do quiz"""
    
    def test_quiz_displays_questions(self, client, quiz_data):
        """Teste: Quiz deve exibir perguntas"""
        question = quiz_data.question_set.first()
        response = client.get(
            reverse('quizzes:display_question',
                    args=[quiz_data.id, question.id])
        )
        assert response.status_code == 200
        assert question.prompt.encode() in response.content
    
    def test_quiz_with_multiple_choice_shows_options(self, client, quiz_data):
        """Teste: Perguntas de múltipla escolha devem exibir opções"""
        question = quiz_data.question_set.first()
        response = client.get(
            reverse('quizzes:display_question',
                    args=[quiz_data.id, question.id])
        )
        assert response.status_code == 200
        # Verificar que há opções (radio buttons)
        assert b'radio' in response.content
    
    def test_quiz_with_free_text_shows_input(self, client, quiz_data):
        """Teste: Perguntas de texto livre devem exibir input"""
        # Pegar a pergunta de texto livre
        free_text_question = quiz_data.question_set.filter(
            freetextanswer__isnull=False
        ).first()
        
        if free_text_question:
            response = client.get(
                reverse('quizzes:display_question',
                        args=[quiz_data.id, free_text_question.id])
            )
            assert response.status_code == 200
            # Verificar que há input de texto
            assert b'type="text"' in response.content
    
    def test_can_submit_quiz_answer(self, client, quiz_data):
        """Teste: Deve ser possível submeter uma resposta"""
        question = quiz_data.question_set.first()
        response = client.post(
            reverse('quizzes:grade_question', args=[question.id]),
            {'answer': 'Option A'}
        )
        # Deve retornar resposta (200 ou redirecionamento)
        assert response.status_code in [200, 302]
    
    def test_quiz_feedback_shown(self, client, quiz_data):
        """Teste: Feedback da resposta deve ser mostrado"""
        question = quiz_data.question_set.first()
        response = client.post(
            reverse('quizzes:grade_question', args=[question.id]),
            {'answer': 'Option A'}
        )
        assert response.status_code == 200
        # Verificar que há feedback (correct_answer ou is_correct)
        assert b'correct' in response.content.lower() or b'resposta' in response.content.lower()
    
    def test_navigation_between_questions(self, client, quiz_data):
        """Teste: Deve ser possível navegar entre perguntas"""
        questions = list(quiz_data.question_set.all())
        
        if len(questions) > 1:
            # Ir para primeira pergunta
            response = client.get(
                reverse('quizzes:display_question',
                        args=[quiz_data.id, questions[0].id])
            )
            assert response.status_code == 200
            
            # Deve ter link para próxima pergunta
            assert b'Next' in response.content or b'Proxima' in response.content.lower() or b'next' in response.content.lower()


@pytest.mark.django_db
class TestSessionManagement:
    """Testes para gerenciamento de sessão"""
    
    def test_user_session_created_after_login(self, client, test_user):
        """Teste: Sessão deve ser criada após login"""
        response = client.post(reverse('quizzes:login'), {
            'username': 'testuser',
            'password': 'testpass123'
        }, follow=True)
        assert response.wsgi_request.user.is_authenticated
    
    def test_user_session_destroyed_after_logout(self, client, test_user):
        """Teste: Sessão deve ser destruída após logout"""
        client.login(username='testuser', password='testpass123')
        assert client.session.get('_auth_user_id') is not None
        
        client.get(reverse('quizzes:logout'))
        assert client.session.get('_auth_user_id') is None
    
    def test_profile_only_accessible_when_logged_in(self, client, test_user):
        """Teste: Perfil só acessível quando logado"""
        # Sem login
        response = client.get(reverse('quizzes:profile'))
        assert response.status_code == 302
        
        # Com login
        client.login(username='testuser', password='testpass123')
        response = client.get(reverse('quizzes:profile'))
        assert response.status_code == 200
