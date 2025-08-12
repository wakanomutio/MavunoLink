from django.urls import path
from . import views

app_name = 'verification'

urlpatterns = [
    path('verify/', views.verify_input, name='verify_input'),
    path('flag/', views.flag_product, name='flag_product'),
]
