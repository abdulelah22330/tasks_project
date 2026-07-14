from django.db import models
from django.db.models import Q
from django.utils import timezone

class FrequencyUnit(models.IntegerChoices):

    DAY = 1, "Day(s)"
    WEEK = 2, "Week(s)"
    MONTH = 3, "Month(s)"
    YEAR = 4, "Year(s)"



class TaskManager(models.Manager):
    def incomplete_tasks(self):
        return self.filter(is_complete=False).distinct()

    def complete_tasks(self):
        return self.filter(is_complete=True).distinct()
    
    def today_tasks(self):
        filter = Q(is_today=True) | Q(due_today=timezone.now().date())
        return self.filter(filter).distinct()

    def planned_tasks(self):    
        return self.filter(due_date__isnull=False)
    
    def starred_tasks(self):
        return self.filter(is_starred=True)
    



class Task(models.Model):
    title = models.CharField(max_length=100, help_text="title")
    note = models.TextField(blank=True, null=True)
    list = models.ForeignKey("tasks.TaskList", on_delete=models.CASCADE)
    due_date = models.DateField(null=True, blank=True)
    is_complete = models.BooleanField(default=False)
    completion_time = models.DateTimeField(null=True, blank=True)
    is_starred = models.BooleanField(default=False)
    is_today = models.BooleanField(default=False)
    task_chain = models.ForeignKey("tasks.TaskChain", on_delete=models.SET_NULL, null=True, blank=True)
    
    attachment = models.FileField(blank=True, null=True)
    creation_time = models.DateTimeField(auto_now_add=True)
    last_updated = models.DateTimeField(auto_now=True)

    objects = TaskManager()

    def __str__(self):
        return self.title

    def mark_completed(self):
        self.is_complete = True
        self.completion_time = timezone.now()
        self.save()
        self.create_next_recurrent_task()

    def mark_incomplete(self):
        self.is_complete = False
        self.completion_time = None
        self.save()
    
    def create_next_recurrent_task(self):
        if self.task_chain:
            future_date = self.task_chain.next_due_date(self.due_date)
            if not Task.objects.filter(task_chain=self.task_chain, due_date=future_date).exists():
                Task.objects.create(title=self.title, note=self.note, list=self.list, due_date=future_date, task_chain=self.task_chain, attachment=self.attachment)

    @property
    def is_overdue(self):
        if self.due_date:
            return self.due_date < timezone.now().date()

    def toggle_starred(self):
        self.is_starred = not self.is_starred
        self.save()


class TaskList(models.Model):
    name = models.CharField(max_length=100, unique=True)
    # author = models.ForeignKey()
    creation_time = models.DateTimeField(auto_now_add=True)
    last_updated = models.DateTimeField(auto_now=True)
    is_default = models.BooleanField(default=False)
    icon = models.TextField(default="list")

    def __str__(self):
        return self.name

    @property
    def tasks_count(self):
        return self.task_set.count()
    
    @property
    def complete_tasks_count(self):
        return self.task_set.complete_tasks().count()
    
    @classmethod
    def create_default_lists(cls):
        cls.objects.create(pk=0, name="My Day", is_default=True, icon="sun")
        cls.objects.create(pk=1, name="Important", is_default=True, icon="star")
        cls.objects.create(pk=2, name="Planned", is_default=True, icon="calendar")
        cls.objects.create(pk=3, name="Tasks", is_default=True, icon="home")
    
class TaskStep(models.Model):
    description = models.CharField(max_length=100)
    task = models.ForeignKey(Task, on_delete=models.CASCADE)
    is_complete = models.BooleanField(default=False)

    def __str__(self):
        return self.description

class TaskChain(models.Model):
    # Repeat task every [multiplier] [unit]. # Every 60 days, every 1 day, ...etc.
    frequency_rate = models.IntegerField(default=1)
    frequency_unit = models.IntegerField(choices=FrequencyUnit.choices, default=FrequencyUnit.DAY)
    weekdays_only = models.BooleanField(default=False)

    def next_due_date(self, current_date):
        if self.frequency_unit == FrequencyUnit.DAY:
            timedelta = timezone.timedelta(days=self.frequency_rate)
        elif self.frequency_unit == FrequencyUnit.WEEK:
            timedelta = timezone.timedelta(weeks=self.frequency_rate) 
        elif self.frequency_unit == FrequencyUnit.MONTH:
            timedelta = timezone.timedelta(months=self.frequency_rate) 
        else:
            timedelta = timezone.timedelta(years=self.frequency_rate) 
        future_date = current_date + timedelta
        if self.weekdays_only:
            if timezone.datetime.isoweekday() == 4:
                future_date += timezone.timedelta(days=3)
            elif timezone.datetime.isoweekday() == 5:
                future_date += timezone.timedelta(days=2)
        return future_date

