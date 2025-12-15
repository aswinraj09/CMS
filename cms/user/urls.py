from django.urls import path, include
from . import views
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    path('', views.userHome, name = 'home'),
    path('user-login', views.userLogin, name = 'user-login'),
    path('user-register', views.userRegister, name = 'user-register'),
    path('about', views.userAbout, name='about'),
    path('features', views.userFeatures, name='features'),
    path('terms-and-conditions', views.userTerms_and_conditions, name='terms-and-conditions'),
    path('privacy-policy', views.userPrivacy_policy, name='privacy-policy'),
    path('logout', views.userLogout, name= 'user-logout'),
    path('profile', views.userProfile, name= 'profile'),
    path('profile-edit', views.user_editProfile, name = 'profile-edit'),
    path('profile-update', views.user_updateProfile, name = 'profile-update'),
    path('complaint', views.userComplaint, name = 'complaint'),
    path('register-complaint', views.registerComplaint, name = 'register-complaint'),
    path('complaint-history', views.userHistory, name = 'complaint-history'),
    path('complaint-details<int:cid>', views.user_complaint_detail, name = 'complaint-details'),
]+static(settings.MEDIA_URL, document_root = settings.MEDIA_ROOT)