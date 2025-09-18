from django.shortcuts import render
from django.contrib.auth.decorators import login_required

@login_required
def client_dashboard(request):
    # In a real app, we'd fetch data from models
    context = {
        'upcoming_sessions': [],
        'available_counselors': [],
        'community_groups': [],
        'resources': [],
        'subscription_status': 'Active'
    }
    return render(request, 'client_dashboard.html', context)
