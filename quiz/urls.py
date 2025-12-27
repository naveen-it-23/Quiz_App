from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),

    path('quiz/<int:quiz_id>/', views.quiz_view, name='quiz'),
    path('result/<int:quiz_id>/', views.result, name='result'),
    path('leaderboard/', views.leaderboard, name='leaderboard'),

    path('login/', views.login_view, name='login'),
    path('logout/', views.logout_view, name='logout'),
    path('register/', views.register, name='register'),
]

