from django.contrib import admin
from django.urls import path , include
from home.views import *
from vege.views import *
from jinja.views import *
from django.contrib.staticfiles.urls import staticfiles_urlpatterns
from django.conf import settings
from django.conf.urls.static import static
from . import views


urlpatterns = [
    
      path ('',views.all_jinja, name='all_jinja'),
      
      
      ]