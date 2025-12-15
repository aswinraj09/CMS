from django.urls import path, include
from . import views
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    path('admin-index', views.adminIndex, name='admin-index'),
    path('admin-login', views.adminLogin, name='admin-login'),
    path('admin-user', views.adminUser, name='admin-user'),
    path('admin-logout', views.adminLogout, name='admin-logout'),
    path('admin-user-delete/<int:cid>', views.userDelete, name='admin-user-delete'),
    path('admin-user-edit/<int:cid>', views.userEdit, name='admin-user-edit'),
    path('admin-user-update', views.userUpdate, name = 'admin-user-update'),
    path('admin-view-complaints', views.viewComplaints, name = 'admin-view-complaints'),
    path('admin-complaint-details/<int:cid>', views.complaintDetails, name = 'admin-complaint-details'),
    path('admin-complaint-back', views.complaintBack, name = 'admin-complaint-back'),
    path('admin-view-user/<int:uid>', views.viewUser, name = 'admin-view-user'),
    path('admin-update-status/<int:cid>', views.updateStatus, name = 'admin-update-status'),
]+static(settings.MEDIA_URL, document_root = settings.MEDIA_ROOT)