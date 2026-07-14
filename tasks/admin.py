from django.contrib import admin
from .models import TaskList, Task, TaskChain
from django.utils import timezone

# Register your models here.


@admin.action(description="Mark selected tasks as completed")
def mark_completed(modeladmin, request, queryset):
    queryset.update(is_complete=True, completion_time=timezone.now())


@admin.action(description="Mark selected tasks as incomplete")
def mark_incomplete(modeladmin, request, queryset):
    queryset.update(is_complete=False, completion_time=None)


class TaskInline(admin.TabularInline):
    model = Task
    extra = 3


class TaskAdmin(admin.ModelAdmin):
    list_display = ["list", "title", "is_complete", "completion_time"]
    actions = [mark_completed, mark_incomplete]


class ListAdmin(admin.ModelAdmin):
    fields = ["name"]
    inlines = [TaskInline]

class TaskChainAdmin(admin.ModelAdmin):
    fields = ["frequency_rate", "frequency_unit", "weekdays_only"]
    inlines = [TaskInline]


admin.site.register(TaskList, ListAdmin)
admin.site.register(Task, TaskAdmin)
admin.site.register(TaskChain, TaskChainAdmin)
