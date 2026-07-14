Tasks Project

* Use cases: (Actor: User)

  1. Create a list.
  2. Delete a list.
  3. Rename a list.
  4. Reorder a list.
  5. Add a task to a list.
  6. Mark task as completed.
  7. Mark task as incomplete.
  8. Delete a task.
  9. Assign a task to a list.
  10. Mark a task as starred.
  11. Add a subtask to a task.
  12. Add attachment to a task.
  13. Add deadline to a task.
  14. Set repetition to a task
  15. Show my tasks.





* Models:

  1. Task:

     1. title: (Text)
     2. details: (Text)
     3. is\_complete: (Boolean)
     4. completion\_time: (Datetime)
     5. is\_starred: (Boolean)
     6. attachment: (File)
     7. deadline: (Datetime)
     8. subtasks: (FK: Task)
     9. list: (FK: List)
     10. order: (Integer)
     11. creation\_time: (Datetime)
     12. last\_updated: (Datetime)
  2. List:

     1. name: (Text)
     2. creator: (FK: User)
     3. is\_default: (Boolean)
     4. creation\_time: (Datetime)
     5. last\_updated: (Datetime)
  3. User:

     1. username: (Email)
     2. password: (Hashed Password)
     3. name: (String)



* Features I am not sure about:

  * How to change order of tasks by dragging (Front-end issue)
  * How to handle repetition of tasks.
  * Datetime issues.
    * Set USE_TZ = True and TIME_ZONE = 'UTC' in settings.py. This forces all database timestamps to be stored in UTC.
    * Always use `django.utils.timezone`
    * Use the Intl.DateTimeFormat API to render the date based on the user's browser locale and timezone.
  * How to make editing and displaying at the same time.

- Figma
- HTMX