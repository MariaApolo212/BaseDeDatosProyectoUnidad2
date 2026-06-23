from rest_framework import serializers
from .models import Boleto, Cliente, Factura


# ── Factura ────────────────────────────────────────────────────────────────────

class FacturaSerializer(serializers.ModelSerializer):
    class Meta:
        model = Factura
        fields = "__all__"


# ── Cliente ────────────────────────────────────────────────────────────────────

class ClienteSerializer(serializers.ModelSerializer):
    class Meta:
        model = Cliente
        fields = "__all__"


# ── Boleto (simple — sin anidar) ───────────────────────────────────────────────

class BoletoSerializer(serializers.ModelSerializer):
    class Meta:
        model = Boleto
        fields = "__all__"


# ── Boleto (detalle — con cliente y factura anidados) ──────────────────────────

class BoletoDetalleSerializer(serializers.ModelSerializer):
    id_cliente = ClienteSerializer(read_only=True)
    id_factura = FacturaSerializer(read_only=True)

    class Meta:
        model = Boleto
        fields = [
            "numero",
            "id_cliente",
            "id_factura",
            "fila",
            "asiento",
            "sector",
            "id_concierto", 
        ]


# ── Factura (detalle — con boletos anidados) ───────────────────────────────────

class FacturaDetalleSerializer(serializers.ModelSerializer):
    boletos = BoletoSerializer(many=True, read_only=True)

    class Meta:
        model = Factura
        fields = ["id", "fecha", "iva", "boletos"]


# ── Cliente (detalle — con boletos anidados) ───────────────────────────────────

class ClienteDetalleSerializer(serializers.ModelSerializer):
    boletos = BoletoSerializer(many=True, read_only=True)

    class Meta:
        model = Cliente
        fields = ["id", "nombre", "cedula", "boletos"]