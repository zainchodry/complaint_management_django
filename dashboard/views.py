from django.shortcuts import render
from django.contrib.auth.decorators import user_passes_test
from django.db.models import Count
from complaints.models import Complaint


def is_admin(user):
    return user.is_staff


@user_passes_test(is_admin)
def admin_dashboard(request):

    total_complaints = Complaint.objects.count()

    status_counts = Complaint.objects.values(
        'status'
    ).annotate(count=Count('status'))

    recent_complaints = Complaint.objects.select_related(
        'user'
    ).order_by('-created_at')[:5]

    context = {
        'total_complaints': total_complaints,
        'status_counts': status_counts,
        'recent_complaints': recent_complaints,
    }

    return render(request, 'admin_dashboard.html', context)
