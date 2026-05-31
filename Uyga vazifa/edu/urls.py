from django.urls import path
from .views import detail, index, course_student

urlpatterns=[


    path('', index, name='index'),
    path('courses/<int:id>/',course_student, name='course_student' ),
    path('student/<int:id>/', detail, name='detail'),
]

