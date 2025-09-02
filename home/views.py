from urllib import request
from django.shortcuts import redirect, render
from .models import*
from django.contrib.auth.models import User
from django.contrib.auth.hashers import check_password
from django.http import HttpRequest
from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login

# Create your views here.
def login(request):
     if request.session.get('name'):
        return redirect("/manage/dashboard/")

     if request.method == "POST":
           username = request.POST.get('username')
           password = request.POST.get('password')
           userinfo = AdminUserMaster.objects.filter(Adm_Email=username,Adm_Password=password).first()

           if userinfo:
            request.session["name"]=userinfo.Adm_Name
            request.session["email"]=userinfo.Adm_Email
            return redirect('/manage/dashboard/')
        
           else:
            errorMessage = "Invalid Credentials."
            return render(request,'login.html',{"message":errorMessage})
     return render(request,'login.html')  


def catelist(request):
    if request.method=="POST":
        data=request.POST
        CtmName=data.get('CtmName')
        CtmSeqno=data.get('CtmSeqno')

        CtmSlug = CtmName
        CtmStatus = True

        print(CtmName) 
        print(CtmSlug)
        print(CtmStatus)
        print(CtmSeqno)
        
        CategoryMaster.objects.create(
            CtmName=CtmName,
            CtmSlug=CtmSlug,
            CtmStatus=CtmStatus,
            CtmSeqno=CtmSeqno,
            
        )
    queryset=CategoryMaster.objects.all()
    return render(request,'category.html',{"queryset":queryset})

def catEdit(request,id):
    catData = CategoryMaster.objects.get(id=id)
    
    if request.method == "POST":
        
        print("Post Method")
        name = request.POST.get("name")
        cId = request.POST.get("id")
        seqno = request.POST.get("seqno")

        slug = name.lower().replace(" ","-")
        status = True

        if request.POST.get("status") == None:
            status = False
        isSeqNo = CategoryMaster.objects.filter(CtmSeqno=seqno).first()
        

        if isSeqNo:
            print("record exist")
            id1 = str(isSeqNo.id)
            id2 = str(cId)
            if id1==id2:
                print("id match")
                catData.CtmName=name
                catData.CtmSlug=slug
                catData.CtmSeqno=seqno
                catData.CtmStatus=status
                catData.save()
                return redirect('/manage/categoty_table/')
            else:
                print("id not match")
                errorMsg="seq no is already exist"
                return render(request,"catedit.html", {"errorMsg":errorMsg,"data":catData})
        else:
            print("edit record")
            print("name = ",catData.id)
            catData.CtmName=name
            catData.CtmSlug=slug         
            catData.CtmSeqno=seqno
            catData.CtmStatus=status
            catData.save()
            return redirect('/manage/categoty_table/')
    return render(request,"catedit.html",{"data":catData})

def artEdit(request,id):
    artData = Article_Master.objects.get(id=id)
    
    if request.method == "POST":
        
        print("Post Method")
        cate = request.POST.get("cate")
        title = request.POST.get("title")
        desc = request.POST.get("desc")
        status = request.POST.get("status")
        
        if 'artImg' in request.FILES:
            artImg = request.FILES['artImg']
            artData.artImg = artImg
        
        if request.POST.get("status") == None:
            status = True                   
        cate = CategoryMaster.objects.filter(id=cate).first()
        artData.artCat=cate
        artData.artTitle=title         
        artData.artDesc=desc
        artData.artStatus=status
        artData.save()
     
        return redirect('/manage/articles/')
    records = CategoryMaster.objects.all()
    return render(request,"artedit.html",{"data":artData,"records":records})


def category_table(request):
     queryset = CategoryMaster.objects.all()
     return render(request, 'category.html', {"queryset": queryset})

def artlist(request):
    article = Article_Master.objects.all()
    print('hello')
    return render(request,"articletable.html",{"articles":article})

def artCreate(request):
    if request.method == "POST":
        artcat = request.POST.get('artCat')
        arttitle = request.POST.get('artTitle')
        description = request.POST.get('artDesc')
        artimage = request.FILES.get('artImg')
        artStatus = True

        a = CategoryMaster.objects.filter(id=artcat).first()
        art = Article_Master.objects.create(
            artCat=a,
            artTitle=arttitle,
            artDesc=description,
            artImg=artimage,
            artStatus=artStatus,
        )
        art.save()
        return redirect('/manage/articles/')
    article = Article_Master.objects.all()
    records = CategoryMaster.objects.all()
    return render(request,"articleform.html", {'article':article,"records":records})
         

def dashboard_view(request):
     if request.session.get('email'):
         return render(request,'dashboard.html')
     else:
         return render(request,'/manage/login/')

def article_view(request):
     return render(request,'articletable.html')

def add_view(request):
     return render(request,'articleform.html')


def category_view(request):
     if request.method=="POST":
        data=request.POST
        CtmName=data.get('CtmName')
        CtmSeqno=data.get('CtmSeqno')

        CtmSlug = CtmName
        CtmStatus = True

        CategoryMaster.objects.create(
            CtmName=CtmName,
            CtmSlug=CtmSlug,
            CtmStatus=CtmStatus,
            CtmSeqno=CtmSeqno,
        )
        return redirect('catelist')
     return render(request, 'addcategory.html')

      

         
def cat_view(request):    #category form
    if request.method=="POST":
        data=request.POST
        CtmName=data.get('CtmName')
        CtmSeqno=data.get('CtmSeqno')

        CtmSlug = CtmName
        CtmStatus = True

        print(CtmName) 
        print(CtmSlug)
        print(CtmStatus)
        print(CtmSeqno)
        
        CategoryMaster.objects.create(
            CtmName=CtmName,
            CtmSlug=CtmSlug,
            CtmStatus=CtmStatus,
            CtmSeqno=CtmSeqno,
            
        )
        return redirect('/manage/catelist/')
    return render(request,'addcategory.html')

def delete_categorytable_view(request,id):
    print("delete")
    queryset = CategoryMaster.objects.get(id = id)
    queryset.delete()
    return redirect('/manage/catelist/')

def artdelete(request,id):
    print("delete")
    data = Article_Master.objects.get(id = id)
    if data:
       data.delete()
    return redirect('/manage/articles/')

def signout(request):
    request.session.flush()
    return redirect('/manage/login/')











