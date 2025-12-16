from django.db import models


class Journal(models.Model):
    name = models.CharField(max_length=100)
    impact_factor = models.FloatField()

    def __str__(self):
        return self.name


class Author(models.Model):
    fio = models.CharField(max_length=100)
    organization = models.CharField(max_length=100)

    def __str__(self):
        return self.fio


class Publication(models.Model):
    title = models.CharField(max_length=200)
    date = models.DateField()
    journal = models.ForeignKey(Journal, on_delete=models.CASCADE)
    authors = models.ManyToManyField(Author)

    def __str__(self):
        return self.title