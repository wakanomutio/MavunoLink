from django.urls import path
from . import views

app_name = 'marketplace'

urlpatterns = [
    path('', views.market_home, name='home'),

    path('product/<int:product_id>/', views.product_detail, name='product_detail'),
]
