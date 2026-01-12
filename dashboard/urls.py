from django.urls import path
from . import views
urlpatterns=[path('',views.admin_dashboard),path('students/',views.student_dashboard),path('predict/',views.predict_view)]
