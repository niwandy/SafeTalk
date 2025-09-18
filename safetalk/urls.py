from django.contrib import admin
from django.urls import path
from users.views import welcome_page, signup_view, login_view, logout_view
from clients.views import client_dashboard
from counselors.views import counselor_dashboard
from administrators.views import admin_dashboard

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', welcome_page, name='welcome'),
    path('signup/', signup_view, name='signup'),
    path('login/', login_view, name='login'),
    path('logout/', logout_view, name='logout'),
    path('client/', client_dashboard, name='client_dashboard'),
    path('counselor/', counselor_dashboard, name='counselor_dashboard'),
    path('admin-dashboard/', admin_dashboard, name='admin_dashboard'),
]
