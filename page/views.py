from django.db.models.fields import return_None
from django.http import HttpResponse
from django.shortcuts import render, redirect
from django.template.defaultfilters import title

from page.models import News

# Create your views here.


def get_hello(request):
    return HttpResponse("Salom Django")

def get_calculation(request):
    a=77
    a+=11
    b=55
    d=a-b
    return HttpResponse(f"<p>{a}-{b}={d}</p>")


def get_info(request):
    name='Vali'
    number=20
    hobbies=['chakish','uchish','futbol']
    baha_vada=['sovga','uchrashuv','zisha']
    buyumlari=['kitob: tarix','tel: 330','playstation:5']
    context={
        'ism':name,
        'odat':hobbies,
        'vada':baha_vada,
        'narsala':buyumlari
    }
    return render(request,'page/list.html',context)


def get_site(request):
    return render(request,'page/site.html')


def get_ali(request):
    name='ali'
    context= {
        'ism':name
    }
    return render(request,'page/ali.html', context)


def get_temur(request):
    name='Temur'
    course=2
    context= {
        'ism':name,
        'course':course
    }
    return render(request,'page/temur.html',context)

def get_base(request):
    return render(request,'base.html')


def get_news(request):
    news=News.objects.all()
    context= {
        'news':news
    }
    return  render(request,'page/list.html',context)

def create_news(request):
    if request.method=='POST':
        title=request.POST.get('title')
        print(title)
        content=request.POST.get('content')
        print(content)
        if title and content:
            News.objects.create(
                title=title,
                content=content
            )
            return redirect('list')
    else:
        return render(request,'page/News.html')

