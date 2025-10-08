from django.shortcuts import render,redirect
from .models import*

# Create your views here.

def index(request):
    if request.POST:

        name=request.POST['name']
        age = request.POST['age']
        subject = request.POST['subject']

        uid = User.objects.create(name=name,
                                  age=age,
                                  subject=subject)
        return redirect('form')
    else: 
        return render(request,'index.html')

def form(request):
    uid = User.objects.all()
    con = {
        'uid' : uid
    }
       
    return render(request,'form.html',con)

def delete(request,id):
    uid = User.objects.get(id=id)
    uid.delete()

    return redirect('form')

def update(request,id):
    uid = User.objects.get(id=id)

    if request.POST:
        name = request.POST['name']
        age = request.POST['age']
        subject = request.POST['subject']

        uid.name = name
        uid.age = age
        uid.subject = subject
        uid.save()

        return redirect('form')
    else:
        return render(request,'form.html')