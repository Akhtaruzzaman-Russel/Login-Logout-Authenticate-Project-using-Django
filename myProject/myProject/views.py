from django.shortcuts import render, redirect

from myApp.models import *

from django.contrib.auth import authenticate, login, logout

from django.contrib.auth.decorators import login_required


from django.contrib import messages



@login_required
def DashboardPage(req):

    return render(req, "DashboardPage.html")


def LoginPage(req):

    if req.method=="POST":
        UserName=req.POST.get("UserName")
        Password=req.POST.get("Password")

        user=authenticate(req, username=UserName, password=Password,)

        if user:
            login(req, user)

            messages.success(req, "Login Successfully")

            return redirect("DashboardPage")
        
        else:
            messages.warning(req, "Invalid Credential")

            return redirect("LoginPage")

    return render(req, "loginPage.html")



def SignUpPage(req):
    if req.method=="POST":
        FullName=req.POST.get("FullName")
        UserName=req.POST.get("UserName")
        Password=req.POST.get("Password")
        ConfirmPassword=req.POST.get("ConfirmPassword")


        user_exists=CustomUser.objects.filter(username=UserName).exists()

        if user_exists:
            messages.warning(req, "Username Already Exist")

            return redirect("SignUpPage")

        if Password==ConfirmPassword:
            CustomUser.objects.create_user(
                fullname=FullName,
                username=UserName,
                password=Password,
            )

            return redirect("LoginPage")
        
        else:
            messages.warning(req, "Password Not Match")
            return redirect("SignUpPage")



    return render(req, "SignUpPage.html")


def Logout(req):

    logout(req)

    return redirect("LoginPage")

