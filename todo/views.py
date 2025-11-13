from django.shortcuts import render,redirect
from django.contrib import messages
from todo.forms import TodoForm
from todo.models import Todo

# Create your views here.

def index(request):
    item_list=Todo.objects.order_by('-date')
    if request.method=='POST':
        form=TodoForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('todo')
    else:
        form=TodoForm()
        page={
            'forms':form,
            'list':item_list,
            'title':'TODO LIST',
        }
    return render(request,'todo/index.html',page)


def remove(request,item_id):
    item=Todo.objects.get(id=item_id)
    messages.info(request,'item removed')
    return redirect('todo')
    