from django.urls import path

from users.views import authorization,registration,client,logout
app_name = 'users'

urlpatterns = [
    path('authorization/',authorization,name='authorization'),
    path('registration/',registration,name='registration'),
    path('client/',client,name='client'),
    path('logout/',logout,name='logout'),
]
