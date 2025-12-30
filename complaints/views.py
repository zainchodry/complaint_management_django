from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required, user_passes_test
from .models import Complaint
from .forms import ComplaintCreateForm, ComplaintAdminUpdateForm


@login_required
def create_complaint(request):
    if request.method == 'POST':
        form = ComplaintCreateForm(request.POST)
        if form.is_valid():
            complaint = form.save(commit=False)
            complaint.user = request.user
            complaint.save()
            return redirect('complaints:user_complaints')
    else:
        form = ComplaintCreateForm()

    return render(request, 'create_complaint.html', {'form': form})


@login_required
def user_complaints(request):
    complaints = Complaint.objects.filter(user=request.user)
    return render(request, 'user_complaints.html', {'complaints': complaints})


def is_admin(user):
    return user.is_staff


@user_passes_test(is_admin)
def admin_complaint_list(request):
    complaints = Complaint.objects.all().order_by('-created_at')
    return render(request, 'admin_complaint_list.html', {'complaints': complaints})


@user_passes_test(is_admin)
def admin_complaint_detail(request, pk):
    complaint = get_object_or_404(Complaint, pk=pk)

    if request.method == 'POST':
        form = ComplaintAdminUpdateForm(request.POST, instance=complaint)
        if form.is_valid():
            form.save()
            return redirect('complaints:admin_complaint_list')
    else:
        form = ComplaintAdminUpdateForm(instance=complaint)

    return render(
        request,
        'admin_complaint_detail.html',
        {'complaint': complaint, 'form': form}
    )
