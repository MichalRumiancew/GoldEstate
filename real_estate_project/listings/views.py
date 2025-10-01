from django.shortcuts import render, get_object_or_404, redirect
from django.contrib import messages
from .models import Listing, Category
from .forms import ContactForm

def listing_list(request):
    listings = Listing.objects.order_by('-created_at')
    categories = Category.objects.all()

    # Filtering logic
    category_id = request.GET.get('category')
    location = request.GET.get('location')
    min_price = request.GET.get('min_price')
    max_price = request.GET.get('max_price')

    if category_id:
        listings = listings.filter(category_id=category_id)
    if location:
        listings = listings.filter(location__icontains=location)
    if min_price:
        listings = listings.filter(price__gte=min_price)
    if max_price:
        listings = listings.filter(price__lte=max_price)

    context = {
        'listings': listings,
        'categories': categories,
        'values': request.GET
    }
    return render(request, 'listings/listing_list.html', context)

def listing_detail(request, pk):
    listing = get_object_or_404(Listing, pk=pk)

    if request.method == 'POST':
        form = ContactForm(request.POST)
        if form.is_valid():
            # W przyszłości można tu dodać logikę wysyłania e-maila
            # np. send_mail(...)
            messages.success(request, 'Twoja wiadomość została wysłana!')
            return redirect('listings:listing_detail', pk=listing.pk)
    else:
        form = ContactForm()

    context = {
        'listing': listing,
        'form': form
    }
    return render(request, 'listings/listing_detail.html', context)