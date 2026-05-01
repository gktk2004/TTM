from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required, user_passes_test
from django.contrib.auth import login
from django.db.models import Q
from datetime import date
from .models import Task, User
from .forms import CustomUserCreationForm, TaskForm, TaskStatusForm


def is_admin(user):
    return user.role == 'ADMIN'

def signup(request):
    if request.method == 'POST':
        form = CustomUserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect('dashboard')
    else:
        form = CustomUserCreationForm()
    return render(request, 'core/signup.html', {'form': form})

@login_required
def dashboard(request):
    status_filter = request.GET.get('status', '')
    user_filter = request.GET.get('user', '')
    
    if request.user.role == 'ADMIN' or request.user.is_superuser:
        tasks = Task.objects.filter(created_by=request.user)
    else:
        tasks = Task.objects.filter(assigned_to=request.user)

    if status_filter:
        tasks = tasks.filter(status=status_filter)
    if user_filter and request.user.role == 'ADMIN':
        tasks = tasks.filter(assigned_to__id=user_filter)

    tasks = tasks.order_by('deadline')
    
    today = date.today()
    
    total_tasks = tasks.count()
    completed_tasks = tasks.filter(status='COMPLETED').count()
    pending_tasks = tasks.filter(status='PENDING').count()
    overdue_tasks = tasks.filter(deadline__lt=today).exclude(status='COMPLETED').count()
    
    context = {
        'tasks': tasks,
        'total_tasks': total_tasks,
        'completed_tasks': completed_tasks,
        'pending_tasks': pending_tasks,
        'overdue_tasks': overdue_tasks,
        'today': today,
        'users': User.objects.filter(role='MEMBER'),
        'status_filter': status_filter,
        'user_filter': int(user_filter) if user_filter else '',
    }
    return render(request, 'core/dashboard.html', context)

@login_required
@user_passes_test(is_admin)
def create_task(request):
    if request.method == 'POST':
        form = TaskForm(request.POST)
        if form.is_valid():
            task = form.save(commit=False)
            task.created_by = request.user
            task.save()
            form.save_m2m()
            return redirect('dashboard')
    else:
        form = TaskForm()
    return render(request, 'core/task_form.html', {'form': form})

@login_required
def update_task(request, pk):
    task = get_object_or_404(Task, pk=pk)
    
    # Check permissions
    if request.user.role != 'ADMIN' and request.user not in task.assigned_to.all():
        return redirect('dashboard')

    if request.method == 'POST':
        form = TaskStatusForm(request.POST, instance=task)
        if form.is_valid():
            form.save()
            return redirect('dashboard')
    else:
        form = TaskStatusForm(instance=task)
    
    return render(request, 'core/task_update.html', {'form': form, 'task': task})
