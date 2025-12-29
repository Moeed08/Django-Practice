from .views import user_home,addUser,getUserInfo
from  rest_framework.routers import DefaultRouter
from .views import UserViewSet
from django.urls import include,path

router=DefaultRouter()
router.register('users',UserViewSet,basename='user')
urlpatterns = [
    path('api/',include(router.urls)),
    # path('user/add/', addUser, name='add_user'),
    # path('user/info/<str:username>', getUserInfo, name='get_user_info'),
]