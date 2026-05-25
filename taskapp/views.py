from django.shortcuts import render,redirect,get_object_or_404

from .models import Task
from .forms import TaskForm,RegisterForm

from django.contrib.auth.decorators import login_required
from django.contrib.auth import login, logout

from django.core.paginator import Paginator
from django.db.models import Q


# Register

def register_view(request):

    form = RegisterForm()

    if request.method == 'POST':

        form = RegisterForm(request.POST)

        if form.is_valid():

            user = form.save()

            login(request,user)

            return redirect('login')

    return render(request,'register.html',{'form':form})


# Task List

@login_required
def task_list(request):

    query = request.GET.get('q')

    tasks = Task.objects.filter(user=request.user)

    # Search

    if query:

        tasks = tasks.filter(

            Q(title__icontains=query) |
            Q(description__icontains=query)

        )

    # Pagination

    paginator = Paginator(tasks,3)

    page_number = request.GET.get('page')

    page_obj = paginator.get_page(page_number)

    context = {

        'page_obj':page_obj,
        'query':query

    }

    return render(request,'task_list.html',context)


# Create Task

@login_required
def task_create(request):

    form = TaskForm()

    if request.method == 'POST':

        form = TaskForm(request.POST)

        if form.is_valid():

            task = form.save(commit=False)

            task.user = request.user

            task.save()

            return redirect('task_list')

    return render(request,'task_form.html',{'form':form})


# Task Detail

@login_required
def task_detail(request,id):

    task = get_object_or_404(Task,id=id,user=request.user)

    return render(request,'task_detail.html',{'task':task})


# Update Task

@login_required
def task_update(request,id):

    task = get_object_or_404(Task,id=id,user=request.user)

    form = TaskForm(instance=task)

    if request.method == 'POST':

        form = TaskForm(request.POST,instance=task)

        if form.is_valid():

            form.save()

            return redirect('task_list')

    return render(request,'task_form.html',{'form':form})


# Delete Task

@login_required
def task_delete(request,id):

    task = get_object_or_404(Task,id=id,user=request.user)

    if request.method == 'POST':

        task.delete()

        return redirect('task_list')

    return render(request,'task_delete.html',{'task':task})


# Toggle Complete / Incomplete

@login_required
def task_toggle(request,id):

    task = get_object_or_404(Task,id=id,user=request.user)

    task.completed = not task.completed

    task.save()

    return redirect('task_list')

@login_required
def logout_view(request):

    logout(request)

    return redirect('login')