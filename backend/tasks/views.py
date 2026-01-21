from django.shortcuts import render
from .models import Task
from django.views.decorators.csrf import ensure_csrf_cookie
import json
from django.http import JsonResponse
from django.contrib.auth.models import User

# Create your views here.
@ensure_csrf_cookie
def getUserTasks(request): 
    if request.method == "POST": 
        data = json.loads(request.body)
        username = data.get("username")
        user = User.objects.filter(username=username).first() # uses the username passed from the body of the request from the frontend to find the associated user (if any); this works because when registering new users it doesn't allow duplicate usernames
        if not user: 
            return JsonResponse({"error": "User " + username + " could not be found"})
        return getTasks(user)
    return JsonResponse({"error": "Needs a post request to retrieve user's tasks"})

@ensure_csrf_cookie
def addTaskForUser(request): 
    if request.method == "POST": 
        data = json.loads(request.body)
        username = data.get("username")
        task_name = data.get("taskname")
        task_desc = data.get("taskdesc")

        user = User.objects.filter(username=username).first()
        is_duplicate = Task.objects.filter(user=user, name=task_name).exists() # each task name can only exist once per user. descriptions can be duplicated

        if is_duplicate: 
            return JsonResponse({"error": "A task with this name already exists for this user"})

        current_user = request.user
        if user != current_user: 
            return JsonResponse({"error": "You do not have permission to add tasks for other users"})

        user_task = Task(user=user, name=task_name, description=task_desc).save()
        return JsonResponse({"error": "None, successfully added task"})
    return JsonResponse({"error": "Needs a post request to get a user's tasks"})

@ensure_csrf_cookie
def deleteTask(request): 
    if request.method == "POST": 
        data = json.loads(request.body)
        task_name = data.get("clickedtaskname")
        username_for_task = data.get("usernamefortask")
        
        user = User.objects.filter(username=username_for_task).first()
        current_user = request.user

        if user != current_user: 
            return JsonResponse({"error": "You cannot delete another user's tasks"})
        delete_task_entry = Task.objects.filter(user=user, name=task_name).first()

        if not delete_task_entry: 
            return JsonResponse({"error": "Task attempted to be deleted does not exist"})

        delete_task_entry.delete()
        return JsonResponse({"error": "None, successfully deleted task"})
    return JsonResponse({"error": "Needs a post request to update the status of the user's tasks"})

def getTasks(user): 
    user_tasks = list(Task.objects.filter(user=user).values("name", "description"))
    return JsonResponse(user_tasks, safe=False)