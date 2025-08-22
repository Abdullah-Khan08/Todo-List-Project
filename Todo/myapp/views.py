from django.shortcuts import render,redirect,get_object_or_404
from django.contrib.auth.decorators import login_required
from .forms import TodoForm
from django.contrib import messages
from django.db.models import Q
from .models import todo

# Create your views here.
@login_required(login_url='login')
def index(request):
    return render(request,'index.html')
def add_task(request):
    if request.method == 'POST':
        form= TodoForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request,"Task Added Successfully!")
            return redirect('add_task')
    else:
        form=TodoForm()
    return render(request,"add_task.html",{'form':form})
# def view_task(request):
#     query= request.GET.get('q')
#     if query:
#         task_list=todo.objects.filter(
#             Q(taskname__icontains=query) |
#             Q(duedate__icontains=query) |
#             Q(priority__icontains=query)
#         )
#     else:
#         task_list=todo.objects.all()
#     return render(request,'view_task.html',{"todo": task_list})

def view_task(request):
    query = request.GET.get('q')
    if query:
        task_list = todo.objects.filter(
            Q(taskname__icontains=query) |
            Q(duedate__icontains=query) |
            Q(priority__icontains=query)
        )
    else:
        task_list = todo.objects.all()
    return render(request, 'view_task.html', {"todo": task_list})
 

def edit_task(request,pk):
    edit=get_object_or_404(todo,pk=pk)
    if request.method == "POST":
        form=TodoForm(request.POST,instance=edit)
        if form.is_valid():
            form.save()
            messages.success(request,"Updated Successfully!")
            return redirect('view_task')
    else:
        form=TodoForm()
        return render(request,'edit_task.html',{"form":form})
    
def delete_task(request,pk):
    delete=get_object_or_404(todo,pk=pk)
    delete.delete()
    messages.success(request,'Deleted Successfully!')
    return redirect('view_task')


def complete_task(request, pk):
    task = get_object_or_404(todo, pk=pk)
    task.status = "Completed"
    task.save()
    messages.success(request, "Task marked as Completed!")
    return redirect('view_task')
