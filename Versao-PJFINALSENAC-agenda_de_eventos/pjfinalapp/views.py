from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login
from django.contrib.auth.models import User
from .models import Evento, Inscricao
from .forms import EventoForm  

def home(request):
    return render(request, 'home.html')

def lista_eventos(request):
    todos_eventos = Evento.objects.all()
    return render(request, 'lista_eventos.html', {'eventos': todos_eventos})

def criar_evento(request):
    if request.method == 'POST':
        form = EventoForm(request.POST)
        if form.is_valid():
            evento = form.save(commit=False)
            if request.user.is_authenticated:
                evento.organizador = request.user
            else:
                evento.organizador = User.objects.first()
                
            evento.save()
            return redirect('lista_eventos')  
        form = EventoForm()
        
    return render(request, 'criar_evento.html', {'form': form})

def historico_eventos(request):
    if request.user.is_authenticated:
        inscricoes = Inscricao.objects.filter(usuario=request.user)
    else:
        inscricoes = Inscricao.objects.none()
    return render(request, 'historico_eventos.html', {'inscricoes': inscricoes})

def login_view(request):
    if request.method == 'POST':
        usuario_txt = request.POST.get('username')
        senha_txt = request.POST.get('password')
        user = authenticate(request, username=usuario_txt, password=senha_txt)
        if user is not None:
            login(request, user)
            return redirect('home')
    return render(request, 'login.html')

def cadastro_view(request):
    if request.method == 'POST':
        usuario_txt = request.POST.get('username')
        email_txt = request.POST.get('email')
        senha_txt = request.POST.get('password')
        if not User.objects.filter(username=usuario_txt).exists():
            User.objects.create_user(username=usuario_txt, email=email_txt, password=senha_txt)
            return redirect('login_view')
    return render(request, 'cadastro.html')