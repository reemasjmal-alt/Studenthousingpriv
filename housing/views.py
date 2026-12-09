
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .models import HousingListing
from .forms import HousingListingForm


@login_required
def add_housing(request):
    if request.method == 'POST':
        form = HousingListingForm(request.POST)
        if form.is_valid():
            housing = form.save(commit=False)
            housing.added_by = request.user
            housing.save()
            return redirect('housing_list')
    else:
        form = HousingListingForm()

    return render(request, 'housing/add_housing.html', {
        'form': form
    })


@login_required
def housing_list(request):
    listings = HousingListing.objects.all().order_by('-id')

    location = request.GET.get('location', '').strip()
    max_price = request.GET.get('max_price', '').strip()

    if location:
        listings = listings.filter(location__icontains=location)

    if max_price:
        try:
            listings = listings.filter(price__lte=float(max_price))
        except ValueError:
            pass

    return render(request, 'housing/housing_list.html', {
        'listings': listings,
        'location': location,
        'max_price': max_price,
    })


@login_required
def housing_detail(request, pk):
    listing = get_object_or_404(HousingListing, pk=pk)

    return render(request, 'housing/housing_detail.html', {
        'listing': listing
    })


@login_required
def housing_search(request):

    listings = HousingListing.objects.exclude(
        added_by=request.user
    )

    location = request.GET.get('location', '').strip()
    max_price = request.GET.get('max_price', '').strip()

    preferences = {
        'lifestyle': request.GET.get('lifestyle', ''),
        'study_habits': request.GET.get('study_habits', ''),
        'cleanliness': request.GET.get('cleanliness', ''),
        'preferred_living_environment': request.GET.get(
            'preferred_living_environment', ''
        ),
    }

    if location:
        listings = listings.filter(location__icontains=location)

    if max_price:
        try:
            listings = listings.filter(price__lte=float(max_price))
        except ValueError:
            max_price = ''

    selected_preferences = {
        key: value
        for key, value in preferences.items()
        if value
    }

    matches = []

    for listing in listings:

        listing_preferences = {
            key: getattr(listing, key)
            for key in preferences
            if getattr(listing, key)
        }

        # Show old listings even if they have no roommate preferences
        if not listing_preferences or not selected_preferences:
            percentage = None

        else:
            comparable_preferences = {
                key: value
                for key, value in selected_preferences.items()
                if key in listing_preferences
            }

            if not comparable_preferences:
                percentage = None
            else:
                score = sum(
                    listing_preferences[key] == value
                    for key, value in comparable_preferences.items()
                )

                percentage = (
                    score / len(comparable_preferences)
                ) * 100

                if percentage < 50:
                    continue

        matches.append({
            'listing': listing,
            'percentage': percentage,
        })

    matches.sort(
        key=lambda item: (
            item['percentage'] if item['percentage'] is not None else -1
        ),
        reverse=True
    )

    return render(request, 'housing/housing_search.html', {
        'matches': matches,
        'location': location,
        'max_price': max_price,
        'preferences': preferences,
    })
