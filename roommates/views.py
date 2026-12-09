

from django.shortcuts import render
from django.contrib.auth.decorators import login_required
from .models import RoommateProfile
from .forms import RoommateProfileForm


@login_required
def roommate_profile(request):
    profile = RoommateProfile.objects.filter(
        student=request.user
    ).first()

    if request.method == 'POST':
        form = RoommateProfileForm(request.POST, instance=profile)

        if form.is_valid():
            roommate = form.save(commit=False)
            roommate.student = request.user
            roommate.save()

            return render(request, 'roommates/roommate_profile.html', {
                'form': RoommateProfileForm(instance=roommate),
                'success': True,
            })

    else:
        form = RoommateProfileForm(instance=profile)

    return render(request, 'roommates/roommate_profile.html', {
        'form': form,
    })


