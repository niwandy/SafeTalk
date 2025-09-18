from django.shortcuts import render
from django.contrib.auth.decorators import login_required

@login_required
def admin_dashboard(request):
    # In a real app, we'd fetch data from models
    context = {
        'pending_approvals': [],
        'active_sessions': [],
        'flagged_content': [],
        'platform_metrics': {},
        'financials': {},
        'content_resources': []
    }
    return render(request, 'admin_dashboard.html', context)
