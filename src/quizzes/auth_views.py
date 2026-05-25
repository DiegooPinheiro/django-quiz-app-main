from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.models import User
from django.contrib.auth.decorators import login_required
from django.views.decorators.http import require_http_methods


@require_http_methods(["GET", "POST"])
def register(request):
    """View para registro de novos usuários"""
    if request.method == 'POST':
        username = request.POST.get('username')
        email = request.POST.get('email')
        password = request.POST.get('password')
        password_confirm = request.POST.get('password_confirm')
        
        # Validações
        if not all([username, email, password, password_confirm]):
            return render(request, 'registration/register.html', {
                'error': 'Todos os campos são obrigatórios'
            }, status=400)
        
        if password != password_confirm:
            return render(request, 'registration/register.html', {
                'error': 'As senhas não coincidem'
            }, status=400)
        
        if User.objects.filter(username=username).exists():
            return render(request, 'registration/register.html', {
                'error': 'Username já existe'
            }, status=400)
        
        if User.objects.filter(email=email).exists():
            return render(request, 'registration/register.html', {
                'error': 'Email já cadastrado'
            }, status=400)
        
        # Criar usuário
        user = User.objects.create_user(
            username=username,
            email=email,
            password=password
        )
        
        # Fazer login automático
        login(request, user)
        return redirect('quizzes:index')
    
    return render(request, 'registration/register.html')


@require_http_methods(["GET", "POST"])
def user_login(request):
    """View para login de usuários"""
    if request.user.is_authenticated:
        return redirect('quizzes:index')
    
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        
        if not all([username, password]):
            return render(request, 'registration/login.html', {
                'error': 'Username e senha são obrigatórios'
            }, status=400)
        
        user = authenticate(request, username=username, password=password)
        
        if user is not None:
            login(request, user)
            next_page = request.GET.get('next', 'quizzes:index')
            return redirect(next_page)
        else:
            return render(request, 'registration/login.html', {
                'error': 'Username ou senha inválidos'
            }, status=401)
    
    return render(request, 'registration/login.html')


@login_required
def user_logout(request):
    """View para logout de usuários"""
    logout(request)
    return redirect('quizzes:index')


@login_required
def profile(request):
    """View de perfil do usuário"""
    return render(request, 'registration/profile.html', {
        'user': request.user
    })
