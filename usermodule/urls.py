from .views import user_home,addUser,getUserInfo
from django.urls import path


urlpatterns = [
    path('', user_home, name='user_home'),
    path('user/add/', addUser, name='add_user'),
    path('user/info/<str:username>', getUserInfo, name='get_user_info'),
]