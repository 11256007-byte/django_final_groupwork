
from django.contrib import admin
from django.urls import path
from django.conf import settings
from django.conf.urls.static import static
from courses import views

urlpatterns = [
 path('admin/', admin.site.urls),
 path('', views.login_view),
 path('register/', views.register),
 path('dashboard/', views.dashboard),
 path('logout/', views.logout_view),
 path('course/create/', views.create_course),
 path('course/<int:pk>/', views.course_detail),
 path('course/add/', views.create_course),
 path('enroll/<int:pk>/', views.enroll),
 path('drop/<int:pk>/', views.drop),
 path('score/<int:pk>/', views.input_score),
] + static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
