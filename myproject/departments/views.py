from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .models import Department
from .forms import DepartmentForm

@login_required
def department_list(request):
    departments = Department.objects.all()
    context = {'departments': departments}
    return render(request, 'departments/list.html', context)

@login_required
def department_detail(request, pk):
    department = get_object_or_404(Department, pk=pk)
    context = {'department': department}
    return render(request, 'departments/detail.html', context)

@login_required
def department_create(request):
    if request.method == 'POST':
        form = DepartmentForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Department added successfully!')
            return redirect('department_list')
    else:
        form = DepartmentForm()
    context = {'form': form, 'action': 'Add'}
    return render(request, 'departments/form.html', context)

@login_required
def department_update(request, pk):
    department = get_object_or_404(Department, pk=pk)
    if request.method == 'POST':
        form = DepartmentForm(request.POST, instance=department)
        if form.is_valid():
            form.save()
            messages.success(request, 'Department updated successfully!')
            return redirect('department_detail', pk=department.pk)
    else:
        form = DepartmentForm(instance=department)
    context = {'form': form, 'action': 'Edit', 'department': department}
    return render(request, 'departments/form.html', context)

@login_required
def department_delete(request, pk):
    department = get_object_or_404(Department, pk=pk)
    if request.method == 'POST':
        department.delete()
        messages.success(request, 'Department deleted successfully!')
        return redirect('department_list')
    context = {'department': department}
    return render(request, 'departments/confirm_delete.html', context)
