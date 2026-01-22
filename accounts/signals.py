from django.conf import settings
from django.core.mail import send_mail
from django.db.models.signals import post_save
from django.dispatch import receiver
from django.contrib.auth import get_user_model

User = get_user_model()

@receiver(post_save, sender=User)
def send_account_created_email(sender, instance, created, **kwargs):
    if created and instance.email:
        subject = "Welcome to Pet Adoption & Rescue Portal"
        message = (
            f"Hello {instance.username},\n\n"
            "Your account has been created successfully.\n\n"
            "You can now:\n"
            "- Add pets\n"
            "- Apply for adoption\n"
            "- Receive notifications\n\n"
            "Thank you for joining us!\n\n"
            "Pet Rescue Team"
        )

        send_mail(
            subject,
            message,
            settings.EMAIL_HOST_USER,
            [instance.email],
            fail_silently=False,
        )
