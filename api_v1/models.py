from django.db import models

class Pet(models.Model):
    SPECIES = [
        ('dog', 'Собака'),
        ('cat', 'Кошка'),
        ('bird', 'Птица'),
        ('other', 'Другое'),
    ]

    name = models.CharField(max_length=100, verbose_name="Кличка")
    species = models.CharField(max_length=20, choices=SPECIES, verbose_name="Вид")
    breed = models.CharField(max_length=100, blank=True, default="", verbose_name="Порода")
    age_years = models.PositiveSmallIntegerField(default=0, verbose_name="Возраст")
    owner_phone = models.CharField(max_length=20, verbose_name="Телефон владельца")
    created_at = models.DateTimeField(auto_now_add=True, verbose_name="Дата регистрации")

    def __str__(self):
        return f"{self.name} ({self.get_species_display()})"