
from django.shortcuts import get_object_or_404, redirect, render
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.contrib.auth.models import User
from django.views.decorators.http import require_POST
from .models import RoommateRequest
from housing.models import HousingListing


@login_required
def send_request(request, user_id, listing_id):

    receiver = get_object_or_404(User, id=user_id)

    listing = get_object_or_404(
        HousingListing,
        id=listing_id,
        added_by=receiver
    )

    if receiver == request.user:
        messages.error(
            request,
            'You cannot send a request to yourself.'
        )
        return redirect('housing_search')

    if RoommateRequest.objects.filter(
        sender=request.user,
        receiver=receiver
    ).exists():
        messages.error(
            request,
            'You have already sent a request to this student.'
        )
        return redirect('housing_search')

    if request.method != 'POST':
        return redirect('housing_search')

    RoommateRequest.objects.create(
        sender=request.user,
        receiver=receiver,
        housing_listing=listing
    )

    messages.success(
        request,
        'Roommate request sent successfully!'
    )

    return redirect('housing_search')


@login_required
def received_requests(request):

    requests = RoommateRequest.objects.filter(
        receiver=request.user
    ).select_related(
        'sender',
        'housing_listing'
    ).order_by('-request_date')

    return render(request, 'roommate_requests/received_requests.html', {
        'requests': requests
    })


@login_required
def sent_requests(request):

    requests = RoommateRequest.objects.filter(
        sender=request.user
    ).select_related(
        'receiver',
        'housing_listing'
    ).order_by('-request_date')

    return render(request, 'roommate_requests/sent_requests.html', {
        'requests': requests
    })
@login_required
@require_POST
def accept_request(request, request_id):
    roommate_request = get_object_or_404(
        RoommateRequest,
        id=request_id,
        receiver=request.user
    )

    updated = RoommateRequest.objects.filter(
        id=roommate_request.id,
        status='pending'
    ).update(status='accepted')

    if updated:
        messages.success(
            request,
            'Roommate request accepted successfully!'
        )
    else:
        messages.error(request, 'Request already answered.')

    return redirect('received_requests')


@login_required
@require_POST
def reject_request(request, request_id):
    roommate_request = get_object_or_404(
        RoommateRequest,
        id=request_id,
        receiver=request.user
    )

    updated = RoommateRequest.objects.filter(
        id=roommate_request.id,
        status='pending'
    ).update(status='rejected')

    if updated:
        messages.success(
            request,
            'Roommate request rejected successfully!'
        )
    else:
        messages.error(request, 'Request already answered.')

    return redirect('received_requests')