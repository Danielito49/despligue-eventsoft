from django.urls import path
from django.shortcuts import redirect
from . import views


urlpatterns = [

    path('', lambda request: redirect('login'), name='home'),
    path('login/', views.login_view, name='login'),
    path('eventos/', views.eventos_lista, name='eventos_lista'),
    path('logout/', views.logout_view, name='logout'),


]
