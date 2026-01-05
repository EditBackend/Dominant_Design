from django.db import models

# Create your models here.
class Xizmatlar(models.Model):
    name = models.CharField(max_length=100)
    bio = models.TextField(blank=True)
    image = models.ImageField()
    description = models.TextField()


    def __str__(self):
        return f"{self.name}"


class Portfolio(models.Model):
    name = models.CharField(max_length=100)
    bio = models.TextField(blank=True)
    image = models.ImageField()
    description = models.TextField()

    def __str__(self):
        return self.name


class VideoLoyihalar(models.Model):
    name = models.CharField(max_length=100)
    bio = models.TextField(blank=True)
    video = models.URLField()
    description = models.TextField()

    def __str__(self):
        return self.name


class Galereya(models.Model):
    name = models.CharField(max_length=100)
    bio = models.TextField(blank=True)
    image = models.ImageField()
    description = models.TextField()

    def __str__(self):
        return self.name




class Hamkorlarimiz(models.Model):
    image = models.ImageField()

    def __str__(self):
        return self.image

class TarifReja(models.Model):
    name = models.CharField(max_length=100)
    price = models.DecimalField(max_digits=10, decimal_places=2)
    description = models.TextField()
    features = models.TextField(help_text="Har bir xususiyatni yangi qatorda yozing")

    def feature_list(self):
        return self.features.split('\n')

    def __str__(self):
        return self.name

class Jamoa(models.Model):
    name = models.CharField(max_length=100)
    bio = models.TextField(blank=True)
    image = models.ImageField()
    description = models.TextField()

    def __str__(self):
        return self.name

class Murojaat(models.Model):
    name = models.CharField(max_length=100)
    phone = models.CharField(max_length=20)
    message = models.TextField()

    def __str__(self):
        return f"{self.ism} - {self.telefon}"



