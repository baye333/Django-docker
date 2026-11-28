from decimal import Decimal

from django.db import migrations, models


def create_initial_products(apps, schema_editor):
    Produit = apps.get_model("produits", "Produit")
    Produit.objects.bulk_create(
        [
            Produit(
                nom="Ordinateur portable",
                description="Ordinateur portable polyvalent.",
                prix=Decimal("450000.00"),
                stock=10,
            ),
            Produit(
                nom="Souris sans fil",
                description="Souris sans fil ergonomique.",
                prix=Decimal("12000.00"),
                stock=25,
            ),
        ]
    )


class Migration(migrations.Migration):
    initial = True

    dependencies = []

    operations = [
        migrations.CreateModel(
            name="Produit",
            fields=[
                (
                    "id",
                    models.BigAutoField(
                        auto_created=True,
                        primary_key=True,
                        serialize=False,
                        verbose_name="ID",
                    ),
                ),
                ("nom", models.CharField(max_length=150)),
                ("description", models.TextField(blank=True)),
                ("prix", models.DecimalField(decimal_places=2, max_digits=10)),
                ("stock", models.PositiveIntegerField(default=0)),
            ],
        ),
        migrations.RunPython(create_initial_products, migrations.RunPython.noop),
    ]
