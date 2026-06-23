from django.db import models


class Factura(models.Model):
    id = models.AutoField(primary_key=True)
    fecha = models.DateField(null=True, blank=True)
    iva = models.DecimalField(max_digits=10, decimal_places=2, null=True, blank=True)

    class Meta:
        db_table = "factura"
        managed = False  # La tabla ya existe en la BD

    def __str__(self):
        return f"Factura #{self.id} — {self.fecha}"


class Cliente(models.Model):
    id = models.AutoField(primary_key=True)
    nombre = models.CharField(max_length=25)
    cedula = models.CharField(max_length=10)

    class Meta:
        db_table = "cliente"
        managed = False

    def __str__(self):
        return f"{self.nombre} ({self.cedula})"


class Boleto(models.Model):
    numero = models.AutoField(primary_key=True)
    id_cliente = models.ForeignKey(
        Cliente,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        db_column="id_cliente",
        related_name="boletos",
    )
    id_factura = models.ForeignKey(
        Factura,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        db_column="id_factura",
        related_name="boletos",
    )
    fila = models.CharField(max_length=25)
    asiento = models.CharField(max_length=25)
    sector = models.CharField(max_length=25)
    id_concierto = models.CharField(
        max_length=25,
        null=True,
        blank=True,
        db_column="id_concierto",
        verbose_name="ID Concierto (referencia externa)",
    )

    class Meta:
        db_table = "boleto"
        managed = False

    def __str__(self):
        return f"Boleto #{self.numero} — Sector {self.sector}, Fila {self.fila}, Asiento {self.asiento}"