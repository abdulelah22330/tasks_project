from django.shortcuts import render, redirect, get_object_or_404
from django.core.exceptions import PermissionDenied
from django.contrib import messages
from django.http.response import HttpResponse
from .models import TaskList, Task

# from .forms import TaskListForm, TaskForm


def index(request):
    # TaskList.create_default_lists()
    title = "Tasks"
    task_lists = TaskList.objects.all().order_by("creation_time")
    viewed_list_query = request.GET.get("l", 31)
    list_id = int(viewed_list_query)
    viewed_task_list = TaskList.objects.get(pk=list_id)
    context = {
        "task_lists": task_lists,
        "viewed_task_list": viewed_task_list,
        "title": title,
    }

    return render(request, "index.html", context)


def filter_tasks(request):
    task_list_id = int(request.GET.get("list"))

    try:
        task_list = TaskList.objects.get(pk=task_list_id)
        context = {"task_list": task_list}
        return render(request, "partials/list_card.html", context)
    except TaskList.DoesNotExist:

        pass


# def create_list(request):
#     # HTMX modal
#     form = TaskListForm(request.POST)
#     if form.is_valid():
#         form.save()
#         messages.success(request, "List created successfully!")
#     return redirect("view_tasks")


def create_list(request):
    # Classical
    template = "create_list.html"
    title = "Create List"
    form = "TaskListForm(request.POST or None)"
    if request.method == "POST":
        if form.is_valid():
            form.save()
            messages.success(request, "List created successfully!")
            return redirect("view_tasks")
    context = {"title": title, "form": form}
    return render(request, template, context)


def rename_list(request, pk):
    title = "Rename List"
    template = "create_list.html"
    list = get_object_or_404(TaskList, pk=pk)
    form = "TaskListForm(request.POST or None, instance=list)"
    if request.method == "POST":
        if form.is_valid():
            form.save()
            messages.success(request, "List renamed successfully!")
            return redirect("view_tasks")
    context = {"title": title, "form": form}
    return render(request, template, context)


def delete_list(request, pk):
    list = get_object_or_404(TaskList, pk=pk)
    if list.is_default:
        raise PermissionDenied("Cannot delete default lits.")
    list.delete()
    messages.success(request, "List deleted successfully!")
    return redirect("view_tasks")


def add_task(request, pk):
    # GET /create  -> Render empty TaskForm inside the template.
    # POST /create -> Bind request.POST to TaskForm, validate, commit DB transaction, and redirect to GET /.
    title = "Add Task"
    template = "add_task.html"
    list = get_object_or_404(TaskList, pk=pk)

    form = "TaskForm(request.POST or None)"
    if request.method == "POST":
        if form.is_valid():
            form.instance.list = list
            form.save()
            messages.success(request, "Task added successfully")
            return redirect("view_tasks")

    context = {"title": title, "form": form}
    return render(request, template, context)


def delete_task(request, pk):
    task = get_object_or_404(Task, pk=pk)
    task.delete()
    messages.success(request, "Task deleted successfully")
    return redirect("view_tasks")


def update_task(request, pk):
    title = "Edit Task"
    task = get_object_or_404(Task, pk=pk)
    template = "add_task.html"
    form = "TaskForm(request.POST or None, instance=task)"
    if request.method == "POST":
        if form.is_valid():
            form.save()
            messages.success(request, "Task updated successfully!")
            return redirect("view_tasks ")
    return render(request, template, context={"title": title, "form": form})


def mark_completed(request, pk):
    task = get_object_or_404(Task, pk=pk)
    task.mark_completed()
    context = {"task": task}
    return render(request,"partials/complete_task_row.html", context)

def mark_incomplete(request, pk):
    task = get_object_or_404(Task, pk=pk)
    task.mark_incomplete()
    return redirect("view_tasks")


def toggle_starred(request, pk):
    task = get_object_or_404(Task, pk=pk)
    task.toggle_starred()
    return render(request, "partials/star_button.html", {"task": task})
