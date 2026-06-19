from django.contrib import admin
from .models import UserProfile, TrainingRequest, Feedback

admin.site.register(UserProfile)
admin.site.register(TrainingRequest)
admin.site.register(Feedback)