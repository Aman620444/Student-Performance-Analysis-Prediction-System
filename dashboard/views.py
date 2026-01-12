from django.shortcuts import render
from .models import Student,Marks
from .ml_model import predict_result

def admin_dashboard(request):
 total_students=Student.objects.count()
 pass_count=Marks.objects.filter(result='Pass').count()
 fail_count=Marks.objects.filter(result='Fail').count()
 return render(request,'admin_dashboard.html',{'total_students':total_students,'pass':pass_count,'fail':fail_count})

def student_dashboard(request):
 return render(request,'student_dashboard.html',{'students':Student.objects.all()})

def predict_view(request):
 prediction=None
 if request.method=='POST':
  m=int(request.POST['math']);s=int(request.POST['science']);e=int(request.POST['english']);a=float(request.POST['attendance'])
  prediction=predict_result(m,s,e,a)
 return render(request,'predict.html',{'prediction':prediction})
