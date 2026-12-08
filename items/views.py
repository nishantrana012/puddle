from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from .forms import NewItemForm, EditItemForm
from django.db.models import Q

from .models import Item, Category

def items(request):
    categories = Category.objects.all()
    category_id = request.GET.get('category', 0)
    search_query = request.GET.get('search', '')
    items = Item.objects.filter(is_sold=False)

    if search_query:
        items = items.filter(Q(name__icontains=search_query) | Q(description__icontains=search_query))
    if category_id:
        items = items.filter(category_id=category_id)
    return render(request, 'items/items.html', {'items': items, 'search_query': search_query, 'categories': categories, 'selected_category': int(category_id)})


def detail(request, pk):
    item = get_object_or_404(Item, pk=pk)
    related_items = Item.objects.filter(category=item.category, is_sold=False).exclude(pk=item.pk)[:4]
    return render(request, 'items/detail.html', {'item': item, 'related_items': related_items})

@login_required
def new_item(request):

    if request.method == 'POST':
        form = NewItemForm(request.POST, request.FILES)
        if form.is_valid():
            new_item = form.save(commit=False)
            new_item.created_by = request.user
            new_item.save()
            return redirect('items:detail', pk=new_item.pk)
    else:
        form = NewItemForm()

    return render(request, 'items/new_item.html', {
        'form': form,
        'title': 'New Item'
    })  

@login_required
def delete_item(request, pk):
    item = get_object_or_404(Item, pk=pk, created_by=request.user)
    item.delete()
    return redirect('dashboard:index')


@login_required
def edit_item(request, pk):
    item = get_object_or_404(Item, pk=pk, created_by=request.user)

    if request.method == 'POST':
        form = EditItemForm(request.POST, request.FILES, instance=item)
        if form.is_valid():
            form.save()
            return redirect('items:detail', pk=item.pk)
    else:
        form = EditItemForm(instance=item)

    return render(request, 'items/new_item.html', {
        'form': form,
        'title': 'Edit Item'
    })
