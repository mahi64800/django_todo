from django.shortcuts import render
tasks=[]
def index(request):
    global tasks
    if request.method=='POST':
        task=request.POST.get("task")
        if task: tasks.append(task)
    return render(request,"todo.html",{"tasks":tasks})
