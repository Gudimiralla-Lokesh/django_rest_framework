from django.urls import path
from . import views


urlpatterns =[
    path('students/', views.studentsView),
    path('students/<int:pk>/',views.studentDetailView),
    
    #class based view

    path('employees/',views.EmployeesView.as_view()),
    path('employees/<int:pk>/',views.EmployeeDetails.as_view()),

]