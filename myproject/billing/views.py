from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .models import Bill
from .forms import BillForm

@login_required
def bill_list(request):
    bills = Bill.objects.all()
    context = {'bills': bills}
    return render(request, 'billing/list.html', context)

@login_required
def bill_detail(request, pk):
    bill = get_object_or_404(Bill, pk=pk)
    context = {'bill': bill}
    return render(request, 'billing/detail.html', context)

@login_required
def bill_create(request):
    if request.method == 'POST':
        form = BillForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Bill created successfully!')
            return redirect('bill_list')
    else:
        form = BillForm()
    context = {'form': form, 'action': 'Create'}
    return render(request, 'billing/form.html', context)

@login_required
def bill_update(request, pk):
    bill = get_object_or_404(Bill, pk=pk)
    if request.method == 'POST':
        form = BillForm(request.POST, instance=bill)
        if form.is_valid():
            form.save()
            messages.success(request, 'Bill updated successfully!')
            return redirect('bill_detail', pk=bill.pk)
    else:
        form = BillForm(instance=bill)
    context = {'form': form, 'action': 'Edit', 'bill': bill}
    return render(request, 'billing/form.html', context)

@login_required
def bill_delete(request, pk):
    bill = get_object_or_404(Bill, pk=pk)
    if request.method == 'POST':
        bill.delete()
        messages.success(request, 'Bill deleted successfully!')
        return redirect('bill_list')
    context = {'bill': bill}
    return render(request, 'billing/confirm_delete.html', context)
