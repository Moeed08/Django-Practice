from django.http import HttpResponse
from .model import UserProfile
from django.views.decorators.csrf import csrf_exempt
from .model import UserProfile
from .serializer import UserProfileSerializer
from rest_framework import viewsets


def user_home(request):
    return HttpResponse("Welcome to the User Module Home Page")

@csrf_exempt
def addUser(request):
    if request.method=='POST':
        user=UserProfile.objects.create(
            username=request.POST.get('username'),
            email=request.POST.get('email'),
            first_name=request.POST.get('first_name'),
            last_name=request.POST.get('last_name'),
            date_joined=request.POST.get('date_joined'),
            dob=request.POST.get('dob')
        )
    if user:
        return HttpResponse(f"User {user.username} added successfully.",status=200)

@csrf_exempt
def getUserInfo(request,username):
    if request.method=='GET':
        #username=request.GET.get('username')
        # if not username:
        #     print("USername variable is null")
        user=UserProfile.objects.get(username=username)
        print(user)
        user_info=f"Username: {user.username}, Email: {user.email}, First Name: {user.first_name}, Last Name: {user.last_name}, Date Joined: {user.date_joined}, DOB: {user.dob}"
        #print(user_info)
        return HttpResponse(user_info,status=200)


class UserViewSet(viewsets. ModelViewSet):
    queryset = UserProfile.objects.all()
    serializer_class = UserProfileSerializer

    