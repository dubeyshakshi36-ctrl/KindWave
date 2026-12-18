from django.shortcuts import render, redirect
from .models import Contact
from .models import Donate
from .models import Register
from .models import Login

def Index(request):
    return render(request, 'Index.html')


def About(request):
    return render(request, 'About.html')


def Gallery(request):
    return render(request, 'Gallery.html')

def QR(request):
    return render(request,'QR.html')

def Events(request):
    return render(request, 'Events.html')

def dashboard(request):
    return render(request, 'dashboard.html')




def contact(request):
    if request.method == "POST":

        name = request.POST.get("name")
        email = request.POST.get("email")
        subject = request.POST.get("subject")
        message = request.POST.get("message")
        Contact.objects.create(
            name=name,
            email=email,
            subject=subject,
            message=message
        )

        return redirect("/contact")

    return render(request, "Contact.html")

#data show
def Contactdata(request):
    students=Contact.objects.all()

    return render(request,"Contactdata.html",{
        "students":students
    })


def register(request):
    if request.method == "POST":

        name = request.POST.get("name")
        email = request.POST.get("email")
        phone = request.POST.get("phone")
        password = request.POST.get("password")
        confirm_password = request.POST.get("confirm_password")

        Register.objects.create(
            name=name,
            email=email,
            phone=phone,
            password=password,
            confirm_password=confirm_password,
        )

        return redirect("/register")

    return render(request, "Register.html")

#data show
def RegisterData(request):
    register=Register.objects.all()

    return render(request,"RegisterData.html",{
        "register":register
    })

def QR(request):
    return render(request, 'QR.html')




def donate(request):
    if request.method == "POST":
        name = request.POST.get("name")
        email = request.POST.get("email")
        message = request.POST.get("message")
        donate_amount = request.POST.get("number")

        if name and email and donate_amount:
            Donate.objects.create(
                name=name,
                email=email,
                message=message,
                donate_amount=donate_amount,
            )
            return redirect("QR")

    return render(request, "Donate.html")


#show data
def DonateData(request):
    donate=Donate.objects.all()
    return render(request,"DonateData.html",{
        "donate":donate
    })

def login(request):
    if request.method == "POST":
        email = request.POST.get("email")
        password = request.POST.get("password")

        login.objects.create(
            email=email,
            password=password

        )

        Login.objects.create(
    email=email,
    password=password
)

        return redirect("/login")
    return render(request, 'login.html')
