from django.urls import path

from page.views import get_hello, get_calculation, get_info, get_site, get_temur, get_base, get_news, create_news,get_home,get_new,get_update,delete_new,get_id_news

urlpatterns = [

    path('cal/',get_calculation,name='hello'),
    path('bahrom/',get_hello,name='hello'),
    path('',get_info,name = 'info'),
    path('site/',get_site,name = 'site'),
    path('temur/',get_temur,name='temur'),
    path('base/',get_base,name='base'),
    path('news/',get_news,name='list'),
    path('create/',create_news,name='create-news'),
    path('home/',get_home,name='home'),
    path('detail/<int:pk>/',get_new,name='detail-news'),
    path('update/<int:pk>/',get_update,name='update-news'),
    path('delete/<int:pk>/', delete_new, name='delete-news'),
    path('id/',get_id_news,name='get_id'),


]

