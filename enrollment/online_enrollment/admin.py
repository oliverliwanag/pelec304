from django.contrib import admin
from .models import TestingDatabase, Student, Education, Address, Family, Subject

admin.site.register(TestingDatabase)
admin.site.register(Student)
admin.site.register(Education)
admin.site.register(Address)
admin.site.register(Family)
admin.site.register(Subject)