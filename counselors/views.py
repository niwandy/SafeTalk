from django.shortcuts import render
from django.contrib.auth.decorators import login_required

@login_required
def counselor_dashboard(request):
    # In a real app, we'd fetch data from models
    context = {
        'appointments': [],
        'clients': [],
        'messages': [],
        'reports': [],
        'earnings': 0
    }
    return render(request, 'counselor_dashboard.html', context)
