from django.urls import path

from . import views, auth_views

app_name = "quizzes"

urlpatterns = [
    # Quiz routes
    path("", views.IndexView.as_view(), name="index"),
    path("quizzes/<int:quiz_id>/", views.display_quiz, name="display_quiz"),
    path("quizzes/<int:quiz_id>/questions/<int:question_id>", views.display_question, name="display_question"),
    path("questions/<int:question_id>/grade/", views.grade_question, name="grade_question"),
    
    # Auth routes
    path("register/", auth_views.register, name="register"),
    path("login/", auth_views.user_login, name="login"),
    path("logout/", auth_views.user_logout, name="logout"),
    path("profile/", auth_views.profile, name="profile"),
]
