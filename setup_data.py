import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'task_manager.settings')
django.setup()

from core.models import User, Project, Task
from datetime import date, timedelta

# Create Admin User
admin_user, created = User.objects.get_or_create(username='admin', defaults={'email': 'admin@example.com', 'role': 'ADMIN'})
if created:
    admin_user.set_password('adminpassword123')
    admin_user.is_staff = True
    admin_user.is_superuser = True
    admin_user.save()
    print("Admin user created.")

# Create Member User
member_user, created = User.objects.get_or_create(username='member', defaults={'email': 'member@example.com', 'role': 'MEMBER'})
if created:
    member_user.set_password('memberpassword123')
    member_user.save()
    print("Member user created.")

# Create a sample project
project, created = Project.objects.get_or_create(name='Website Redesign', defaults={
    'description': 'Overhaul the company website.',
    'created_by': admin_user
})
if created:
    project.members.add(member_user)
    print("Sample project created.")

# Create sample tasks
task1, created = Task.objects.get_or_create(title='Design Mockups', defaults={
    'description': 'Create Figma mockups for homepage.',
    'deadline': date.today() + timedelta(days=5),
    'status': 'PENDING',
    'project': project,
    'assigned_to': member_user
})

task2, created = Task.objects.get_or_create(title='Database Schema', defaults={
    'description': 'Design the database tables.',
    'deadline': date.today() - timedelta(days=1),
    'status': 'IN_PROGRESS',
    'project': project,
    'assigned_to': admin_user
})

print("Sample data populated successfully!")
