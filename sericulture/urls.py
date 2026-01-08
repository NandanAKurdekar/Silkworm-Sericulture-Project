"""sericulture URL Configuration

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/2.0/topics/http/urls/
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
from django.conf.urls import url
from django.contrib import admin

from sericulture import settings
from django.conf.urls.static import static
from smis import views



urlpatterns = [
    url('admin/', admin.site.urls),
    url('^$', views.user_login, name="login"),
    url('index/$', views.index, name="index"),
    url("registration/$", views.registration, name="registration"),

    url('logout/$', views.user_logout, name="user_logout"),
    url('quality_check/$', views.quality_check, name="quality_check"),
    url('Form2/$', views.Form2, name="Form2"),
    #url('cacoon_size/$', views.cacoon_size, name="cacoon_size"),
    url('Form3/$', views.Form3, name="Form3"),
    url('Form4/$', views.Form4, name="Form4"),
    url('get_form1/(?P<id>\d+)/$', views.get_form1, name="get_form1"),
    url('get_form2/(?P<id>\d+)/$', views.get_form2, name="get_form2"),
    url('get_form4/(?P<id>\d+)/$', views.get_form4, name="get_form4"),
    url('registration/$', views.registration, name="registration"),
    url('report_reg_all/$', views.report_reg_all, name="report_reg_all"),
    url('report_indvidual/$', views.report_indvidual, name="report_indvidual"),
    url('report_mull_all/$', views.report_mull_all, name="report_mull_all"),
    url('report_prod_all/$', views.report_prod_all, name="report_prod_all"),
    url('report_sub_all/$', views.report_sub_all, name="report_sub_all"),
    url('update_farmer/(?P<id>\d+)/$', views.update_farmer, name="update_farmer"),
    url('delete_farmer/(?P<id>\d+)/$', views.delete_farmer, name="delete_farmer"),



]+ static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)

