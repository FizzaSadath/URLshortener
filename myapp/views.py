from django.shortcuts import render, redirect, get_object_or_404
from .models import URL
import string, random

def generate_short_code(length=6):
    chars = string.ascii_letters + string.digits
    return ''.join(random.choice(chars) for _ in range(length))

def index(request):
    short_url = None
    if request.method == "POST":
        original_url = request.POST.get("original_url")
        if original_url:
            # Check if URL already exists
            url_obj, created = URL.objects.get_or_create(original_url=original_url)
            if created:
                # Only generate short code if this is a new URL
                url_obj.short_code = generate_short_code()
                url_obj.save()
            short_url = request.build_absolute_uri(f'/{url_obj.short_code}')
    return render(request, "index.html", {"short_url": short_url})

def redirect_to_original(request, code):
    url_obj = get_object_or_404(URL, short_code=code)
    return redirect(url_obj.original_url)
