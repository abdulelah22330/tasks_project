from django.urls import path
from .views import *

urlpatterns = [
    path("", index, name="index"),
    path("create_list/", create_list, name="create_list"),
    path("rename_list/<int:pk>/", rename_list, name="rename_list"),
    path("delete_list/<int:pk>/", delete_list, name="delete_list"),
    # path("<int:id>/tasks/", view_list_tasks, name="view_list_tasks")
    path("add_task/<int:pk>/", add_task, name="add_task"),
    path("update/<int:pk>/", update_task, name="update_task"),
    path("delete/<int:pk>/", delete_task, name="delete_task"),
    path("mark_completed/<int:pk>/", mark_completed, name="mark_completed"),
    path("mark_incomplete/<int:pk>/", mark_incomplete, name="mark_incomplete"),
    path("toggle_starred/<int:pk>/", toggle_starred, name="toggle_starred"),
    path("filter_tasks/", filter_tasks, name="filter_tasks"),
]
