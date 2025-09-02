from django.http import HttpResponse
from django.shortcuts import render
from django.views import View

from Womencare.models import LoginTable

# Create your views here.
class Admin_home(View):
    def get(self,request):
        return render(request, 'administration/home.html')
    

class LoginPage(View):
    def get(self, request):
        return render(request, 'administration/login.html')
    def post(self,request):
        username = request.POST['username']
        password = request.POST['password']

        try:
            obj = LoginTable.objects.get(Username=username,Password=password)
            request.session['user_id'] = obj.id

            # Handle based on user type
            if obj.Status=='admin':
                return HttpResponse('''<script>alert("Wlcome back");window.location='/Admin_home'</script>''')
            else:
                return HttpResponse('''<script>alert("User not found");window.location='/'</script>''')
        except LoginTable.DoesNotExist:
            # Handle case where login details do not exist   
            return HttpResponse('''<script>alert("Invalid username or password");window.location='/'</script>''')
        class Classroom(View):
            def get(self,request):
                return render(request,"administration/classroom.html")
       
    
 # /////////////////////////// ADMIN ////////////////////////////////////

class PoliceaddPage(View):
    def get(self, request):
        return render(request, 'administration/policeadd.html')
class CollegePage(View):
    def get(self, request):
        return render(request, 'administration/viewcollege.html')

class CounsellorPage(View):
    def get(self, request):
        return render(request, 'administration/viewcounsellor.html')
class EmergencyPage(View):
    def get(self, request):
        return render(request, 'administration/viewemergency.html')
class lawyerPage(View):
    def get(self, request):
        return render(request, 'administration/viewlawyer.html')
class PolicePage(View):
    def get(self, request):
        return render(request, 'administration/viewpolice.html')
class TeacherPage(View):
    def get(self, request):
        return render(request, 'administration/viewteacher.html')
class userPage(View):
    def get(self, request):
        return render(request, 'administration/viewuser.html')
    
# /////////////////////////////////   ///////////////////////////////////////
    
class CounsellorRegisterPage(View):
    def get(self, request):
        return render(request, 'administration/councereg.html')
class MentalHealthSupportPage(View):
    def get(self, request):
        return render(request, 'administration/mentalhealthsupport.html')   

