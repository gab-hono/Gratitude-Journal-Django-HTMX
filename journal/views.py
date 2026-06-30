from django.shortcuts import render, get_object_or_404, redirect
from django.http import HttpResponse
from .models import GratitudeEntry
from .forms import GratitudeEntryForm

def entry_list(request):
    entries = GratitudeEntry.objects.all()
    form = GratitudeEntryForm()
    return render(request, 'journal/entry_list.html', { 
        'entries': entries,
        'form': form,
    })

def create_entry(request):
    if request.method == 'POST':
        form = GratitudeEntryForm(request.POST)
        if form.is_valid():
            form.save()
            entries = GratitudeEntry.objects.all()
            return render(request, 'journal/partials/entry_list_items.html', {
                'entries': entries,
            })
        return HttpResponse(status=400)

def delete_entry(request, pk):
    if request.method == 'DELETE':
        entry = get_object_or_404(GratitudeEntry, pk=pk)
        entry.delete()
        entries = GratitudeEntry.objects.all()
        return render(request, 'journal/partials/entry_list_items.html', {
            'entries': entries,
        })
    return HttpResponse(status=405)

def filter_entries(request):
    mood = request.GET.get('mood', '')
    if mood:
        entries = GratitudeEntry.objects.filter(mood=mood)
    else:
        entries = GratitudeEntry.objects.all()
    return render(request, 'journal/partials/entry_list_items.html', {
        'entries': entries,
    })