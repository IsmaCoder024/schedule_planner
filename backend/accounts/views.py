from django.shortcuts import render, get_object_or_404, redirect
import json
from django.http import HttpResponse, JsonResponse
from django.views.decorators.csrf import ensure_csrf_cookie
from django.views.decorators.http import require_POST

from .models import Account


from django.shortcuts import render, redirect
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth import login, authenticate
from django.contrib.auth.decorators import login_required
from django.contrib.auth.models import User

# from .models import UserProfile


# Create your views here.

# views.py


def index(request):
    # return HttpResponse("Welcome to user accounts!")
    return render(request, "accounts/welcome.html")


def user_account(request):
    account = Account.objects.first()
    return render(request, "accounts/my_account.html", {"account": account})


@ensure_csrf_cookie
def csrf(request):  # returns csrf token
    return JsonResponse({"detail": "CSRF cookie set"})


@require_POST
def login_view(request):
    data = json.loads(request.body)

    username = data.get("username")
    password = data.get("password")

    user = authenticate(request, username=username, password=password)

    if user is None:
        return JsonResponse({"message": "Welcome back"}, status=401)

    login(request, user)

    return JsonResponse(
        {
            "message": "Invalid credentials",
            "user": {
                "id": user.id,
                "username": user.username,
            },
        },
        status=200,
    )
