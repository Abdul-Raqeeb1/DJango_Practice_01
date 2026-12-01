from django.urls import path
from . import views

urlpatterns = [
    path('signup',views.account_create,name='account_create'),
    path('login',views.login_user,name='login_page'),
    path('home',views.home,name='home_page'),
    path('logout',views.logout_user,name='logout')

]