

from django.shortcuts import render
from django.contrib.auth.decorators import login_required
from housing.models import HousingListing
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


@login_required
def roommate_matches(request):
    my_profile = RoommateProfile.objects.filter(
        student=request.user
    ).first()

    if my_profile is None:
        return render(request, 'roommates/roommate_matches.html', {
            'matches': [],
            'profile_missing': True,
        })

    other_profiles = RoommateProfile.objects.exclude(
        student=request.user
    )

    matches = []

    for profile in other_profiles:
        score = 0

        if profile.lifestyle == my_profile.lifestyle:
            score += 1

        if profile.study_habits == my_profile.study_habits:
            score += 1

        if profile.cleanliness == my_profile.cleanliness:
            score += 1

        if (
            profile.preferred_living_environment
            == my_profile.preferred_living_environment
        ):
            score += 1

        percentage = (score / 4) * 100

        if percentage >= 50:
          matches.append({
        'profile': profile,
        'percentage': percentage,
        'listings': HousingListing.objects.filter(
            added_by=profile.student
        ),
    })

    matches.sort(
        key=lambda match: match['percentage'],
        reverse=True
    )

    return render(request, 'roommates/roommate_matches.html', {
        'matches': matches,
        'profile_missing': False,
    })
