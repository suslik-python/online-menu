from django.shortcuts import render
from django.core.paginator import Paginator
from .models import *
import random

def main_page(request):
    menus = Menu.objects.all()
    positions = MenuPosition.objects.all()
    random_positions = random.choice(positions) 
    addresses = RestaurantPoint.objects.all()
    contacts = Contacts.objects.all()
    context = {
        'menus': menus,
        'positions': positions,
        'random_positions': random_positions,
        'addresses': addresses,
        'contacts': contacts
    }
    return render(request, 'index.html', context)
 
def positions_page(request, id):
    menu = Menu.objects.get(id=id)
    positions = menu.positions.all()

    q_search = request.GET.get("search")
    q_sort = request.GET.get("sort")

    if q_search is not None and len(q_search) > 0:\
        positions = positions.filter(name__icontains=q_search)

    if q_sort is not None and len(q_sort):
        if q_sort == "name_asc":
            positions = positions.order_by('name')
        elif q_sort == "name_desc":
            positions = positions.order_by('-name')
        elif q_sort == "name_asc":
            positions = positions.order_by('price')
        elif q_sort == "name_desc":
            positions = positions.order_by('-price')

    positions_count = positions.count()

    per_page = 9
    paginator = Paginator(positions, per_page)
    page_number = request.GET.get("page", 1)

    page_obj = paginator.get_page(page_number)

    context = {
        'menu' : menu,
        'positions' : page_obj.object_list,
        'page_obj' : page_obj,
        'positions_count' : positions_count
    }

    return render(request, 'positions.html', context)

def recommends(request):
    recommends_list = []

    for i in range(5):
        recommends_list.append(random.randint(1, 9))


    return render(request, "index.html", {"recommends": recommends_list})