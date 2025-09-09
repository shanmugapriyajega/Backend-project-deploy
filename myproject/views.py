from django.shortcuts import render, redirect
from django.contrib.auth import get_user_model
User=get_user_model()
from django.contrib.auth import authenticate, login, logout
from django.contrib import messages
from myapp.models import *
from myapp.serializers import *
from rest_framework_simplejwt.tokens import RefreshToken
from rest_framework.permissions import AllowAny
from rest_framework_simplejwt.views import TokenObtainPairView
class mytoken(TokenObtainPairView):
    permission_classes=(AllowAny,)
    serializer_class=mytokenserializer
    
def home_page(request):
    return render(request,"index.html")
def get_products(request):
    products=dress_Table.objects.all()
    return render(request,'shop.html',{'products':products})


def signup_view(request):
    if request.method == "POST":
        username = request.POST.get("username")
        email = request.POST.get("email") 
        address = request.POST.get("address")
        phoneno = request.POST.get("phoneno")
        password = request.POST.get("password")
        confirm_password = request.POST.get("confirmPassword")

        data = {
            "username": username,
            "email": email,
            "password": password,
            "user_address": address,
            "user_phoneno": phoneno
        }

        if password != confirm_password:
            messages.error(request, "Passwords do not match!")
            return redirect("signup")

        if User.objects.filter(username=username).exists():
            messages.error(request, "Username already taken!")
            return redirect("signup")

        if User.objects.filter(email=email).exists():
            messages.error(request, "Email already exists!")
            return redirect("signup")

        serializer = otherdetailserializer(data=data)
        if serializer.is_valid():
            user = serializer.save()
            refresh_token = RefreshToken.for_user(user)
            access_token = refresh_token.access_token
            print(f"refresh:{str(refresh_token)}, access:{str(access_token)}")
            return redirect("home")
        else:
            print(serializer.errors)
            messages.error(request, "Signup failed, please try again.")
            return redirect("signup")

    return render(request, "signup.html")

       


def login_view(request):
    if request.method == "POST":
        username = request.POST.get("username")
        password = request.POST.get("password")

        user = authenticate(request, username=username, password=password)

        if user is not None:
            login(request, user)
            return redirect("home")
        else:
            messages.error(request, "Invalid username or password!")
            return redirect("login")

    return render(request, "login.html")


def logout_view(request):
    logout(request)
    return redirect("login")
