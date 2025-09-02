from django.shortcuts import render

from home.models import*

# Create your views here.
def web_home(request):
     return render(request,'myweb_home.html')

def collections(request):
     dynemic=Article_Master.objects.all()
     categoryist=CategoryMaster.objects.all()
     return render(request,'myweb_collection.html',{"dynemic":dynemic,"queryset":categoryist})


def webabout_view(request):
          return render(request,'myweb_about.html')

def contact(request):
       return render(request,'myweb_contact.html')

def bangles(request):
       return render(request,'myweb_bangles.html')

def bracelate(request):
       return render(request,'myweb_bracelate.html')

def earings(request):
       return render(request,'myweb_earings.html')

def necklace(request,id):
       dynemic=Article_Master.objects.filter(id=id).first()
       return render(request,'myweb_necklace.html',{'dynemic':dynemic})

def catnecklace(request):
       return render(request,'catnecklace.html')
def catneckthird(request):
       return render(request,'catneck3.html')
def catnecktwo(request):
       return render(request,'catneckl2.html')
def catneckone(request):
       return render(request,'catneck1.html')

def pandent(request):
       return render(request,'myweb_pandent.html')

def ring(request):
       return render(request,'myweb_ring.html')
