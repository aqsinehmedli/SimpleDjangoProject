from django.shortcuts import render,redirect
from django.contrib.auth.decorators import login_required
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth import login
def register(request):
    if request.method == 'POST':
        form = UserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect('login')   # sənin list URL adın nədirsə onu yaz
    else:
        form = UserCreationForm()     # GET sorğusunda burda form yaradılır

    return render(request, 'registration/register.html', {'form': form})