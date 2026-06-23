from rest_framework import status
from rest_framework.response import Response
from rest_framework.views import APIView

from .models import Artista, Concierto, Costos, Presenta
from .serializers import (
    ArtistaSerializer,
    ConciertoDetalleSerializer,
    ConciertoSerializer,
    CostosSerializer,
    PresentaSerializer,
)


# ══════════════════════════════════════════════════════════════════════════════
#  CONCIERTO
# ══════════════════════════════════════════════════════════════════════════════

class ConciertoListView(APIView):
    """
    GET  /api/conciertos/        → lista todos los conciertos
    POST /api/conciertos/        → crea un concierto
    """

    def get(self, request):
        conciertos = Concierto.objects.all()
        serializer = ConciertoSerializer(conciertos, many=True)
        return Response(serializer.data, status=status.HTTP_200_OK)

    def post(self, request):
        serializer = ConciertoSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class ConciertoDetailView(APIView):
    """
    GET    /api/conciertos/<id>/  → detalle con presentaciones y costos anidados
    PUT    /api/conciertos/<id>/  → actualización completa
    PATCH  /api/conciertos/<id>/  → actualización parcial
    DELETE /api/conciertos/<id>/  → elimina el concierto
    """

    def _get_object(self, pk):
        try:
            return Concierto.objects.get(pk=pk)
        except Concierto.DoesNotExist:
            return None

    def get(self, request, pk):
        concierto = self._get_object(pk)
        if concierto is None:
            return Response(
                {"error": "Concierto no encontrado."},
                status=status.HTTP_404_NOT_FOUND,
            )
        serializer = ConciertoDetalleSerializer(concierto)
        return Response(serializer.data, status=status.HTTP_200_OK)

    def put(self, request, pk):
        concierto = self._get_object(pk)
        if concierto is None:
            return Response(
                {"error": "Concierto no encontrado."},
                status=status.HTTP_404_NOT_FOUND,
            )
        serializer = ConciertoSerializer(concierto, data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_200_OK)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    def patch(self, request, pk):
        concierto = self._get_object(pk)
        if concierto is None:
            return Response(
                {"error": "Concierto no encontrado."},
                status=status.HTTP_404_NOT_FOUND,
            )
        serializer = ConciertoSerializer(concierto, data=request.data, partial=True)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_200_OK)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    def delete(self, request, pk):
        concierto = self._get_object(pk)
        if concierto is None:
            return Response(
                {"error": "Concierto no encontrado."},
                status=status.HTTP_404_NOT_FOUND,
            )
        concierto.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)


# ══════════════════════════════════════════════════════════════════════════════
#  ARTISTA
# ══════════════════════════════════════════════════════════════════════════════

class ArtistaListView(APIView):
    """
    GET  /api/artistas/   → lista todos los artistas
    POST /api/artistas/   → crea un artista
    """

    def get(self, request):
        artistas = Artista.objects.all()
        serializer = ArtistaSerializer(artistas, many=True)
        return Response(serializer.data, status=status.HTTP_200_OK)

    def post(self, request):
        serializer = ArtistaSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class ArtistaDetailView(APIView):
    """
    GET    /api/artistas/<id>/  → detalle del artista
    PUT    /api/artistas/<id>/  → actualización completa
    PATCH  /api/artistas/<id>/  → actualización parcial
    DELETE /api/artistas/<id>/  → elimina el artista
    """

    def _get_object(self, pk):
        try:
            return Artista.objects.get(pk=pk)
        except Artista.DoesNotExist:
            return None

    def get(self, request, pk):
        artista = self._get_object(pk)
        if artista is None:
            return Response(
                {"error": "Artista no encontrado."},
                status=status.HTTP_404_NOT_FOUND,
            )
        serializer = ArtistaSerializer(artista)
        return Response(serializer.data, status=status.HTTP_200_OK)

    def put(self, request, pk):
        artista = self._get_object(pk)
        if artista is None:
            return Response(
                {"error": "Artista no encontrado."},
                status=status.HTTP_404_NOT_FOUND,
            )
        serializer = ArtistaSerializer(artista, data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_200_OK)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    def patch(self, request, pk):
        artista = self._get_object(pk)
        if artista is None:
            return Response(
                {"error": "Artista no encontrado."},
                status=status.HTTP_404_NOT_FOUND,
            )
        serializer = ArtistaSerializer(artista, data=request.data, partial=True)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_200_OK)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    def delete(self, request, pk):
        artista = self._get_object(pk)
        if artista is None:
            return Response(
                {"error": "Artista no encontrado."},
                status=status.HTTP_404_NOT_FOUND,
            )
        artista.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)


