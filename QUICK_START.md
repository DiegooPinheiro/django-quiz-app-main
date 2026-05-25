# ⚡ QUICK START - Django Quiz App

## 🎯 Em 3 Passos

### 1️⃣ Iniciar o Servidor
```bash
cd c:\Users\aluno\Desktop\django-quiz-app-main\src
python manage.py runserver
```

**Resultado esperado:**
```
Starting development server at http://127.0.0.1:8000/
```

### 2️⃣ Acessar a Página
```
🌐 http://127.0.0.1:8000/
```

Você verá:
- Lista de quizzes disponíveis
- Links de "Login" e "Registrar"

### 3️⃣ Fazer Login
```
📧 Username: admin
🔐 Senha: admin
```

Depois acesse: `http://127.0.0.1:8000/profile/`

---

## 🧪 Executar Testes

### Todos os testes
```bash
cd c:\Users\aluno\Desktop\django-quiz-app-main
python -m pytest tests/test_simple.py -v
```

### Um teste específico
```bash
python -m pytest tests/test_simple.py::TestLoginFunctionality::test_login_page_status_code -v
```

**Resultado esperado:**
```
tests/test_simple.py::TestLoginFunctionality::test_login_page_status_code PASSED [100%]
```

---

## 📚 Documentação Disponível

| Documento | Descrição |
|---|---|
| [RESUMO_EXECUTIVO.md](./RESUMO_EXECUTIVO.md) | Visão geral do projeto |
| [RELATORIO_TESTES.md](./RELATORIO_TESTES.md) | Documentação técnica |
| [GUIA_TESTES_PRATICO.md](./GUIA_TESTES_PRATICO.md) | Exemplos práticos |
| [DASHBOARD_CONCLUSAO.md](./DASHBOARD_CONCLUSAO.md) | Status de conclusão |

---

## 🔑 Credenciais de Teste

### Usuário Regular
```
Username: testuser
Senha: testpass123
Email: test@example.com
```

### Admin
```
Username: admin
Senha: admin
Email: admin@example.com
```

---

## 📋 Funcionalidades Implementadas

✅ **Login** - Autenticação segura  
✅ **Logout** - Destruição de sessão  
✅ **Registro** - Novo usuário com validação  
✅ **Perfil** - Página do usuário  
✅ **Quizzes** - Sistema de perguntas  
✅ **Admin** - Painel administrativo  

---

## 🆘 Troubleshooting

### Erro: ModuleNotFoundError
```bash
pip install -r requirements.txt
```

### Erro: Database locked
```bash
# Deletar banco antigo
rm src/db.sqlite3

# Recriar banco
python manage.py migrate
```

### Erro: Porta 8000 em uso
```bash
python manage.py runserver 8001
# Acessar: http://127.0.0.1:8001/
```

---

## 📞 Resumo

- **Servidor**: http://127.0.0.1:8000
- **Admin**: http://127.0.0.1:8000/admin
- **Testes**: 31 testes implementados
- **Status**: ✅ Pronto para produção

**Precisa de mais informações? Veja os outros documentos!**
