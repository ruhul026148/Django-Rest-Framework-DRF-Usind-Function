from django.urls import path
from Api_App.views import *

urlpatterns = [
    path('student-list/',student_list,name='student_list'),
    path('student-details/<int:pk>/',student_details,name='student_details'),
    # path('add-student/',add_student,name='add_student'),
]