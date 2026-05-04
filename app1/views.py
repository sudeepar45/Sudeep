from django.shortcuts import render
from django.http import HttpResponse
from .models import*
from django.contrib.auth import authenticate
from django.contrib.auth.models import User

# Create your views here.
def samplefun(request):
    return HttpResponse("hello welcome to django!")

def newfun(request):
    return render(request,"index.html",{'name':["sudeepa","dj","nandan"]})

def fechdata(request):
    if request.GET:
        Name=request.GET.get('name')
        city=request.GET.get('city')
        userdetails(name=Name,addres=city).save()
    
    table_data=userdetails.objects.all().values()
    return render(request,"table.html",{'data':table_data})

def displysingup(request):
    return render(request,"singup.html")

def loginFrom(request):
    return render(request,"loginForm.html")

def registerDetails(request):

    uname=request.POST.get('username')
    passw=request.POST.get('password')
    uemail=request.POST.get('email')
    User.objects.create_user(username=uname,email=uemail,password=passw)
    return render(request,"loginForm.html")

def submitDetails(request):
    uname=request.POST.get("username")
    passw=request.POST.get("password")
    user=authenticate(username=uname,password=passw)
    if user is not None:
        return render(request,"home.html",{'username':user})
    else:
        user_names=User.objects.values_list('username',flat=True)
        if uname in user_names:
            return render(request,"loginFrom.html",{'error':'wrong credential!'})
        else:
            return render(request,"register.html",{'error':'register Yourself'})
        

    print("----------------->",uname,passw,user)
    return HttpResponse("hello")