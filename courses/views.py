
from django.shortcuts import render,redirect,get_object_or_404
from django.contrib.auth import authenticate,login,logout
from django.contrib.auth.decorators import login_required
from django.contrib.auth.models import User
from .models import *

def login_view(request):
 if request.method=='POST':
  u=request.POST['username'];p=request.POST['password']
  user=authenticate(request,username=u,password=p)
  if user: login(request,user); return redirect('/dashboard/')
 return render(request,'login.html')

def logout_view(request): logout(request); return redirect('/')

def register(request):
 if request.method=='POST':
  u=request.POST.get('username','').strip()
  p=request.POST.get('password','').strip()
  if u and p:
   user, created = User.objects.get_or_create(username=u)
   if created:
    user.set_password(p); user.save()
    Profile.objects.get_or_create(user=user, role='student')
   return redirect('/')
 return render(request,'register.html')

@login_required
def dashboard(request):
 profile=Profile.objects.get(user=request.user)
 if profile.role=='student':
  enrollments=Enrollment.objects.filter(student=request.user)
  courses=Course.objects.all()
  avg=sum((e.mid_score+e.final_score)/2 for e in enrollments)/len(enrollments) if enrollments else 0
  enrolled_course_ids=[e.course_id for e in enrollments]
  return render(request,'student_dashboard.html',locals())
 courses=Course.objects.filter(teacher=request.user)
 return render(request,'teacher_dashboard.html',locals())

@login_required
def enroll(request,pk):
 Enrollment.objects.get_or_create(student=request.user,course_id=pk)
 return redirect('/dashboard/')

@login_required
def drop(request,pk):
 Enrollment.objects.filter(student=request.user,course_id=pk).delete()
 return redirect('/dashboard/')

@login_required
def course_detail(request,pk):
 course=get_object_or_404(Course,pk=pk)
 enrollments=Enrollment.objects.filter(course=course)
 comments=Comment.objects.filter(course=course)
 return render(request,'course.html',locals())

@login_required
def create_course(request):
 profile=Profile.objects.get(user=request.user)
 if profile.role!='teacher':
  return redirect('/dashboard/')
 if request.method=='POST':
  name=request.POST.get('name','').strip()
  code=request.POST.get('code','').strip()
  if name and code:
   Course.objects.create(name=name,code=code,teacher=request.user)
  return redirect('/dashboard/')
 return render(request,'create_course.html')

@login_required
def input_score(request,pk):
 e=get_object_or_404(Enrollment,pk=pk)
 # only allow teacher or the student themselves to view; only teacher can POST updates
 if request.user!=e.student and request.user!=e.course.teacher:
  return redirect('/dashboard/')
 if request.method=='POST':
  if e.course.teacher!=request.user:
   return redirect('/dashboard/')
  try:
   e.mid_score=int(request.POST.get('mid',0))
   e.final_score=int(request.POST.get('final',0))
  except ValueError:
   pass
  e.save()
  return redirect('/dashboard/')
 return render(request,'score.html',{'e':e})
