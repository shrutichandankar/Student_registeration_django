from django.shortcuts import render, redirect
from .forms import StudentForm


# Home Page
def home(request):
    return render(request, "college/home.html")


# Register Page
def register(request):

    if request.method == "POST":
        form = StudentForm(request.POST)

        if form.is_valid():
            form.save()
            return redirect('login')

    else:
        form = StudentForm()

    return render(request, "college/register.html", {"form": form})


# Login Page
def login(request):

    return render(request, "college/login.html")