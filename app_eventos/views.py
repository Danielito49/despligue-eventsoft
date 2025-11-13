from django.contrib import messages
from django.shortcuts import render
from .models import Evento
from django.contrib.auth import authenticate, login
from django.shortcuts import redirect
from django.http import HttpResponse
from django.contrib.auth.decorators import login_required, permission_required
from django.contrib.auth import logout

def login_view(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        
        if username and password:
            user = authenticate(request, username=username, password=password)
            
            if user is not None:
                if user.is_active:
                    if user.has_perm('app_eventos.view_evento'):
                        login(request, user)
                        messages.success(request, f'¡Bienvenido {user.username}!')
                        return redirect('eventos_lista')
                    else:
                        messages.error(request, 'No tienes permisos para acceder al sistema. Contacta al administrador.')
                else:
                    messages.error(request, 'Tu cuenta está desactivada. Contacta al administrador.')
            else:
                messages.error(request, 'Usuario o contraseña incorrectos.')
        else:
            messages.warning(request, 'Por favor, ingresa usuario y contraseña.')
    
    return render(request, 'app_eventos/login.html')

@login_required
@permission_required('app_eventos.view_evento')
def eventos_lista(request):
    eventos = Evento.objects.all()
    return render(request, 'app_eventos/lista_eventos.html', {'eventos': eventos})


def logout_view(request):
    logout(request)
    return redirect('login')