from django.shortcuts import render, redirect
from .models import Application, Company, Interview, Job,User
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.models import User as AuthUser
from django.contrib import messages
from django.contrib.auth.decorators import login_required

# Create your views here.
@login_required
def home(request):
    total_applications = Application.objects.count()
    total_jobs = Job.objects.count()
    total_companies = Company.objects.count()
    total_interviews = Interview.objects.count()

    context = {
        'total_applications': total_applications,
        'total_jobs': total_jobs,
        'total_companies': total_companies,
        'total_interviews': total_interviews,
    }

    return render(request, 'applications/home.html', context)
@login_required
def add_company(request):
    if request.method == 'POST':
        company_name = request.POST.get('company_name')
        location = request.POST.get('location')
        email = request.POST.get('email')
        phone = request.POST.get('phone')

        Company.objects.create(
            company_name=company_name,
            location=location,
            email=email,
            phone=phone
        )

        return redirect('home')

    return render(request, 'applications/add_company.html')
@login_required
def add_job(request):
    if request.method == 'POST':
        job_title = request.POST.get('job_title')
        job_description = request.POST.get('job_description')
        location = request.POST.get('location')
        company_id = request.POST.get('company')
        salary = request.POST.get('salary')
        status = request.POST.get('status', 'Active')

        company = Company.objects.get(id=company_id)

        Job.objects.create(
            job_title=job_title,
            job_description=job_description,
            location=location,
            company=company,
            salary=salary,
            status=status
        )

        return redirect('home')

    companies = Company.objects.all()
    return render(request, 'applications/add_job.html', {'companies': companies})
@login_required
def add_application(request):
    if request.method == 'POST':
        user_id = request.POST.get('user')
        job_id = request.POST.get('job')
        status = request.POST.get('status')

        user = User.objects.get(id=user_id)
        job = Job.objects.get(id=job_id)

        Application.objects.create(
            user=user,
            job=job,
            status=status
        )

        return redirect('home')

    users = User.objects.all()
    jobs = Job.objects.all()

    return render(request, 'applications/add_application.html', {
        'users': users,
        'jobs': jobs
    })
@login_required
def add_interview(request):
    if request.method == 'POST':
        application_id = request.POST.get('application')
        interview_date = request.POST.get('interview_date')
        interview_type = request.POST.get('interview_type')
        outcome = request.POST.get('outcome')

        application = Application.objects.get(id=application_id)

        Interview.objects.create(
            application=application,
            interview_date=interview_date,
            interview_type=interview_type,
            outcome=outcome
        )

        return redirect('home')

    applications = Application.objects.all()

    return render(request, 'applications/add_interview.html', {
        'applications': applications
    })
@login_required
def view_applications(request):
    applications = Application.objects.all()

    return render(request, 'applications/view_applications.html', {
        'applications': applications
    })
@login_required
def view_interviews(request):
    interviews = Interview.objects.all()

    return render(request, 'applications/view_interviews.html', {
        'interviews': interviews
    })
@login_required
def register_user(request):
    if request.method == 'POST':
        full_name = request.POST.get('full_name')
        email = request.POST.get('email')
        phone = request.POST.get('phone')

        User.objects.create(
            full_name=full_name,
            email=email,
            phone=phone
        )

        return redirect('home')

    return render(request, 'applications/register_user.html')
@login_required
def view_users(request):
    users = User.objects.all()
    return render(request, 'applications/view_users.html', {'users': users})
@login_required
def edit_user(request, user_id):
    user = User.objects.get(id=user_id)

    if request.method == 'POST':
        user.full_name = request.POST.get('full_name')
        user.email = request.POST.get('email')
        user.phone = request.POST.get('phone')
        user.save()

        return redirect('view_users')

    return render(request, 'applications/edit_user.html', {'user': user})
@login_required
def delete_user(request, user_id):
    user = User.objects.get(id=user_id)

    if request.method == 'POST':
        user.delete()
        return redirect('view_users')

    return render(request, 'applications/delete_user.html', {'user': user})
@login_required
def edit_job(request, job_id):
    job = Job.objects.get(id=job_id)
    companies = Company.objects.all()

    if request.method == 'POST':
        job.job_title = request.POST.get('job_title')
        job.job_description = request.POST.get('job_description')
        job.location = request.POST.get('location')
        job.company = Company.objects.get(id=request.POST.get('company'))
        job.salary = request.POST.get('salary')
        job.status = request.POST.get('status','Active')
        job.save()

        return redirect('home')

    return render(request, 'applications/edit_job.html', {
        'job': job,
        'companies': companies
    })
@login_required
def view_jobs(request):
    query = request.GET.get('search', '')
    location = request.GET.get('location', '')
    status = request.GET.get('status')

    jobs = Job.objects.select_related('company').all()

    if query:
        jobs = jobs.filter(
            job_title__icontains=query
        ) | jobs.filter(
            company__company_name__icontains=query
        )

    if location:
        jobs = jobs.filter(location__icontains=location)
    if status:
        jobs = jobs.filter(status=status)

    return render(request, 'applications/view_jobs.html', {
        'jobs': jobs,
        'query': query,
        'location': location,
        'status': status
    })
@login_required
def delete_job(request, job_id):
    job = Job.objects.get(id=job_id)

    if request.method == 'POST':
        job.delete()
        return redirect('view_jobs')

    return render(request, 'applications/delete_job.html', {'job': job})
def register_account(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        email = request.POST.get('email')
        password = request.POST.get('password')
        confirm_password = request.POST.get('confirm_password')

        if password != confirm_password:
            messages.error(request, 'Passwords do not match.')
            return redirect('register_account')

        if AuthUser.objects.filter(username=username).exists():
            messages.error(request, 'Username already exists.')
            return redirect('register_account')

        if AuthUser.objects.filter(email=email).exists():
            messages.error(request, 'Email already exists.')
            return redirect('register_account')

        AuthUser.objects.create_user(
            username=username,
            email=email,
            password=password
        )

        messages.success(request, 'Account created. You can now log in.')
        return redirect('login')

    return render(request, 'applications/register.html')


def user_login(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')

        user = authenticate(
            request,
            username=username,
            password=password
        )

        if user is not None:
            login(request, user)
            return redirect('home')

        messages.error(request, 'Invalid username or password.')

    return render(request, 'applications/login.html')


def user_logout(request):
    if request.method == 'POST':
        logout(request)
        return redirect('login')

    return redirect('home')