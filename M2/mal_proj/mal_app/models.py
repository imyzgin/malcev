from django.db import models
from django.conf import settings

User = settings.AUTH_USER_MODEL

class UserProfile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    fullname = models.CharField(max_length=200)
    birthdate = models.DateField()
    phone_number = models.CharField(max_length=20)
    
    def __str__(self):
        return self.fullname

class TrainingRequest(models.Model):
    STATUS_OPTIONS = [
        ('new', 'Новая'),
        ('studying', 'Идёт обучение'),
        ('completed', 'Обучение завершено'),
    ]
    
    PAYMENT_OPTIONS = [
        ('cash', 'Наличные'),
        ('card', 'Безналичный'),
    ]
    
    VEHICLE_OPTIONS = [
        ('bus', 'Автобус'),
        ('ebus', 'Электробус'),
        ('tram', 'Трамвай'),
    ]
    
    applicant = models.ForeignKey(User, on_delete=models.CASCADE)
    vehicle = models.CharField(max_length=10, choices=VEHICLE_OPTIONS)
    start_date = models.DateField()
    payment = models.CharField(max_length=10, choices=PAYMENT_OPTIONS)
    status = models.CharField(max_length=10, choices=STATUS_OPTIONS, default='new')
    created = models.DateTimeField(auto_now_add=True)
    
    def __str__(self):
        return f"{self.applicant.username} - {self.get_vehicle_display()}"

class Feedback(models.Model):
    author = models.ForeignKey(User, on_delete=models.CASCADE)
    training = models.OneToOneField(TrainingRequest, on_delete=models.CASCADE)
    content = models.TextField(max_length=500)
    score = models.IntegerField()
    created = models.DateTimeField(auto_now_add=True)
    
    def __str__(self):
        return f"Отзыв от {self.author.username}"