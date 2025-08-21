from django.shortcuts import render, redirect, get_object_or_404
from .models import Record
from .forms import RecordForm

def record_list(request):
    records = Record.objects.all().order_by('-created_at')  
    form = RecordForm()  

    if request.method == 'POST':  
        form = RecordForm(request.POST)
        if form.is_valid():  
            form.save()  
            return redirect('record_list')  

    return render(request, 'record_list.html', {'form': form, 'records': records})

def delete_record(request, record_id):
    record = get_object_or_404(Record, id=record_id)  
    record.delete()  
    return redirect('record_list')  
def edit_record(request, record_id):
    
    record = get_object_or_404(Record, id=record_id)
    
    if request.method == 'POST':  
        form = RecordForm(request.POST, instance=record)
        if form.is_valid():
            form.save() 
            return redirect('record_list')  
    else:
        form = RecordForm(instance=record)  
    
    return render(request, 'edit_record.html', {'form': form, 'record': record})
    