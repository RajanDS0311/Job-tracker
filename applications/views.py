from django.contrib.auth.decorators import login_required
from django.shortcuts import render, redirect, get_object_or_404
from .models import Application
from .forms import ApplicationForm
from django.db.models import Count
from django.contrib import messages 

@login_required
def application_list(request):
    status_filter = request.GET.get('status')
    applications = Application.objects.filter(user=request.user)
    if status_filter:
        applications = applications.filter(status=status_filter)
    return render(request, 'applications/application_list.html', {
        'applications': applications,
        'status_choices': Application.STATUS_CHOICES,
        'selected_status': status_filter,
    })

@login_required
def application_create(request):
    if request.method == 'POST':
        form = ApplicationForm(request.POST)
        if form.is_valid():
            application = form.save(commit=False)
            application.user = request.user
            application.save()
            messages.success(request, 'Application added successfully!')
            return redirect('application_list')
    else:
        form = ApplicationForm()
    return render(request, 'applications/application_form.html', {'form': form})

@login_required
def application_update(request, pk):
    application = get_object_or_404(Application, pk=pk, user=request.user)
    if request.method == 'POST':
        form = ApplicationForm(request.POST, instance=application)
        if form.is_valid():
            form.save()
            messages.success(request, 'Application updated successfully!')
            return redirect('application_list')
    else:
        form = ApplicationForm(instance=application)
    return render(request, 'applications/application_form.html', {'form': form})

@login_required
def application_delete(request, pk):
    application = get_object_or_404(Application, pk=pk, user=request.user)
    if request.method == 'POST':
        application.delete()
        messages.success(request, 'Application deleted.')
        return redirect('application_list')
    return render(request, 'applications/application_confirm_delete.html', {'application': application})

@login_required
def dashboard(request):
    user_apps = Application.objects.filter(user=request.user)
    total = user_apps.count()

    counts = {
        item['status']: item['total']
        for item in user_apps.values('status').annotate(total=Count('id'))
    }

    stats = [
        {'label': label, 'count': counts.get(value, 0)}
        for value, label in Application.STATUS_CHOICES
    ]

    chart_labels = [label for value, label in Application.STATUS_CHOICES]
    chart_data = [counts.get(value, 0) for value, label in Application.STATUS_CHOICES]

    return render(request, 'applications/dashboard.html', {
        'total': total,
        'stats': stats,
        'chart_labels': chart_labels,
        'chart_data': chart_data,
    })