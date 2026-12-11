from django.urls import path
from . import views

urlpatterns = [
    path('getuserinfo/', views.GetUserInfo, name="Getuserinfo"),
    path('Adduser/', views.Adduser, name="Adduser"),
    path('getshouserpage/', views.Getshowalluser, name='getshouserpage'),
    path('GetUserPage/',views.GetUserPage, name='GetUserPage'),
    path('Getuser/',views.Getuser, name='Getuser'),

    
]
