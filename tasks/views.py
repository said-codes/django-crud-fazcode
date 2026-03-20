from django.shortcuts import render, redirect
from django.http import HttpResponse
from django.contrib.auth.forms import UserCreationForm, AuthenticationForm
from django.contrib.auth.models import User
from django.contrib.auth import login, logout, authenticate
from django.db import IntegrityError
from .forms import TaskForm
from .models import Tasks
from django.shortcuts import get_object_or_404
from django.utils import timezone
from django.contrib.auth.decorators import login_required


def home(request):
    return render(request, 'home.html')

def signup(request):
    if request.method == 'GET':
        form = UserCreationForm()
        return render(request, 'signup.html', {'form': form})
    elif request.method == 'POST':
        print(request.POST)
        form = UserCreationForm(request.POST)
        if  request.POST['password1'] == request.POST['password2']:

            try:
                user=User.objects.create_user(username=request.POST['username'], password=request.POST['password1'])
                user.save()
                login(request, user)
                return redirect('tasks')
            except IntegrityError:
                return render(request, 'signup.html', {'form': UserCreationForm, 'error': 'username already exists'})

        return render(request, 'signup.html', {'form': UserCreationForm, 'error': 'password do not match'})

@login_required
def signout(request):
    logout(request)
    return redirect('home')

def signin(request):
    if request.method == 'GET':
        return render(request, 'signin.html',{'form': AuthenticationForm})
    else:
        user = authenticate(request,username=request.POST['username'], password=request.POST['password'])
        if user is None:
            return render(request, 'signin.html', {'form': AuthenticationForm, 'error': 'username or password is not correct'})
        else:
            login(request,user)
            return redirect('tasks')

@login_required
def tasks(request):
    tasks = Tasks.objects.filter(user= request.user,datecompleted__isnull=True)
    return render(request, 'tasks.html',{'tasks': tasks})

@login_required
def tasks_completed(request):
    tasks = Tasks.objects.filter(user= request.user, datecompleted__isnull=False).order_by('-datecompleted')
    return render(request, 'tasks.html', {'tasks': tasks})

@login_required
def task_create(request):
    if request.method == 'GET':
        return render(request, 'task_create.html',{'form': TaskForm})
    elif (request.method == 'POST'):
       try:
            form = TaskForm(request.POST)
            newtask = form.save(commit=False)
            newtask.user = request.user
            newtask.save()
            return redirect('tasks')
       except ValueError:
           return render(request, 'task_create.html',{'form': TaskForm,'error': 'please provide valid data'})

@login_required
def task_detail(request, task_id):
    task = get_object_or_404(Tasks, pk=task_id, user=request.user)

    return render(request, 'task_detail.html', {'task': task})

@login_required
def task_update(request, task_id):
    if request.method == 'GET':
        task = get_object_or_404(Tasks, pk=task_id, user=request.user)
        form = TaskForm(instance=task)
    elif request.method == 'POST':
        try:
            task = get_object_or_404(Tasks, pk=task_id, user=request.user)
            form = TaskForm(request.POST, instance=task)
            form.save()
            return redirect('tasks')
        except ValueError:
            return render(request, 'task_update.html', {'task': task, 'form': form, 'error': 'error updating task'})

    return render(request, 'task_update.html', {'task': task,'form': form})

@login_required
def task_complete(request, task_id):
    task = get_object_or_404(Tasks, pk=task_id, user=request.user)
    if request.method == 'POST':
        task.datecompleted = timezone.now()
        task.save()
        return redirect('tasks')

@login_required
def task_delete(request, task_id):
    task = get_object_or_404(Tasks, pk=task_id, user=request.user)
    if request.method == 'POST':
        task.delete()
        return redirect('tasks')

@login_required
def task_uncomplete(request, task_id):
    task = get_object_or_404(Tasks, pk=task_id, user=request.user)
    if request.method == 'POST':
        task.datecompleted = None
        task.save()
        return redirect('tasks')
