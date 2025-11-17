from django.shortcuts import render, redirect, get_object_or_404
from .models import Movie
from .forms import MovieForm
from django.contrib.auth import login, logout, authenticate
from django.contrib.auth.models import User
from django.contrib import messages

def home(request):
    movie = Movie.objects.all()

    context = {
        "movie": movie
    }
    return render(request, 'main.html', context=context)

def create_view(request):
    if request.method == "POST":
        form = MovieForm(request.POST, request.FILES)

        if form.is_valid():
            Movie.objects.create(
                title=form.cleaned_data.get("title"),
                year=form.cleaned_data.get("year"),
                genre=form.cleaned_data.get("genre"),
                during=form.cleaned_data.get("during"),
                desc=form.cleaned_data.get("desc"),
                poster=form.cleaned_data.get("poster"),
                rejisor=form.cleaned_data.get("rejisor"),
                actor=form.cleaned_data.get("actor"),
            )
            return redirect('home')
        else:
            return render(request, 'create.html', {"form": form})

    form = MovieForm()
    return render(request, 'create.html', {"form": form})

def delete(request, id):
    movie = get_object_or_404(Movie, id=id)
    if request.method == "POST":
        movie.delete()
        return redirect('home')
    return render(request, 'delete.html', {"movie": movie})

def detail(request, id):
    movie = get_object_or_404(Movie, id=id)

    return render(request, 'detail.html', {"movie": movie})


def update(request, id):
    movie = get_object_or_404(Movie, id=id)

    if request.method == "POST":
        form = MovieForm(request.POST, request.FILES)
        if form.is_valid():
            data = form.cleaned_data
            movie.title = data['title']
            movie.year = data['year']
            movie.genre = data['genre']
            movie.during = data['during']
            movie.desc = data['desc']
            movie.rejisor = data['rejisor']
            movie.actor = data['actor']

            poster = data.get('poster')
            if poster:
                movie.poster = poster  
            movie.save()
            return redirect('detail', id=movie.id)  
       
    else:
        initial_data = {
            'title': movie.title,
            'year': movie.year,
            'genre': movie.genre,
            'during': movie.during,
            'desc': movie.desc,
            'rejisor': movie.rejisor,
            'actor': movie.actor,
        }
        form = MovieForm(initial=initial_data)

    return render(request, 'update.html', {'form': form, 'movie': movie})


def main(request):
    movie = Movie.objects.all()

    context = {
        "movie": movie
    }
    return render(request, 'main.html', context=context)

def register_view(request): 
    
    if request.method == "POST": 
        username = request.POST.get('username')
        email = request.POST.get('email')
        password = request.POST.get('password')
        confirm_pass = request.POST.get('confirm_pass')

        if password != confirm_pass: 
            messages.error(request, "password don't match!")
            return render(request, 'register.html')

        if User.objects.filter(username=username).exists():
            messages.error(request, "bunday username mavjud!")
            return render(request, "register.html") 
        
        User.objects.create_user(
            username = username,
            email = email,
            password = password
        )

        return redirect('main')
              
    return render(request, 'register.html')

def login_view(request): 
    if request.method == "POST": 
        username = request.POST.get("username")
        password = request.POST.get("password")

        user  = authenticate(username=username, password=password)
        if user:
            login(request, user)
            return redirect('main')
        
    return render(request, 'login.html') 


def forget_password(request): 
    return render(request, 'forget_password.html')