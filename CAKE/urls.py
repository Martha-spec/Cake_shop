from django.urls import path
from . import views

urlpatterns = [
    path('', views.landing_page, name='landing'),
    path('login/', views.login_view, name='login'),
    path('dashboard/', views.dashboard, name='dashboard'),
    path('order/', views.place_order, name='place_order'),
    path('orders/', views.cake_list, name='cake_list'),
    path('logout/', views.logout_view, name='logout'),
]
