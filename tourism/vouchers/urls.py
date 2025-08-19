from django.urls import path

from vouchers.views import tour, decor_add


urlpatterns = [
    path('',tour,name='index'),
    path('decor/add/<int:tour_id>/', decor_add, name='decor_add'),
]