# ══════════════════════════════════════════════════════════════════════════════
#  PRESENTA
# ══════════════════════════════════════════════════════════════════════════════

class PresentaListView(APIView):
    """
    GET  /api/presenta/   → lista todas las presentaciones
    POST /api/presenta/   → crea una presentación
    """

    def get(self, request):
        presentaciones = Presenta.objects.select_related(
            "id_artista", "id_concierto"
        ).all()
        serializer = PresentaSerializer(presentaciones, many=True)
        return Response(serializer.data, status=status.HTTP_200_OK)

    def post(self, request):
        serializer = PresentaSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class PresentaDetailView(APIView):
    """
    GET    /api/presenta/<id>/  → detalle de una presentación
    PUT    /api/presenta/<id>/  → actualización completa
    PATCH  /api/presenta/<id>/  → actualización parcial
    DELETE /api/presenta/<id>/  → elimina la presentación
    """

    def _get_object(self, pk):
        try:
            return Presenta.objects.select_related(
                "id_artista", "id_concierto"
            ).get(pk=pk)
        except Presenta.DoesNotExist:
            return None

    def get(self, request, pk):
        presenta = self._get_object(pk)
        if presenta is None:
            return Response(
                {"error": "Presentación no encontrada."},
                status=status.HTTP_404_NOT_FOUND,
            )
        serializer = PresentaSerializer(presenta)
        return Response(serializer.data, status=status.HTTP_200_OK)

    def put(self, request, pk):
        presenta = self._get_object(pk)
        if presenta is None:
            return Response(
                {"error": "Presentación no encontrada."},
                status=status.HTTP_404_NOT_FOUND,
            )
        serializer = PresentaSerializer(presenta, data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_200_OK)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    def patch(self, request, pk):
        presenta = self._get_object(pk)
        if presenta is None:
            return Response(
                {"error": "Presentación no encontrada."},
                status=status.HTTP_404_NOT_FOUND,
            )
        serializer = PresentaSerializer(presenta, data=request.data, partial=True)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_200_OK)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    def delete(self, request, pk):
        presenta = self._get_object(pk)
        if presenta is None:
            return Response(
                {"error": "Presentación no encontrada."},
                status=status.HTTP_404_NOT_FOUND,
            )
        presenta.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)


# ══════════════════════════════════════════════════════════════════════════════
#  COSTOS
# ══════════════════════════════════════════════════════════════════════════════

class CostosListView(APIView):
    """
    GET  /api/costos/   → lista todos los costos
    POST /api/costos/   → crea un costo
    """

    def get(self, request):
        costos = Costos.objects.select_related("id_concierto").all()
        serializer = CostosSerializer(costos, many=True)
        return Response(serializer.data, status=status.HTTP_200_OK)

    def post(self, request):
        serializer = CostosSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class CostosDetailView(APIView):
    """
    GET    /api/costos/<id>/  → detalle de un costo
    PUT    /api/costos/<id>/  → actualización completa
    PATCH  /api/costos/<id>/  → actualización parcial
    DELETE /api/costos/<id>/  → elimina el costo
    """

    def _get_object(self, pk):
        try:
            return Costos.objects.select_related("id_concierto").get(pk=pk)
        except Costos.DoesNotExist:
            return None

    def get(self, request, pk):
        costo = self._get_object(pk)
        if costo is None:
            return Response(
                {"error": "Costo no encontrado."},
                status=status.HTTP_404_NOT_FOUND,
            )
        serializer = CostosSerializer(costo)
        return Response(serializer.data, status=status.HTTP_200_OK)

    def put(self, request, pk):
        costo = self._get_object(pk)
        if costo is None:
            return Response(
                {"error": "Costo no encontrado."},
                status=status.HTTP_404_NOT_FOUND,
            )
        serializer = CostosSerializer(costo, data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_200_OK)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    def patch(self, request, pk):
        costo = self._get_object(pk)
        if costo is None:
            return Response(
                {"error": "Costo no encontrado."},
                status=status.HTTP_404_NOT_FOUND,
            )
        serializer = CostosSerializer(costo, data=request.data, partial=True)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_200_OK)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    def delete(self, request, pk):
        costo = self._get_object(pk)
        if costo is None:
            return Response(
                {"error": "Costo no encontrado."},
                status=status.HTTP_404_NOT_FOUND,
            )
        costo.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)
