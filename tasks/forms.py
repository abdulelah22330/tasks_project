# from django.forms import ModelForm, DateTimeInput
# from .models import TaskList, Task


# class TaskListForm(ModelForm):
#     class Meta:
#         model = TaskList
#         fields = ["name"]

#     def __init__(self, *args, **kwargs):
#         super().__init__(*args, **kwargs)
#         self.fields['name'].widget.attrs.update({'class': 'form-control', 'placeholder': 'Enter name'})


# class TaskForm(ModelForm):
#     class Meta:
#         model = Task
#         fields = ["title", "details", "deadline"]
    
#     def __init__(self, *args, **kwargs):
#         super().__init__(*args, **kwargs)
#         self.fields["title"].widget.attrs.update({"class": "form-control"})
#         self.fields["details"].widget.attrs.update({"class": "form-control form-control-sm"})
#         self.fields["deadline"].widget = DateTimeInput(
#             attrs = {"type": "datetime-local", "class": "form-control"}
#         )