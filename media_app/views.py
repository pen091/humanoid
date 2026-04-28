from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from .forms import MediaUploadForm
from .models import MediaFile

# Create your views here.

@login_required
def home(request):
    files = MediaFile.objects.filter(user=request.user)
    return render(request, "home.html", {"files": files})

@login_required
def upload(request):
    if request.method == "POST":
        form = MediaUploadForm(request.POST, request.FILES)
        if form.is_valid():
            obj = form.save(commit=False)
            obj.user = request.user
            obj.save()
            return redirect("home")
    else:
        form = MediaUploadForm()

    return render(request, "upload.html", {"form": form})
