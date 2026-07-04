from django.db import models
from cloudinary.models import CloudinaryField

class Car(models.Model):
    FUEL_CHOICES = [
        ('petrol', 'Бензин'),
        ('diesel', 'Дизель'),
        ('electric', 'Електро'),
        ('hybrid', 'Гібрид'),
        ('gas', 'Газ / Бензин'),
    ]
    
    GEARBOX_CHOICES = [
        ('manual', 'Ручна / Механіка'),
        ('automatic', 'Автомат'),
        ('robot', 'Робот'),
        ('variator', 'Варіатор'),
    ]

    brand = models.CharField(max_length=50, verbose_name="Марка")
    model = models.CharField(max_length=50, verbose_name="Модель")
    year = models.IntegerField(verbose_name="Рік випуску")
    price = models.IntegerField(verbose_name="Ціна ($)")
    mileage = models.IntegerField(verbose_name="Пробіг (тис. км)")
    fuel_type = models.CharField(max_length=20, choices=FUEL_CHOICES, default='petrol', verbose_name="Тип палива")
    gearbox = models.CharField(max_length=20, choices=GEARBOX_CHOICES, default='manual', verbose_name="Коробка передач")
    description = models.TextField(blank=True, null=True, verbose_name="Опис від продавця")
    created_at = models.DateTimeField(auto_now_add=True, verbose_name="Дата додавання")

    image = CloudinaryField(blank=True, null=True, verbose_name="Фото автомобіля")

    def __str__(self):
        return f"{self.brand} {self.model} ({self.year})"