from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib.auth import login, get_user_model
from django.contrib import messages
from .models import Pet, AdoptionRequest, Notification
from .forms import PetForm, SignUpForm

User = get_user_model()


# -------------------------
# Home Page
# -------------------------
def home(request):
    unread_count = 0
    notifications = []
    if request.user.is_authenticated:
        notifications = Notification.objects.filter(user=request.user).order_by('-id')
        unread_count = notifications.filter(is_read=False).count()
    return render(request, 'pets/home.html', {
        'unread_count': unread_count,
        'notifications': notifications
    })


# -------------------------
# Signup
# -------------------------
def signup_view(request):
    if request.method == 'POST':
        form = SignUpForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            messages.success(request, "Account created successfully!")
            return redirect('pets:home')
    else:
        form = SignUpForm()
    return render(request, 'accounts/signup.html', {'form': form})


# -------------------------
# Pet List
# -------------------------
def pet_list(request):
    pets = Pet.objects.all()
    return render(request, 'pets/pet_list.html', {'pets': pets})


# -------------------------
# Add Pet
# -------------------------
@login_required
def add_pet(request):
    if request.method == 'POST':
        form = PetForm(request.POST, request.FILES)
        if form.is_valid():
            pet = form.save(commit=False)
            pet.owner = request.user
            pet.save()
            messages.success(request, f"Pet '{pet.name}' added successfully!")
            return redirect('pets:pet_list')
    else:
        form = PetForm()
    return render(request, 'pets/add_pet.html', {'form': form})


# -------------------------
# Edit Pet
# -------------------------
@login_required
def edit_pet(request, pet_id):
    pet = get_object_or_404(Pet, id=pet_id)

    if not request.user.is_staff and pet.owner != request.user:
        return redirect('pets:pet_list')

    if request.method == 'POST':
        form = PetForm(request.POST, request.FILES, instance=pet)
        if form.is_valid():
            form.save()
            messages.success(request, f"Pet '{pet.name}' updated successfully!")
            return redirect('pets:pet_list')
    else:
        form = PetForm(instance=pet)

    return render(request, 'pets/add_pet.html', {'form': form, 'edit': True})


# -------------------------
# Delete Pet
# -------------------------
@login_required
def delete_pet(request, pet_id):
    pet = get_object_or_404(Pet, id=pet_id)

    if not request.user.is_staff and pet.owner != request.user:
        return redirect('pets:pet_list')

    if request.method == 'POST':
        pet.delete()
        messages.success(request, f"Pet '{pet.name}' deleted successfully!")
        return redirect('pets:pet_list')

    return render(request, 'pets/delete_pet_confirm.html', {'pet': pet})


# -------------------------
# Admin Dashboard
# -------------------------
@login_required
def admin_dashboard(request):
    if not request.user.is_staff:
        return redirect('pets:home')
    
    pending_pets = Pet.objects.filter(status='Pending')
    available_pets = Pet.objects.filter(status='Available')
    lost_pets = Pet.objects.filter(status='Lost')
    found_pets = Pet.objects.filter(status='Found')
    adopted_pets = Pet.objects.filter(status='Adopted')
    adoption_requests = AdoptionRequest.objects.filter(status='Pending')

    return render(request, 'accounts/admin_dashboard.html', {
        'pending_pets': pending_pets,
        'available_pets': available_pets,
        'lost_pets': lost_pets,
        'found_pets': found_pets,
        'adopted_pets': adopted_pets,
        'adoption_requests': adoption_requests,
    })


# -------------------------
# Update Pet Status (Admin)
# -------------------------
@login_required
def update_pet_status(request, pet_id, status):
    if not request.user.is_staff:
        return redirect('pets:home')
    
    pet = get_object_or_404(Pet, id=pet_id)
    pet.status = status
    pet.save()

    Notification.objects.create(
        user=pet.owner,
        message=f"Your pet '{pet.name}' status has been updated to {status}."
    )
    messages.success(request, f"Pet '{pet.name}' status updated to {status}!")
    return redirect('pets:admin_dashboard')


# -------------------------
# Request Adoption (User)
# -------------------------
@login_required
def request_adoption(request, pet_id):
    pet = get_object_or_404(Pet, id=pet_id)

    if AdoptionRequest.objects.filter(pet=pet, requester=request.user).exists():
        messages.warning(request, f"You already requested adoption for '{pet.name}'.")
        return redirect('pets:pet_list')

    AdoptionRequest.objects.create(pet=pet, requester=request.user)
    messages.success(request, f"Adoption request for '{pet.name}' sent successfully!")

    admins = User.objects.filter(is_staff=True)
    for admin in admins:
        Notification.objects.create(
            user=admin,
            message=f"{request.user.username} requested adoption for '{pet.name}'."
        )

    return redirect('pets:pet_list')


# -------------------------
# Approve / Reject Adoption Requests (Admin)
# -------------------------
@login_required
def approve_request(request, req_id):
    if not request.user.is_staff:
        return redirect('pets:home')

    adoption_req = get_object_or_404(AdoptionRequest, id=req_id)
    adoption_req.status = 'Approved'
    adoption_req.save()

    pet = adoption_req.pet
    pet.status = 'Adopted'
    pet.save()

    Notification.objects.create(
        user=adoption_req.requester,
        message=f"Your adoption request for '{pet.name}' has been Approved!"
    )
    messages.success(request, f"Request approved for '{pet.name}'.")
    return redirect('pets:admin_dashboard')


@login_required
def reject_request(request, req_id):
    if not request.user.is_staff:
        return redirect('pets:home')

    adoption_req = get_object_or_404(AdoptionRequest, id=req_id)
    adoption_req.status = 'Rejected'
    adoption_req.save()

    Notification.objects.create(
        user=adoption_req.requester,
        message=f"Your adoption request for '{adoption_req.pet.name}' has been Rejected."
    )
    messages.warning(request, f"Request rejected for '{adoption_req.pet.name}'.")
    return redirect('pets:admin_dashboard')


# -------------------------
# View My Adoption Requests (User)
# -------------------------
@login_required
def adoption_requests(request):
    requests = AdoptionRequest.objects.filter(requester=request.user)
    return render(request, 'accounts/adoption_requests.html', {'requests': requests})
