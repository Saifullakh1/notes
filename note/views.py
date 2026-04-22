from django.shortcuts import render, redirect
from .models import Note
from django.contrib.auth import login, authenticate, logout
from django.contrib import messages
from django.contrib.auth.models import User


def list(request):
    notes = Note.objects.all()
    return render(request, 'index.html', {"notes": notes})


def create(request):
    if request.method == 'POST':
        title = request.POST.get('title')
        description = request.POST.get('description')
        Note.objects.create(title=title, description=description)
        return redirect('list')
    return render(request, 'create.html')


def detail(request, id):
    note = Note.objects.get(id=id)
    return render(request, 'detail.html', context={'note': note})


def update(request, id):
    note = Note.objects.get(id=id)
    if request.method == 'POST':
        title = request.POST.get('title')
        description = request.POST.get('description')
        note.title = title
        note.description = description
        note.save()
        return redirect('detail', note.id)
    return render(request, 'update.html', {"note": note})


def delete(request, id):
    if request.method == 'POST':
        note = Note.objects.get(id=id)
        note.delete()
        return redirect('list')
    return render(request, 'detail.html')


def signup(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        password1 = request.POST.get('password1')
        password2 = request.POST.get('password2')
        if password1 == password2:
            try:
                user = User.objects.create(username=username)
                user.set_password(password1)
                user.save()
                user = authenticate(username=username, password=password1)
                login(request, user)
                return redirect('list')
            except:
                messages.error(request, 'Not correct some value')
        else:
            messages.error(request, 'Not correct password')
    return render(request, 'register.html')


def login_user(request):
    if request.method == 'POST':
        try:
            username = request.POST.get('username')
            password = request.POST.get('password')
            user = User.objects.get(username=username)
            user = authenticate(username=username, password=password)
            login(request, user)
            return redirect('list')
        except:
            messages.error(request, 'Not correct login or password')
    return render(request, 'login.html')


def logout_user(request):
    logout(request)
    return redirect('/')