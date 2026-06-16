
from django.contrib import admin
from django.urls import path
from stuApp.views import studentdetail, studentlist

urlpatterns = [
    path('admin/', admin.site.urls),
    # path('students/', student_list, name='student-list'),
    # path('students/<int:pk>',student_detail, name='student-detail'),

    path('students/', studentlist.as_view()),
    path('students/<int:pk>', studentdetail.as_view()),

]
