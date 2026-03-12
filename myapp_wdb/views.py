from django.shortcuts import render, redirect
from .models import User, Product

# Create your views here.
def renderIndex(request):
    users = User.objects.all()
    products = Product.objects.all()
    return render(request,'index.html', {'users': users, 'products': products})

def fetchFromForm(request):
    if request.method == "POST":
        username = request.POST['username']
        email = request.POST['email']
        password = request.POST['password']
        User.objects.create(username=username,email=email,password=password)
    return redirect('/')

def deleteUser(request):
    if request.method == "POST":
        uid = request.POST['id']
        User.objects.filter(id=uid).delete()
    return redirect('/')

def updatePage(request):
    if request.method == "POST":
        uid = request.POST['id']
        user = User.objects.get(id=uid)
        return render(request,'update.html',{"users":user})

def updateInformation(request):
    if request.method == "POST":
        uid = request.POST['id']
        newUsername = request.POST['newUsername']
        newEmail = request.POST['newEmail']
        newPassword = request.POST['newPassword']

        # Correct boolean handling
        newStatus = 'newStatus' in request.POST

        User.objects.filter(id=uid).update(
            username=newUsername,
            email=newEmail,
            password=newPassword,
            is_active=newStatus
        )

    return redirect('/')

