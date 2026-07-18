from django.shortcuts import render, redirect
from .models import *
from django.contrib.auth import get_user_model
from django.contrib import messages
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required

User = get_user_model()
# Create your views here.
@login_required(login_url='/login')
def home (request):
    if request.method == 'POST':
        data = request.POST

        rn = data.get('Receipe_n')
        Receipe_Descriptions = data.get('Receipe_Descriptions')
        Receipe_Image = request.FILES.get('Receipe_Image')
        
        Receipe.objects.create(
            Receipe_Name = rn,
            Receipe_Descriptions = Receipe_Descriptions,
            Receipe_Image = Receipe_Image,
        )
        return redirect ('home')
    
    queryset = Receipe.objects.all()
    
    

    if request.GET.get('search'):
        queryset = queryset.filter(Receipe_Name__icontains = request.GET.get('search'))

    context = {'receipes': queryset, }

    return render(request, 'home.html', context)

def delete_receipe(request, id):
    queryset = Receipe.objects.get(id = id)
    queryset.delete()
    return redirect ('home')

def update_receipe(request, id):
    queryset = Receipe.objects.get(id = id)

    if request.method == 'POST':
        data = request.POST
        rn = data.get('Receipe_n')
        Receipe_Descriptions = data.get('Receipe_Descriptions')
        Receipe_Image = request.FILES.get('Receipe_Image')

        queryset.Receipe_Name = rn
        queryset.Receipe_Descriptions = Receipe_Descriptions

        if Receipe_Image:
            queryset.Receipe_Image = Receipe_Image
        queryset.save()
        return redirect ('home')

    context = {'receipe': queryset}
    return render(request, 'update_receipe.html', context)

def login_page(request):
    if request.method == 'POST':
        data = request.POST
        username = data.get('username')
        password = data.get('password')

        if not User.objects.filter(username = username).exists():
            messages.error(request, 'Invaild username')
            return redirect('/login')
        
        user = authenticate(username = username, password = password)

        if user is None:
            messages.error(request, 'Invaild password')
            return redirect('/login')
        else:
            login(request, user)
            return redirect('home')
            
    return render(request, 'login.html')

def logout_page(request):
    logout(request)
    return redirect('/login')

def register_page(request):
    
    if request.method == 'POST':
        data = request.POST
        first_name = data.get('first_name')
        last_name = data.get('last_name')
        username = data.get('username')
        password = data.get('password')
        Phone_Number = data.get('phnumber')
        bio = data.get('bio')
        dp = request.FILES.get('dp')

        user = User.objects.filter(username = username)
        if user.exists():
            messages.info(request, 'username already exists !')
            return redirect('/register')

        user = User.objects.create(
            first_name = first_name,
            last_name = last_name,
            username = username,
        )
        user.Phone_Number = Phone_Number
        user.Bio = bio
        user.Profile_picture = dp
        user.set_password(password)
        user.save()
        messages.info(request, 'Register Successfully !!')
        return redirect('/register')


    return render(request, 'register.html')