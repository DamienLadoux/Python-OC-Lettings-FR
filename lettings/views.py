"""Views for listing lettings and displaying their details."""

from django.shortcuts import get_object_or_404, render

from .models import Letting


def index(request):
    """Display all available lettings."""
    lettings_list = Letting.objects.all()
    context = {'lettings_list': lettings_list}
    return render(request, 'lettings/index.html', context)


def letting(request, letting_id):
    """Display one letting and its address."""
    selected_letting = get_object_or_404(Letting, id=letting_id)
    context = {
        'title': selected_letting.title,
        'address': selected_letting.address,
    }
    return render(request, 'lettings/letting.html', context)
