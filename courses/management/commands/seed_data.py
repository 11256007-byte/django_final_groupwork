
from django.core.management.base import BaseCommand
from django.contrib.auth.models import User
from courses.models import Course, Enrollment, Profile

class Command(BaseCommand):
    help = 'Create demo users and courses'

    def handle(self, *args, **kwargs):
        teacher, _ = User.objects.get_or_create(username='teacher')
        teacher.set_password('1234'); teacher.save()
        Profile.objects.get_or_create(user=teacher, role='teacher')

        student, _ = User.objects.get_or_create(username='student')
        student.set_password('1234'); student.save()
        Profile.objects.get_or_create(user=student, role='student')

        for i in range(1,4):
            c, _ = Course.objects.get_or_create(
                name=f'課程{i}', code=f'C00{i}', teacher=teacher
            )
            Enrollment.objects.get_or_create(student=student, course=c)

        self.stdout.write(self.style.SUCCESS('測試資料建立完成'))
