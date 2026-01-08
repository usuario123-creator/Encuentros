from django.db import models
from django.db.models import UniqueConstraint

class Rama(models.Model):
    id_rama = models.AutoField(primary_key=True)
    nombre = models.CharField(max_length=100)

    def __str__(self):
        return self.nombre

class Categoria(models.Model):
    nombre = models.CharField(max_length=100)

    def __str__(self):
        return self.nombre

class Torneo(models.Model):
    id_torneo = models.AutoField(primary_key=True)
    id_rama = models.ForeignKey(Rama, on_delete=models.CASCADE)
    año = models.IntegerField()
    nombre = models.CharField(max_length=100)

    def __str__(self):
        return f"{self.nombre} ({self.año})"

class Arbitro(models.Model):
    id_arbitro = models.AutoField(primary_key=True)
    nombre = models.CharField(max_length=100)

    def __str__(self):
        return self.nombre

class Equipo(models.Model):
    nombre = models.CharField(max_length=100)
    rama = models.ForeignKey(Rama, on_delete=models.CASCADE)
    categoria = models.ForeignKey(Categoria, on_delete=models.CASCADE, null=True, blank=True)

    class Meta:
        constraints = [
            UniqueConstraint(fields=['nombre', 'rama'], name='unique_equipo_por_rama')
        ]

    def __str__(self):
        return self.nombre

class Lugar(models.Model):
    nombre = models.CharField(max_length=100)

    def __str__(self):
        return self.nombre

class Encuentro(models.Model):
    id_encuentro = models.AutoField(primary_key=True)
    id_torneo = models.ForeignKey(Torneo, on_delete=models.CASCADE)
    id_rama = models.ForeignKey(Rama, on_delete=models.CASCADE, null=True, blank=True)
    lugar = models.ForeignKey(Lugar, on_delete=models.CASCADE)
    categoria = models.ForeignKey(Categoria, on_delete=models.CASCADE, null=True, blank=True)
    equipo_local = models.ForeignKey(
        Equipo,
        on_delete=models.CASCADE,
        related_name="encuentros_locales",
    )
    equipo_visitante = models.ForeignKey(
        Equipo,
        on_delete=models.CASCADE,
        related_name="encuentros_visitantes",
    )
    id_arbitro = models.ForeignKey(Arbitro, on_delete=models.CASCADE)
    fecha = models.DateField()
    hora = models.TimeField()
    jornada = models.IntegerField()

    def __str__(self):
        return f"{self.equipo_local} vs {self.equipo_visitante} - {self.fecha}"
