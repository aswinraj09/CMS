from django.shortcuts import render, redirect
from . models import user_tbl
from cms_admin.models import *

def userHome(request):
    return render(request, 'index.html')

def userAbout(request):
    return render(request, 'about.html')

def userFeatures(request):
    return render(request, 'features.html')

def userTerms_and_conditions(request):
    return render(request, 'terms_and_conditions.html')

def userPrivacy_policy(request):
    return render(request, 'privacy_policy.html')

def userRegister(request):
    if request.method == 'GET':
        return render(request, 'user_register.html')

    if request.method == 'POST':
        fname = request.POST['name']
        email = request.POST['email']
        phone = request.POST['phone']
        password = request.POST['password']
        confirm_password = request.POST['confirm_password']

        if user_tbl.objects.filter(user_email=email):
            return render(request, 'user_register.html', {'emailError': 'Email already exists'})

        if user_tbl.objects.filter(user_number=phone):
            return render(request, 'user_register.html', {'phoneError': 'Phone number already exists'})

        obj = user_tbl.objects.create(user_name=fname, user_email=email, user_number=phone, user_password=password, user_confirm_password=confirm_password)

        return redirect('user-login')

def userLogin(request):
    if request.method == 'POST':
        em = request.POST['email']
        ps = request.POST['password']
        obj = user_tbl.objects.filter(user_email = em, user_password = ps)
        if obj:
            for i in obj:
                request.session['userid'] = i.id
            return redirect('complaint')
        else:
            return render(request, 'user_login.html', {'loginError' : 'Invalid email or password'})
    return render(request, 'user_login.html')
        
def userLogout(request):
    if request.session['userid']:
        request.session.flush()
        return redirect('user-login')
    else:
        return redirect('home')

def userProfile(request):
    uid = request.session['userid']
    obj = user_tbl.objects.get(id = uid)
    return render(request, 'user_profile.html', {'user' : obj})

def user_editProfile(request):
    uid = request.session['userid']
    obj = user_tbl.objects.get(id = uid)
    return render(request, 'user_edit_profile.html', {'user' : obj})

def user_updateProfile(request):
    if request.method == 'POST':
        nm = request.POST['name']
        em = request.POST['email']
        ph = request.POST['phone']
        ps = request.POST['password']
        uid = request.session['userid']
        obj = user_tbl.objects.get(id = uid)
        obj.user_name = nm
        obj.user_email = em
        obj.user_number = ph
        obj.user_password = ps
        obj.save()
        if obj:
            return redirect('profile')
        else:
            return redirect('user-edit')
    return render(request, 'user_edit_profile.html')

def userComplaint(request):
    return render(request, 'user_complaint.html')

def registerComplaint(request):
    userid = request.session['userid']
    if request.method == 'POST':
        user = user_tbl.objects.get(id = userid)
        sub = request.POST['sub']
        des = request.POST['des']
        doc = request.FILES['doc']
        obj = complaints_tbl.objects.create(
            user = user,
            complaint_subject = sub,
            complaint_details = des,
            complaint_files = doc
        )
        obj.save()
        if obj:
            return redirect('complaint')
    return render(request, 'complaint_registration.html')

def userHistory(request):
    uid = request.session['userid']
    obj = complaints_tbl.objects.filter(user = uid)
    if obj:
        return render(request, 'user_history.html', {'complaint' : obj})
    else:
        return render(request, 'user_history.html', {'empty' : 'You dont have any complaints'})
    
def user_complaint_detail(request, cid):
    obj = complaints_tbl.objects.filter(id = cid)
    return render(request, 'user_complaint_details.html', {'complaint' : obj})

def back(request):
    return redirect('complaint-history')