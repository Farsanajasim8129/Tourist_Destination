from django.shortcuts import render,redirect, get_object_or_404
from rest_framework import viewsets
from .models import *
from .serializers import DestinationSerializer
from .forms import DestinationForm

class DestinationViewSet(viewsets.ModelViewSet):
    queryset = Destination.objects.all()
    serializer_class = DestinationSerializer



def home(request):
    return render(request, 'home.html')


def destination_list(request):
    destinations = Destination.objects.all()
    return render(request, 'destination_list.html', {'destinations': destinations})

def destination_search(request):
    query = request.GET.get('q')
    if query:
        destinations = Destination.objects.filter(place_name__icontains=query)
    else:
        destinations = Destination.objects.all()
    return render(request, 'destination_list.html', {'destinations': destinations})

def destination_create(request):
    if request.method == "POST":
        form = DestinationForm(request.POST)
        images = request.FILES.getlist('images')
        if form.is_valid():
            destination = form.save()
            for img in images:
                DestinationImage.objects.create(destination=destination, image=img)
            return redirect('destination_list')
    else:
        form = DestinationForm()
    return render(request, 'destination_form.html', {'form': form})

def destination_update(request, pk):
    destination = get_object_or_404(Destination, pk=pk)
    if request.method == "POST":
        form = DestinationForm(request.POST, request.FILES, instance=destination)
        images = request.FILES.getlist('images')
        if form.is_valid():
            form.save()
            for img in images:
                DestinationImage.objects.create(destination=destination, image=img)
            return redirect('destination_list')
        
    else:  # <-- for GET request (when opening the page)
        form = DestinationForm(instance=destination)
    return render(request, 'destination_form.html', {'form': form,'destination': destination})

def destination_delete(request, pk):
    destination = get_object_or_404(Destination, pk=pk)
    if request.method == "POST":
        destination.delete()
        return redirect('destination_list')
    return render(request, 'destination_confirm_delete.html', {'destination': destination})


# Create your views here.
