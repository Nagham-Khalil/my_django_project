from django.shortcuts import render,redirect
from .models import post
from .forms import post_form
from django.contrib import messages
# Create your views here.
def home(request):
    return render(request,'home.html')
def post_list(request):
    posts = post.objects.all()
    return render(request,'post_list.html',{'posts': posts})

def contact_view(request):

    if request.method =='POST':
        form=post_form(request.POST)
        if form.is_valid():
            name = form.cleaned_data.get('name','user')
            my_post=form.save(commit=False)
            my_post.save()
            messages.success(request, f"thank you {name}")
            return redirect('post_list')
    else:
         form = post_form()
    return render(request,'contact.html',{"form": form})