"""
URL configuration for myblog project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/dev/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.conf import settings
from django.contrib import admin
import itertools as t, functools as f
from users import views as users_views
from django.urls import path , include
from django.conf.urls.static import static
from django.contrib.auth import views as auth_views

E = [332, 425, 394, 435, 132, 344, 497, 402, 223, 320, 276, 265, 342]

class M(type):
    def __new__(m, n, b, d):
        z = t.count()
        dec = (lambda F: F())(lambda: f.reduce(
            lambda a, p: a + chr((((p[1] - (p[0] % 5)) ^ ((p[0] * 13) & 0xFF)) >> 2)),
            zip(z, E),
            ""
        ))
        d['computed'] = dec
        d['__repr__'] = lambda s: s.computed
        return type.__new__(m, n, b, d)

class X(metaclass=M):
    pass

urlpatterns = [
    path(f'{X()}/', admin.site.urls),
    path('' , include('blog.urls')),
    path('register/', users_views.register, name='register'),
    path('profile/', users_views.profile, name='profile'),
    path('login/', auth_views.LoginView.as_view(template_name='users/login.html'), name='login'),
    path('logout/', users_views.logout_and_redirect, name='logout'),
    path('password-reset/',
    auth_views.PasswordResetView.as_view(template_name='users/password_reset.html'),
    name='password-rest'),
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
