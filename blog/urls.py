"""
URL configuration for blog project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.2/topics/http/urls/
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
from django.contrib import admin
from django.urls import path
from blog import settings
from django.conf import settings
from django.conf.urls.static import static
from django.contrib.staticfiles.urls import staticfiles_urlpatterns
from home.views import*
from myapp.views import*
from web.views import*

urlpatterns = [
    path('admin/', admin.site.urls),
    path('manage/login/',login, name="login"),
    path('manage/dashboard/',dashboard_view, name="dashboard_view"),
    path('manage/article_view/', article_view, name="article_view"),
    path('manage/category_views/', category_view, name="category_views"), 
    path('manage/add_view/',add_view,name="add_view"),
    path('manage/cat_view/',cat_view,name="cat_view"),
    path('home/',home ,name='home'),
    path('about/',about,name='about'),
    path('logout/',logout),
    path('signout/',signout),
    path('manage/categoty_table/',category_table),
    path('manage/catelist/',catelist),
    path('manage/category/delete/<int:id>',delete_categorytable_view,),
    path('manage/edit/<int:id>',catEdit,),
    path('manage/articles/',artlist,name="articlelist") ,  #articletable.html
    path('manage/articles/create/',artCreate,name="articleCreate"),  #articleform
    path('manage/articlelist/delete/<int:id>',artdelete,name='articledelete'),
    path('manage/artedit/<int:id>',artEdit),
    path('web_home/',web_home,name='web_home'),
    path('collections/',collections,name='collections'),
    path('web_about/',webabout_view,name='web_about'),
    path('contact/',contact,name='contact'),
    path('bangles/',bangles,name='bangles'),
    path('bracelate/',bracelate,name='bracelate'),
    path('earings/',earings,name='earings'),
    path('product/<int:id>',necklace,name='necklace'),
    path('catneckthird/<int:id>',catneckthird,name='catneckthird'),
    path('catnecktwo/',catnecktwo,name='catnecktwo'),
    path('catneckone/',catneckone,name='catneckone'),
    path('catnecklace/',catnecklace,name='catnecklace'),
    path('pandent/',pandent,name='pandent'),
    path('ring/',ring,name='ring'),
   
    # path('manage/category/',category)


]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)

urlpatterns += staticfiles_urlpatterns()

