from django.shortcuts import render, HttpResponse, redirect
from django.db.models import Q
from .models import Task, Category
from .forms import TaskForm, TaskSearchForm

def home_view(request):
    if request.method == "GET":
        return render(request, "base.html")


def tasks_list_view(request):
    tasks = Task.objects.all()
    form = TaskSearchForm()
    limit = 3

    if request.method == "GET":
        query_params = request.GET
        search = query_params.get("search")
        category_id = query_params.get("category_id")
        page = int(query_params.get("page", 1))

        if search:
            tasks = tasks.filter(title__icontains=search)

        if category_id:
            tasks = tasks.filter(category_id=category_id)

        max_pages = tasks.count() / limit
        if round(max_pages) < max_pages:
            max_pages = round(max_pages + 1)
        else:
            max_pages = round(max_pages)

        start = (page - 1) * limit
        end = page * limit
        tasks = tasks[start:end]

        return render(request,"tasks/task_list.html", context={"tasks": tasks, "form": form, "categories": Category.objects.all(),"pages": range(1, max_pages + 1),})


def task_detail_view(request, task_id):
    if request.method == "GET":
        task = Task.objects.get(id=task_id)
        return render(request, "tasks/task_detail.html", context={"task": task})

def task_create_view(request):
    if request.method == "GET":
        form = TaskForm()
        return render(request, "tasks/task_create.html", context={"form": form})

    if request.method == "POST":
        form = TaskForm(request.POST)
        if not form.is_valid():
            return render(request, "tasks/task_create.html", context={"form": form})

        title = form.cleaned_data["title"]
        description = form.cleaned_data["description"]
        category = form.cleaned_data["category"]

        try:
            Task.objects.create(
                title=title,
                description=description,
                category=category
            )
            return redirect("/tasks/")
        except Exception as e:
            return HttpResponse(f"Error: {e}")
