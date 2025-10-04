from django.shortcuts import render, HttpResponse
from home.models import Contact
from .models import IceCream

# Create your views here.
def index(request):
    context = {          #set of variables
        'variabl'
        'e' : "Hey!!",
        "variable2" : "How are you?"
    }
    # return HttpResponse("this is home page")
    return render(request, 'index.html', context)

def about(request):
    return render(request, 'about.html')

def services(request):
    return render(request, 'services.html')

def contact(request):
    success = ""
    if request.method == "POST":
        name = request.POST.get('name')
        email = request.POST.get('email')
        phone = request.POST.get('phone')
        message = request.POST.get('message')
        if name and email and message:  # required fields validation
            contact = Contact(name=name, email=email, phone=phone, message=message)
            contact.save()
            success = "Your message has been sent!"
        else:
            success = "Please fill in all required fields."


    return render(request, 'contact.html', {'success':success})

def search(request):
    query = request.GET.get('q', '')
    results = IceCream.objects.filter(name__icontains=query) if query else IceCream.objects.none()
    return render(request, 'search.html', {'results': results, 'query': query})