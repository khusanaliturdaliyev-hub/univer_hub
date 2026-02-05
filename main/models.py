from django.db import models

class Yonalish(models.Model):
    nom = models.CharField(max_length=255)
    aktiv = models.BooleanField(default=True)

    def __str__(self):
        return self.nom
    class Meta:
        verbose_name = 'Yonalish'
        verbose_name_plural = 'Yonalishlar'

class Fan(models.Model):
    nom = models.CharField(max_length=255)
    asosiy = models.BooleanField(default=False)
    yonalish = models.ForeignKey(Yonalish, on_delete=models.CASCADE)

    def __str__(self):
        return self.nom
    class Meta:
        verbose_name = 'Fan'
        verbose_name_plural = 'Fanlar'

class Ustoz(models.Model):
    ism = models.CharField(max_length=255)
    yosh = models.PositiveSmallIntegerField(blank=True, null=True)
    jins = models.CharField(max_length=10, choices=(('Erkak', 'Erkak'),('Ayol', 'Ayol')))
    daraja = models.PositiveSmallIntegerField(max_length=50, blank=True, null=True)

    def __str__(self):
        return self.ism
    class Meta:
        verbose_name = 'Ustoz'
        verbose_name_plural = 'Ustozlar'
