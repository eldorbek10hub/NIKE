from django.shortcuts import render, redirect
from .models import *
from .forms import ChoiceForm
import random

def home(request):
    ctg = Category.objects.all()
    advertising = Advertising.objects.all()
    snaker = Sneakers.objects.all()
    random_sneak = random.choice(advertising)
    ctx = {
        'ctg': ctg,
        'snaker': snaker,
        'random_sneak' : random_sneak,
    }
    return render(request, 'blog/index.html', ctx)


def contact(request):
    ctx = {}
    return render(request, 'blog/contact.html')


def products(request, slug=None):
    ctg = Category.objects.all()
    category = Category.objects.get(slug=slug)
    sneaker = Sneakers.objects.filter(type_id=category.id)
    ctx = {
        'ctg': ctg,
        'category': category,
        'sneaker': sneaker
    }
    return render(request, 'blog/products.html', ctx)


def register(request):
    return render(request, 'blog/register.html')


def single(request, pk=None):
    ctg = Category.objects.all()
    product = Sneakers.objects.get(pk=pk)

    if request.method == 'POST':
        form = ChoiceForm(request.POST, request.FILES)
        if form.is_valid():
            buy_instance = form.save(commit=False)
            buy_instance.product = product
            buy_instance.save()
            return redirect('home')
    else:
        form = ChoiceForm()

    ctx = {
        'ctg': ctg,
        'product': product,
        'form': form,
    }
    return render(request, 'blog/single.html', ctx)
    