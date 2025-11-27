from django.db import models
from django.contrib.auth.models import AbstractUser
from django.core.validators import MinValueValidator, MaxValueValidator
from django.db.models import TextField
from phonenumber_field.modelfields import PhoneNumberField

class Country(models.Model):
    country_name = models.CharField(max_length=100, unique=True)
    def __str__(self):
        return self.country_name

class City(models.Model):
    city_name = models.CharField(max_length=100, unique=True)
    def __str__(self):
        return self.city_name

class UserProfile(AbstractUser):
    age = models.PositiveIntegerField(validators=[MinValueValidator(18), MaxValueValidator(80)], null=True, blank=True)
    phone = PhoneNumberField()
    UserRole = (
        ('guest','guest'),
        ('host','host')
    )
    user_role = models.CharField(max_length=20, choices=UserRole, default='guest')
    register_date = models.DateTimeField(auto_now_add=True)
    country = models.ForeignKey(Country, on_delete=models.CASCADE, null=True, blank=True)
    city = models.ForeignKey(City, on_delete=models.CASCADE, null=True, blank=True)
    user_image = models.ImageField(upload_to='users_image/', null=True, blank=True)

    def __str__(self):
        return f'{self.first_name},{self.last_name}'

class Rules(models.Model):
    RuleChoices = (
        ('no_smoking','no_smoking'),
        ('no_alcohol','no_alcohol'),
        ('pets_allowed','pets_allowed')
    )
    rules = models.CharField(max_length=100,choices=RuleChoices)

    def __str__(self):
        return self.rules


class Property(models.Model):
    property_name = models.CharField(max_length=100)
    price_per_night = models.PositiveIntegerField()
    title = TextField()
    description = TextField()
    country = models.ForeignKey(Country, on_delete=models.CASCADE)
    city = models.ForeignKey(City, on_delete=models.CASCADE)
    address = models.CharField(max_length=100)
    PropertyType = (
        ('apartament','apartament'),
        ('house', 'house'),
        ('studio', 'studio')
    )
    property_type = models.CharField(max_length=100, choices=PropertyType)
    rules = models.ManyToManyField(Rules)
    property_stars = models.PositiveSmallIntegerField(choices=[(i, str(i))for i in range(1, 6)])
    max_guests = models.PositiveSmallIntegerField()
    bedrooms = models.PositiveSmallIntegerField()
    bathrooms = models.PositiveSmallIntegerField()
    owner = models.ForeignKey(UserProfile, on_delete=models.CASCADE, related_name='property_owner')
    active = models.BooleanField()
    def __str__(self):
        return self.property_name


    def get_avg_rating(self):
        reviews = self.reviews.all()
        if reviews.exists():
            return round(sum(i.rating for i in reviews) / reviews.count(), 1)
        return 0

    def get_count_people(self):
        reviews = self.reviews.all()
        return reviews.count()

class PropertyImage(models.Model):
    property = models.ForeignKey(Property, on_delete=models.CASCADE, related_name='property_image')
    property_image = models.ImageField(upload_to='property_image/')
    def __str__(self):
        return f'{self.property},{self.property_image}'


class Booking(models.Model):
    property = models.ForeignKey(Property, on_delete=models.CASCADE)
    guest = models.ForeignKey(UserProfile, on_delete=models.CASCADE)
    check_in = models.DateField()
    check_out = models.DateField()
    StatusChoices = (
        ('pending','pending'),
        ('approved','approved'),
        ('rejected','rejected'),
        ('cancelled','cancelled'),
    )
    created_date = models.DateTimeField(auto_now_add=True)
    def __str__(self):
        return f'{self.property},{self.guest}'

class Review(models.Model):
    property = models.ForeignKey(Property, on_delete=models.CASCADE, related_name='reviews')
    guest = models.ForeignKey(UserProfile, on_delete=models.CASCADE)
    rating = models.PositiveSmallIntegerField(choices=[(i, str(i))for i in range(1, 6)])
    comment = models.TextField()
    created_date = models.DateTimeField(auto_now_add=True)
    def str(self):
        return f'{self.property},{self.guest}'








