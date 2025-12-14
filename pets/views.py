from django.shortcuts import render, redirect
from .models import Pet

def pet_list(request):
    pets = Pet.objects.all()
    return render(request, 'pets/lists.html', {'pets': pets})

def add_pet(request):
    if request.method == 'POST':
        name = request.POST.get('name')
        age = request.POST.get('age')
        pet_type = request.POST.get('pet_type')
        description = request.POST.get('description')
        image = request.FILES.get('image')

        Pet.objects.create(
            name=name,
            age=age,
            pet_type=pet_type,
            description=description,
            image=image
        )
        return redirect('pet_list')
    return render(request, 'pets/adds.html')
