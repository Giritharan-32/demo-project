from django.urls import path
from.views import *

urlpatterns = [
    path('home/',home,name='home'),
    path('',loginpage,name='loginpage'),
    path('registerpage/',registerpage,name='registerpage'),
    path('logoutpage',logoutpage,name='logoutpage'),
    
]
