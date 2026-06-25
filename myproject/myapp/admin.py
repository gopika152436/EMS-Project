from django.contrib import admin
from .models import Admin, Department, Employee, Project, EmployeeProject, Attendance, LeaveRequest

admin.site.register(Admin)
admin.site.register(Department)
admin.site.register(Employee)
admin.site.register(Project)
admin.site.register(EmployeeProject)
admin.site.register(Attendance)
admin.site.register(LeaveRequest)