from django.urls import path
from . import views

# Conectar en boleteria/boleteria/urls.py:
#   path("app/", include("app.urls"))

urlpatterns = [

    # ── Conciertos (WS — solo lectura) ────────────────────────────────────────
    path("conciertos/",          views.concierto_list,   name="concierto-list"),
    path("conciertos/<str:pk>/", views.concierto_detail, name="concierto-detail"),

    # ── Artistas (WS — solo lectura) ──────────────────────────────────────────
    path("artistas/",            views.artista_list,     name="artista-list"),
    path("artistas/<str:pk>/",   views.artista_detail,   name="artista-detail"),

    # ── Clientes (BD propia — CRUD) ───────────────────────────────────────────
    path("clientes/",                  views.cliente_list,   name="cliente-list"),
    path("clientes/nuevo/",            views.cliente_create, name="cliente-create"),
    path("clientes/<int:pk>/editar/",  views.cliente_edit,   name="cliente-edit"),
    path("clientes/<int:pk>/eliminar/",views.cliente_delete, name="cliente-delete"),

    # ── Facturas (BD propia — CRUD) ───────────────────────────────────────────
    path("facturas/",                  views.factura_list,   name="factura-list"),
    path("facturas/nueva/",            views.factura_create, name="factura-create"),
    path("facturas/<int:pk>/editar/",  views.factura_edit,   name="factura-edit"),
    path("facturas/<int:pk>/eliminar/",views.factura_delete, name="factura-delete"),

    # ── Boletos (BD propia — CRUD + datos del WS en formulario) ───────────────
    path("boletos/",                   views.boleto_list,    name="boleto-list"),
    path("boletos/nuevo/",             views.boleto_create,  name="boleto-create"),
    path("boletos/<int:pk>/editar/",   views.boleto_edit,    name="boleto-edit"),
    path("boletos/<int:pk>/eliminar/", views.boleto_delete,  name="boleto-delete"),
]
