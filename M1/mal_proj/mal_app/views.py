from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib.auth import login, logout
from django.contrib.auth.forms import AuthenticationForm
from django.contrib.auth.models import User
from django.contrib import messages
from django.core.paginator import Paginator
from .models import UserProfile, TrainingRequest, Feedback
from .forms import SignUpForm, ApplicationForm, ReviewForm

def signup(request):
    if request.method == 'POST':
        form = SignUpForm(request.POST)
        if form.is_valid():
            user = User.objects.create_user(
                username=form.cleaned_data['username'],
                email=form.cleaned_data['email'],
                password=form.cleaned_data['pass1']
            )
            UserProfile.objects.create(
                user=user,
                fullname=form.cleaned_data['fullname'],
                birthdate=form.cleaned_data['birthdate'],
                phone_number=form.cleaned_data['phone']
            )
            login(request, user)
            return redirect('home')
    else:
        form = SignUpForm()
    return render(request, 'registration/register.html', {'form': form})

def signin(request):
    if request.method == 'POST':
        form = AuthenticationForm(request, data=request.POST)
        if form.is_valid():
            user = form.get_user()
            login(request, user)
            return redirect('home')
    else:
        form = AuthenticationForm()
    return render(request, 'registration/login.html', {'form': form})

def signout(request):
    logout(request)
    return redirect('login')

def home(request):
    return render(request, 'index.html')

@login_required
def create_application(request):
    if request.method == 'POST':
        form = ApplicationForm(request.POST)
        if form.is_valid():
            TrainingRequest.objects.create(
                applicant=request.user,
                vehicle=form.cleaned_data['vehicle_type'],
                start_date=form.cleaned_data['start_date'],
                payment=form.cleaned_data['payment_type']
            )
            return redirect('my_requests')
    else:
        form = ApplicationForm()
    return render(request, 'create_request.html', {'form': form})

@login_required
def my_applications(request):
    applications = TrainingRequest.objects.filter(applicant=request.user).order_by('-created')
    return render(request, 'my_requests.html', {'applications': applications})

@login_required
def give_feedback(request, application_id):
    app = get_object_or_404(TrainingRequest, id=application_id, applicant=request.user)
    
    # Отзыв можно оставить только если статус "Обучение завершено"
    if app.status != 'completed':
        messages.error(request, 'Отзыв можно оставить только после завершения обучения')
        return redirect('my_requests')
    
    if hasattr(app, 'feedback'):
        messages.error(request, 'Вы уже оставили отзыв')
        return redirect('my_requests')
    
    if request.method == 'POST':
        form = ReviewForm(request.POST)
        if form.is_valid():
            Feedback.objects.create(
                author=request.user,
                training=app,
                content=form.cleaned_data['text'],
                score=int(form.cleaned_data['rating'])
            )
            messages.success(request, 'Спасибо за отзыв!')
            return redirect('my_requests')
    else:
        form = ReviewForm()
    
    return render(request, 'leave_review.html', {'form': form, 'application': app})

@login_required
def admin_dashboard(request):
    if not request.user.is_staff:
        return redirect('home')
    
    applications = TrainingRequest.objects.all().order_by('-created')
    paginator = Paginator(applications, 5)
    page = request.GET.get('page')
    applications = paginator.get_page(page)
    
    if request.method == 'POST':
        app_id = request.POST.get('application_id')
        new_status = request.POST.get('status')
        app = get_object_or_404(TrainingRequest, id=app_id)
        app.status = new_status
        app.save()
        return redirect('admin_panel')
    
    return render(request, 'admin_panel.html', {'applications': applications})