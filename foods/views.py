
from django.shortcuts import render, redirect
from .models import Food


def food_list(request):
    foods = Food.objects.all()
    return render(request, 'foods/food_list.html', {'foods': foods})


def food_create(request):
    if request.method == 'POST':

        name = request.POST.get('name')
        category = request.POST.get('category')
        description = request.POST.get('description')
        price = request.POST.get('price')
        food_type = request.POST.get('food_type')
        availability = request.POST.get('availability') == 'on'

        Food.objects.create(
            name=name,  
            category=category,
            description=description,
            price=price,
            food_type=food_type,
            availability=availability,
        )

        return redirect('food_list')

    return render(request, 'foods/food_form.html')


def food_detail(request, id):
    food = Food.objects.get(id=id)
    return render(request, 'foods/food_detail.html', {'food': food})


def food_update(request, id):
    food = Food.objects.get(id=id)

    if request.method == 'POST':

        food.name = request.POST.get('name')
        food.category = request.POST.get('category')
        food.description = request.POST.get('description')
        food.price = request.POST.get('price')
        food.food_type = request.POST.get('food_type')
        food.availability = request.POST.get('availability') == 'on'

        food.save()

        return redirect('food_list')

    return render(request, 'foods/food_update.html', {'food': food})


def food_delete(request, id):
    food = Food.objects.get(id=id)
    food.delete()
    return redirect('food_list')
