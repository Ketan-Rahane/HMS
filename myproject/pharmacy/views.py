from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .models import Medicine
from .forms import MedicineForm

@login_required
def medicine_list(request):
    medicines = Medicine.objects.all()
    context = {'medicines': medicines}
    return render(request, 'pharmacy/list.html', context)

@login_required
def medicine_detail(request, pk):
    medicine = get_object_or_404(Medicine, pk=pk)
    context = {'medicine': medicine}
    return render(request, 'pharmacy/detail.html', context)

@login_required
def medicine_create(request):
    if request.method == 'POST':
        form = MedicineForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Medicine added successfully!')
            return redirect('medicine_list')
    else:
        form = MedicineForm()
    context = {'form': form, 'action': 'Add'}
    return render(request, 'pharmacy/form.html', context)

@login_required
def medicine_update(request, pk):
    medicine = get_object_or_404(Medicine, pk=pk)
    if request.method == 'POST':
        form = MedicineForm(request.POST, instance=medicine)
        if form.is_valid():
            form.save()
            messages.success(request, 'Medicine updated successfully!')
            return redirect('medicine_detail', pk=medicine.pk)
    else:
        form = MedicineForm(instance=medicine)
    context = {'form': form, 'action': 'Edit', 'medicine': medicine}
    return render(request, 'pharmacy/form.html', context)

@login_required
def medicine_delete(request, pk):
    medicine = get_object_or_404(Medicine, pk=pk)
    if request.method == 'POST':
        medicine.delete()
        messages.success(request, 'Medicine deleted successfully!')
        return redirect('medicine_list')
    context = {'medicine': medicine}
    return render(request, 'pharmacy/confirm_delete.html', context)
