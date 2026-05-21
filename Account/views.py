from django.shortcuts import render,redirect
from django.contrib.auth import login,logout,authenticate
from .forms import RegisterForm,LoginForm
from django.views import View
from django.contrib import messages

class RegisterView(View):
    def get(self,request):
        form=RegisterForm()

        return render(request,'myapp/register.html',{"form":form})
    def post(self,request):
       
        form=RegisterForm(request.POST)
        
        if form.is_valid():
            form.save()
            return redirect('login')
        else:
            print(form.errors)


        return render(request,'myapp/register.html',{"form":form})
    
class LoginView(View):
    def get(self,request):
        form=LoginForm()
        return render (request,"myapp/login.html",{"form":form})

    def post(self,request):
        form=LoginForm(request.POST)
        username=request.POST.get("username")
        password=request.POST.get("password")

        if form.is_valid():
            
            
            user=authenticate(request, username=username,password=password)

            if user:
                login(request,user)
                messages.success(request,"Login Successfully")
                return redirect('dashboard')
            else:
                messages.error(request,"Unable to login")
                return render(request,"myapp/login.html")
        else:
            print(form.errors)
        
        return render(request,"myapp/login.html",{"form":form})
    
def logoutView(request):
    
    logout(request)
    return redirect("login")

    

