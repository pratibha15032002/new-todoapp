from django.shortcuts import render, redirect # Import render for rendering templates and redirect for redirecting to a URL
from .models import * # Import all models from the current directory's models.py

# Create your views here.

# The 'index' view: displays all tasks
def index(request):
    # Retrieve all task objects from the database
    tasks = Task.objects.all()
    # Render the 'index.html' template and pass the 'tasks' list to it
    return render(request, 'index.html', {'tasks': tasks})

# The 'confirm' view: prepares a task for deletion confirmation
def confirm(request, task_id):
    # Retrieve all tasks to display the main page
    tasks = Task.objects.all()
    # Render the 'index.html' template again, but this time pass extra context
    # 'delete': True is a flag to show a confirmation modal on the frontend
    # 'task_id': int(task_id) is the ID of the task to be deleted
    return render(request, 'index.html', {'tasks': tasks, 'delete':True, 'task_id':int(task_id)})

# The 'toggle_complete' view: toggles a task's completion status
def toggle_complete(request, task_id):
    # Get the specific task object by its ID
    task = Task.objects.get(id=task_id)
    # Toggle the 'completed' field from True to False, or False to True
    task.completed = not task.completed
    # Save the changes to the database
    task.save()
    # Redirect the user back to the 'index' page
    return redirect('index')

# The 'delete' view: deletes a task permanently
def delete(request, task_id):
    # Get the specific task object by its ID
    task = Task.objects.get(id=task_id)
    # Delete the task from the database
    task.delete()
    # Redirect the user back to the 'index' page
    return redirect('index')

# The 'edit' view: handles editing an existing task
def edit(request, task_id):
    # Get the specific task object to be edited
    task = Task.objects.get(id=task_id)

    # Check if the request method is POST (meaning the form was submitted)
    if request.method == 'POST':
        # Update the task's fields with data from the submitted form
        task.title = request.POST.get('title')
        task.description = request.POST.get('description')
        task.due_date = request.POST.get('due_date')
        task.due_time = request.POST.get('due_time')
        # Save the updated task object
        task.save()
        # Redirect to the 'index' page after a successful edit
        return redirect('index')

    # If the request is not POST (e.g., a GET request), display the 'edit.html' form
    # Pass the 'task' object to the template to pre-populate the form fields
    return render(request, 'edit.html', {'task':task})

# The 'add' view: handles adding a new task
def add(request):
    # Check if the request method is POST (meaning the form was submitted)
    if request.method == 'POST':
        # Get the form data from the POST request
        title = request.POST.get('title')
        description = request.POST.get('description')
        due_date = request.POST.get('due_date')
        due_time = request.POST.get('due_time')
        # Create a new Task object with the received data and save it to the database
        task = Task.objects.create(title=title, description=description, due_date=due_date, due_time=due_time)
        # Redirect to the 'index' page after the new task is created
        return redirect('index')

    # If the request is not POST (e.g., a GET request), display the 'add.html' form
    return render(request, 'add.html')