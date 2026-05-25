from django.urls import path

from page.views import get_hello, get_calculation, get_info, get_site, get_temur, get_base, get_news, create_news

urlpatterns = [

    path('cal/',get_calculation,name='hello'),
    path('bahrom/',get_hello,name='hello'),
    path('',get_info,name = 'info'),
    path('site/',get_site,name = 'site'),
    path('temur/',get_temur,name='temur'),
    path('base/',get_base,name='base'),
    path('news/',get_news,name='list'),
    path('create/',create_news,name='create-news'),

]

