from django.shortcuts import render, redirect
from .models import Application, Company, Interview, Job,User

# Create your views here.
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
def view_applications(request):
    applications = Application.objects.all()

    return render(request, 'applications/view_applications.html', {
        'applications': applications
    })
def view_interviews(request):
    interviews = Interview.objects.all()

    return render(request, 'applications/view_interviews.html', {
        'interviews': interviews
    })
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
def view_users(request):
    users = User.objects.all()
    return render(request, 'applications/view_users.html', {'users': users})
def edit_user(request, user_id):
    user = User.objects.get(id=user_id)

    if request.method == 'POST':
        user.full_name = request.POST.get('full_name')
        user.email = request.POST.get('email')
        user.phone = request.POST.get('phone')
        user.save()

        return redirect('view_users')

    return render(request, 'applications/edit_user.html', {'user': user})
def delete_user(request, user_id):
    user = User.objects.get(id=user_id)

    if request.method == 'POST':
        user.delete()
        return redirect('view_users')

    return render(request, 'applications/delete_user.html', {'user': user})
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
def delete_job(request, job_id):
    job = Job.objects.get(id=job_id)

    if request.method == 'POST':
        job.delete()
        return redirect('view_jobs')

    return render(request, 'applications/delete_job.html', {'job': job})