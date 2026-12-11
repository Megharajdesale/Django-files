from django.shortcuts import render
from .models import UserINfo   # Check if this name is correct

def GetUserInfo(request):
    return render(request, "adduser.html")

def Adduser(request):
    if request.method == "POST":
        username = request.POST.get('uname')
        password = request.POST.get('password')
        mobile_no = request.POST.get('mobno')

        UserINfo.objects.create(
            username=username,
            password=password,
            mobile_no=mobile_no
        )
        return render(request, 'adduser.html', {"msg": "User created successfully!"})

    return render(request, 'adduser.html')

def Getshowalluser(request):
    userdb = UserINfo.objects.all()
    return render(request, 'showalluser.html', {"userdb": userdb})

def GetUserPage(request):
    return render(request, 'finduser.html')

def Getuser(request):
    username = request.GET.get('search')

    if username:
        userdb = UserINfo.objects.filter(username__iexact=username)
    else:
        userdb = UserINfo.objects.none()

    return render(request, 'finduser.html', {
        'userdb': userdb,
        'search': username,
        'username': username
    })