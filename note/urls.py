from django.urls import path
from .views import list, create, detail, update, delete, signup, login_user, logout_user

urlpatterns = [
    path('', list, name='list'),
    path('create', create, name='create'),
    path('<int:id>', detail, name='detail'),
    path('update/<int:id>', update, name='update'),
    path('delete/<int:id>', delete, name='delete'),
    path('register', signup, name='register'),
    path('login', login_user, name='login'),
    path('logout', logout_user, name='logout')
]
