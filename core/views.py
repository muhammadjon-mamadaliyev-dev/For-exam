from django.shortcuts import render, redirect, get_object_or_404
from .forms import MovieForm
from.models import Movie

# Create your views here.

def index(request):
     kinolar = Movie.objects.all()
     return render(request, "core/index.html", {"kinolar": kinolar})


from django.shortcuts import render, redirect
from .forms import MovieForm

def create(request):
    if request.method == "POST":
        form = MovieForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect("index")
    else:
        form = MovieForm()
    return render(request, "core/create.html", {"form": form})


def kino(request, kino_id):
    kino = get_object_or_404(Movie, id=kino_id)
    return render(request, 'core/kino.html', {"kino": kino})


def delete(request, kino_id):
    kino = get_object_or_404(Movie, id=kino_id)
    if request.method == "POST":
        kino.delete()
        return redirect('index')
                        
    return render(request, 'core/delete.html', {'kino': kino})



def update(request, id):
    kino = get_object_or_404(Movie, id=id)

    if request.method == "POST":
        form = MovieForm(request.POST, instance=kino)
        if form.is_valid():
            form.save()
            return redirect('index') 
    else:
        form = MovieForm(instance=kino)

    return render(request, 'core/update.html', {'form': form, 'kino': kino})
        