from django.shortcuts import render, redirect
from django.contrib.auth.models import User
from django.contrib.auth import authenticate
from user.models import *
from .models import *

def adminIndex(request):
    return render(request, 'admin/admin_index.html')

def adminLogin(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        admin = authenticate(request, username = username, password = password)
        if admin:
            request.session['adminid'] = admin.id
            return redirect('admin-index')
        else:
            return render(request, 'admin/admin_login.html', {'loginError' : 'Invalid email or password'})
    return render(request, 'admin/admin_login.html')

def adminUser(request):
    users = user_tbl.objects.all()
    return render(request, 'admin/admin_users.html', {'user' : users})

def adminLogout(request):
    if request.session['adminid']:
        request.session.flush()
        return redirect('admin-login')
    else:
        return redirect('admin-dashboard')

def userDelete(request, cid):
    obj = user_tbl.objects.get(id = cid)
    obj.delete()
    return redirect('admin-user')

def userEdit(request, cid):
    obj = user_tbl.objects.get(id = cid)
    return render(request, 'admin/admin_user_edit.html', {'person' : obj})

def userUpdate(request):
    if request.method == 'POST':
        id = request.POST['id']
        nm = request.POST['name']
        em = request.POST['email']
        ph = request.POST['phone']
        ps = request.POST['password']
        obj = user_tbl.objects.get(id = id)
        obj.user_name = nm
        obj.user_email = em
        obj.user_number = ph
        obj.user_password = ps
        obj.save()
        return redirect('admin-user')
    
def viewComplaints(request):
    obj = complaints_tbl.objects.all()
    return render(request, 'admin/admin_view_complaints.html', {'complaint' : obj})

def complaintDetails(request,cid):
    obj = complaints_tbl.objects.filter(id = cid)
    return render(request, 'admin/admin_complaint_details.html', {'complaint' : obj})

def complaintBack(request):
    return redirect('admin-view-complaints')

def viewUser(request, uid):
    obj = user_tbl.objects.get(id = uid)
    return render(request, 'admin/admin_view_user.html', {'person' : obj})

def updateStatus(request, cid):
    if request.method == 'POST':
        status = request.POST['status']
        obj = complaints_tbl.objects.get(id = cid)
        obj.complaint_status = status
        obj.save()
        complaint = complaints_tbl.objects.all()
        return render(request, 'admin/admin_view_complaints.html', {'complaint' : complaint, 'success' : 'Status updated'})
    else:
        return render(request, 'admin/admin_view_complaints.html', {'failed' : 'Failed to update'})
    