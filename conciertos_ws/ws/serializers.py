from rest_framework import serializers
from .models import Artista, Concierto, Costos, Presenta


# ── Artista ────────────────────────────────────────────────────────────────────

class ArtistaSerializer(serializers.ModelSerializer):
    class Meta:
        model = Artista
        fields = "__all__"


# ── Costos ─────────────────────────────────────────────────────────────────────

class CostosSerializer(serializers.ModelSerializer):
    class Meta:
        model = Costos
        fields = "__all__"


# ── Presenta ───────────────────────────────────────────────────────────────────

class PresentaSerializer(serializers.ModelSerializer):
    # Representación legible de las FK (solo lectura)
    artista_nombre = serializers.CharField(
        source="id_artista.nombre_artistico", read_only=True
    )
    concierto_nombre = serializers.CharField(
        source="id_concierto.nombre", read_only=True
    )

    class Meta:
        model = Presenta
        fields = [
            "id",
            "id_artista",
            "artista_nombre",
            "id_concierto",
            "concierto_nombre",
            "orden",
            "tipo_presentacion",
            "tiempo_escenario",
        ]


# ── Concierto (simple — sin anidar) ────────────────────────────────────────────

class ConciertoSerializer(serializers.ModelSerializer):
    class Meta:
        model = Concierto
        fields = "__all__"


# ── Concierto (detalle — con presentaciones y costos anidados) ─────────────────

class ConciertoDetalleSerializer(serializers.ModelSerializer):
    presentaciones = PresentaSerializer(many=True, read_only=True)
    costos = CostosSerializer(many=True, read_only=True)

    class Meta:
        model = Concierto
        fields = [
            "id",
            "nombre",
            "lugar",
            "fecha",
            "hora",
            "presentaciones",
            "costos",
        ]