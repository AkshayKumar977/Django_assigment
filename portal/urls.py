from django.urls import path
from . import views
urlpatterns = [
    path('',views.user_login,name = 'login'),
    path('dashboard/',views.dashboard,name = 'dashboard'),
    path('form/',views.fill_form,name = 'form'),
    path('logout/',views.user_logout,name = 'logout')
]