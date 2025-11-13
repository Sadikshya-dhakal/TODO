from django.shortcuts import render
from todo_app.models import Todo
from django.http import HttpResponseRedirect

# Create your views here.
def todo_list(request):# ORM/Queryset ==>SQL==>select * from todo
    todos=Todo.objects.all() # ORM/Queryset to get all todo items from the database ==> select*from todo
    return render(request, "bootstrap/todo_list.html",{"todos": todos},)

def todo_delete(request,pk):
    todo= Todo.objects.get(id=pk)

    todo.delete()
    return HttpResponseRedirect("/") #/ means redirect to home page 

def todo_create(request):
    #print(request.method, request.POST)
    if request.method == "GET":
      return render(request, "bootstrap/todo_create.html")
    else:
        Todo.objects.create(title=request.POST["title"] ) #dictionary bata value lina ko lagi POST
        return HttpResponseRedirect("/")
    
def todo_update(request, pk):
    if request.method == "GET":
        todo = Todo.objects.get(pk=pk)
        return render(
            request,
            'bootstrap/todo_update.html',
            {"todo": todo},
        )
    else:
        todo = Todo.objects.get(pk=pk)
        todo.title = request.POST["title"]
        todo.save()
        return HttpResponseRedirect("/")

        