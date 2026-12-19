from django.contrib import admin

from .models import Application, Job, UserProfile

admin.site.register(UserProfile)
admin.site.register(Job)
admin.site.register(Application)
