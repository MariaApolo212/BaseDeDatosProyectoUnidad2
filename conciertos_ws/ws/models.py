from django.db import models


class Concierto(models.Model):
    id = models.CharField(max_length=25, primary_key=True)
    nombre = models.CharField(max_length=25)
    lugar = models.CharField(max_length=50)
    fecha = models.DateField(null=True, blank=True)
    hora = models.TimeField(null=True, blank=True)

    class Meta:
        db_table = "concierto"
        managed = False  # La tabla ya existe en la BD

    def __str__(self):
        return f"{self.nombre} — {self.lugar}"


class Artista(models.Model):
    id = models.CharField(max_length=25, primary_key=True)
    nombre_artistico = models.CharField(max_length=25)
    genero = models.CharField(max_length=25)

    class Meta:
        db_table = "artista"
        managed = False

    def __str__(self):
        return self.nombre_artistico


class Presenta(models.Model):
    id = models.AutoField(primary_key=True)
    id_artista = models.ForeignKey(
        Artista,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        db_column="id_artista",
        related_name="presentaciones",
    )
    id_concierto = models.ForeignKey(
        Concierto,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        db_column="id_concierto",
        related_name="presentaciones",
    )
    orden = models.IntegerField(null=True, blank=True)
    tipo_presentacion = models.CharField(max_length=25)
    tiempo_escenario = models.TimeField(null=True, blank=True)

    class Meta:
        db_table = "presenta"
        managed = False

    def __str__(self):
        return f"Presentación #{self.id} — {self.tipo_presentacion}"


class Costos(models.Model):
    id = models.AutoField(primary_key=True)
    id_concierto = models.ForeignKey(
        Concierto,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        db_column="id_concierto",
        related_name="costos",
    )
    tipo = models.CharField(max_length=25, null=True, blank=True)
    precio = models.DecimalField(max_digits=10, decimal_places=2, null=True, blank=True)

    class Meta:
        db_table = "costos"
        managed = False

    def __str__(self):
        return f"{self.tipo} — ${self.precio}"
