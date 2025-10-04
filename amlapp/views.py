from django.shortcuts import render

# Create your views here.
from django.shortcuts import render

# Create your views here.

def demo(request):
    return render(request,'index.html')

def about(request):
    return render(request,'about-us.html')

def blogsingle(request):
    return render(request,'blog-single.html')


def blog(request):
    return render(request,'blog.html')


def contact(request):
    return render(request,'contact.html')


def gallery(request):
    return render(request,'gallery.html')


def main(request):
    return render(request,'main.html')


def schedule(request):
    return render(request,'schedule.html')

def cricket(request):
    return render(request,'cricket.html')

