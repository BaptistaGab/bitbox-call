from django.db.models.signals import post_save
from django.dispatch import receiver
from django.contrib.auth.models import User
from .models import UserProfile, Company

@receiver(post_save, sender=User)
def create_user_profile(sender, instance, created, **kwargs):
    if not created:
        return

    if instance.is_superuser:
        company = Company.objects.get(name="Bit Box Tech Company")
    else:
        company = Company.objects.get(name="Definir Cia")

    UserProfile.objects.create(
        user=instance,
        company=company
    )