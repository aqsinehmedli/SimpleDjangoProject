from django.shortcuts import render,redirect,get_object_or_404
from .models import Task
from .forms import TaskForm
from django.contrib.auth.decorators import login_required

from django.http import HttpResponseForbidden

def home(request):
    return render(request,"index.html")
@login_required
def taskCreate(request):
    if request.method == 'POST':
        form = TaskForm(request.POST)
        if form.is_valid():
            task = form.save(commit=False)
            task.owner = request.user
            task.save()
            return redirect('list')
        
    else:
        form = TaskForm()

    return render(request,"task_create.html",{'form':form})
@login_required
def taskUpdate(request, id):
    task = get_object_or_404(Task, id=id)

    # Yalnız owner və ya superuser dəyişə bilsin
    if task.owner != request.user and not request.user.is_superuser:
        return HttpResponseForbidden("Bu task-ı dəyişmək sənin icazəndə deyil.")

    if request.method == 'POST':
        form = TaskForm(request.POST, instance=task)
        if form.is_valid():
            form.save()
            return redirect('list')  # URL name nədirsə onu yaz
    else:
        form = TaskForm(instance=task)

    return render(request, "task_update.html", {
        "form": form,
        "task": task,
    })
@login_required
def List(request):
    data = {
        "tasks":Task.objects.all()
    }
    return render(request,"task_list.html",data)
@login_required
def Delete(request,id):
    task = get_object_or_404(Task, id=id)
    if task.owner != request.user and not request.user.is_superuser:
        return HttpResponseForbidden("Bu task-ı silmək icazən yoxdur.")
    if request.method == 'POST':
        task.delete()
        return redirect('list')

