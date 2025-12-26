from django.db import migrations


def create_default_companies(apps, schema_editor):
    Company = apps.get_model('tickets', 'Company')

    Company.objects.get_or_create(name="Definir Cia")
    Company.objects.get_or_create(name="Bit Box Tech Company")


class Migration(migrations.Migration):

    dependencies = [
        ('tickets', '0002_userprofile'),
    ]

    operations = [
        migrations.RunPython(create_default_companies),
    ]
