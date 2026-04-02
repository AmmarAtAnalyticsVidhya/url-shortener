import random
import string
from django.shortcuts import render, redirect
from .models import UrlData
from .forms import Url

def urlShort(request):
    if request.method == 'POST':
        form = Url(request.POST)
        if form.is_valid():
            slug = ''.join(random.choice(string.ascii_letters) for _ in range(10))  # Generate slug
            url = form.cleaned_data["url"]  # Get original URL
            new_url = UrlData(url=url, slug=slug)  # Save to database
            new_url.save()
            return redirect('/')  # Redirect after saving
    else:
        form = Url()  # Empty form for GET request

    data = UrlData.objects.all()  # Fetch all shortened URLs
    context = {'form': form, 'data': data}
    return render(request, 'index.html', context)

def urlRedirect(request, slugs):
    # Find the original URL by the slug
    data = UrlData.objects.get(slug=slugs)
    return redirect(data.url)  # Redirect to the original URL