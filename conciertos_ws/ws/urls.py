from django.urls import path
from . import views

# Prefijo raíz sugerido en el proyecto principal:
#   path("api/", include("conciertos.urls"))

urlpatterns = [

    # ── Conciertos ─────────────────────────────────────────────────────────────
    # GET  → lista completa
    # POST → crear
    path(
        "conciertos/",
        views.ConciertoListView.as_view(),
        name="concierto-list",
    ),
    # GET    → detalle con presentaciones y costos anidados
    # PUT    → actualización completa
    # PATCH  → actualización parcial
    # DELETE → eliminar
    path(
        "conciertos/<str:pk>/",
        views.ConciertoDetailView.as_view(),
        name="concierto-detail",
    ),

    # ── Artistas ───────────────────────────────────────────────────────────────
    path(
        "artistas/",
        views.ArtistaListView.as_view(),
        name="artista-list",
    ),
    path(
        "artistas/<str:pk>/",
        views.ArtistaDetailView.as_view(),
        name="artista-detail",
    ),

    # ── Presenta ───────────────────────────────────────────────────────────────
    path(
        "presenta/",
        views.PresentaListView.as_view(),
        name="presenta-list",
    ),
    path(
        "presenta/<int:pk>/",
        views.PresentaDetailView.as_view(),
        name="presenta-detail",
    ),

    # ── Costos ─────────────────────────────────────────────────────────────────
    path(
        "costos/",
        views.CostosListView.as_view(),
        name="costos-list",
    ),
    path(
        "costos/<int:pk>/",
        views.CostosDetailView.as_view(),
        name="costos-detail",
    ),
]