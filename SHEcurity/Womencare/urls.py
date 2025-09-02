
from django.contrib import admin
from django.urls import path

from Womencare.views import *

urlpatterns = [
#/////////////////////////////// ADMIN //////////////////////////////////

    path('', LoginPage.as_view(), name='LoginPage'),
    path('Admin_home',Admin_home.as_view(), name='Admin_home'),
    path('PoliceaddPage',PoliceaddPage.as_view(), name='PoliceaddPage'),
    path('CollegePage', CollegePage.as_view(), name='CollegePage'),
    path('CounsellorPage', CounsellorPage.as_view(), name='CounsellorPage'),
    path('EmergencyPage', EmergencyPage.as_view(), name='EmergencyPage'),
    path('lawyerPage', lawyerPage.as_view(), name='lawyerPage'),
    path('PolicePage', PolicePage.as_view(), name='PolicePage'),
    path('TeacherPage', TeacherPage.as_view(), name='TeacherPage'),
    path('userPage', userPage.as_view(), name='userPage'),

# //////////////////////////////// cousellor///////////////////////////////

   path('CounsellorRegisterPage', CounsellorRegisterPage.as_view(), name='CounsellorRegisterPage'),
   path('MentalHealthSupportPage', MentalHealthSupportPage.as_view(), name='MentalHealthSupportPage'),

   
]
