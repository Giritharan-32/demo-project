from django.shortcuts import render,redirect
from.models import *
# Create your views here.
def home(request):
    userdata=info.objects.all()
    return render(request,'home.html',{'userdata':userdata})


def loginpage(request):
    return render(request,'login.html')
        
def registerpage(request):
    if request.method=='POST':
        name=request.POST.get('name')
        gmail=request.POST.get('gmail')
        password=request.POST.get('password')
        image=request.POST.get('image')


        info.objects.create(
            name=name,
            gmail=gmail,
            password=password,
            image=image
        )
        return redirect('registerpage')
    return render(request,'register.html')

def loginpage(request):
    if request.method=='POST':
        name=request.POST.get('name')
        password=request.POST.get('password')

        user=info.objects.filter(name=name,password=password).first()

        if user:
            request.session['name']=user.name
            return redirect('home')
        else:
            messages.error(request,"invalid username or password")

    return render(request,'login.html')
    
def logoutpage(request):
    request.session.flush()
    return redirect('loginpage')    






