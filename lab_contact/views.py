from django.shortcuts import render

# Create your views here.
def contact_view(request):
    """Homepage view"""
    return render(request, 'contact.html')