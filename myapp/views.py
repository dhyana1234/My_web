from django.shortcuts import redirect, render

from myapp.models import*



# Create your views here.
def home(request):
    # request.session["username"]="This is Username"
    # return render(request,'home.html')
    if request.session.get('name'):
        return redirect("/about/")

    if request.method == "POST":
        username = request.POST.get('username')
        password = request.POST.get('password')
        userinfo = AdminUserMaster.objects.filter(admEmail=username,admPassword=password).first()
        if userinfo:
            request.session["name"]=userinfo.admName
            request.session["email"]=userinfo.admEmail
            return redirect('/about/')
        
        else:
            errorMessage = "Invalid Credentials."
            return render(request,'home.html',{"message":errorMessage})
    return render(request,'home.html')

def about(request):
    if request.session.get('name'):
        return render(request,'about.html',)
    else:
        return redirect('/home/')

def logout(request):
    request.session.flush()
    return redirect('/home/')
    
        


# def about(request):
#     return render(request,'about.html',)
