from django.shortcuts import render, HttpResponse
from django.contrib import messages 
from myapp.models import Contact
from datetime import datetime
# Create your views here.
def index(request):
    context={
        'variable1':'this is sent',
        'variable2':'Nandini is great'
    }

    return render(request,'index.html',context)
    # return HttpResponse("this is home page")
def about(request):
    return render(request,'about.html')
def icecream(request):
    return render(request,'icecream.html')
def softy(request):
    return render(request,'softy.html')
def familypack(request):
    return render(request,'familypack.html')
def contact(request):
    if request.method=="POST":
        name=request.POST.get('name')
        email=request.POST.get('email')
        phone=request.POST.get('phone')
        desc=request.POST.get('desc')
        contact=Contact(name=name,email=email,phone=phone,desc=desc,date=datetime.today())
        contact.save()
        messages.success(request, "Your message has been sent!")
    return render(request,'contact.html')