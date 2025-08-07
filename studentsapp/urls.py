
from django.urls import path
from .views import *
urlpatterns = [
    path('insert-student/', studentInfoview.as_view(), name='insert_student_alt'),
    path('insert-student1/', studentInfoview.as_view(), name='insert_student_alt'),
    path('insert-student2/', studentInfoview.as_view(), name='insert_student_alt'),

    ]
