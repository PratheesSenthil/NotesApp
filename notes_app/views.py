from bson import ObjectId
from django.shortcuts import render, redirect
from .models import User,Notes
from django.contrib.auth import authenticate,login,logout
# Create your views here.


def index(request):
    if request.user.is_authenticated:
        try:
            notes= Notes.objects.filter(user=request.user)
            if notes is not None:
                return render(request,'index.html',{'notes':notes,'user':request.user})
            else:
                return render(request,'index.html',{'user':request.user})
        except:
            return render(request,'error.html',{'message':'Cannot fetch the notes of the user'})
    else:
        return render(request,'index.html',{'user':request.user})

def register(request):
    if request.method == 'POST':
        username=request.POST['username']
        email=request.POST['email']
        password=request.POST['password']

        try:
            user=User.objects.create_user(username=username,email=email,password=password)
            user.save()
        except:
            return render(request,'error.html',{'message':"Error messgae: user not saved "})

        return render(request,'login.html')
    else:
        return render(request,'register.html')


def login_view(request):
    if request.method == 'POST':
        username=request.POST['username']
        password=request.POST['password']

        user=authenticate(request,username=username,password=password)

        if user is not None:
            login(request,user)
            return redirect('index')
        else:
            return render(request,'login.html',{'error':'username or password is wrong'})
    else:
        return render(request,'login.html')


def logout_view(request):
    logout(request)
    return redirect('login')


def add_notes(request):
    if request.method == 'POST':
        title=request.POST['title']
        description=request.POST['desc']
        user=request.user
        note=Notes(user=user,title=title,description=description)
        note.save()
        return redirect('index')
    else:
        return render(request,'add.html')

def delete_note(request,id):
    try:
        note=Notes.objects.get(id=id)
        note.delete()
        return redirect('index')
    except:
        return render(request,'error.html',{'message':'Cannot delete the Note'})


def update_note(request, id):
   note = Notes.objects.filter(pk=ObjectId(id), user=request.user).first()
   if request.method == 'POST':
       title=request.POST['title']
       description=request.POST['desc']
       note.title=title
       note.description=description
       note.save()
       return redirect('view', id=str(note.id))
   else:
       return render(request, 'update.html', {'note': note})

def view_note(request,id):
    try:
        note = Notes.objects.filter(pk=ObjectId(id),user=request.user).first()
        return render(request, 'view.html', {'note': note})
    except:
        return render(request,'error.html',{'message':'Cannot view the Note'})






