from django.shortcuts import render,redirect
from django.contrib.auth import authenticate,login,logout
from .models import ExamForm

def user_login(request):
    if request.method == 'POST':
        username = request.POST['username']
        password = request.POST['password']

        user = authenticate(request,username = username, password = password)
        if user is not None:
            login(request,user)
            return redirect('dashboard')
        else:
            return render(request,'login.html')
    return render(request,'login.html')
def dashboard(request):
    if not request.user.is_authenticated:
        return redirect('login')
    return render(request,'dashboard.html')
def fill_form(request):
    if not request.user.is_authenticated:
        return redirect('login')
    if request.method == 'POST':
        ExamForm.objects.create(
            full_name = request.POST['full_name'],
            course = request.POST['course'],
            year = request.POST['year'],
            address = request.POST['address'],
            phone_number = request.POST['phone']
        )
        return render(request,'success.html')
    return render(request,'form.html')
def user_logout(request):
    logout(request)
    return redirect('login')    


# Create your views here.
