import requests
from django.conf import settings
from django.contrib import messages
from django.shortcuts import redirect, render

WS_BASE = getattr(settings, "WS_CONCIERTOS_URL", "http://localhost:8000/api")


# ══════════════════════════════════════════════════════════════════════════════
#  HELPERS
# ══════════════════════════════════════════════════════════════════════════════

def _ws_get(endpoint):
    url = f"{WS_BASE}/{endpoint}"
    print(f"[WS] GET → {url}")          # verás esto en la consola de Django
    try:
        r = requests.get(url, timeout=5)
        print(f"[WS] status → {r.status_code}")
        r.raise_for_status()
        return r.json(), None
    except requests.exceptions.ConnectionError as e:
        print(f"[WS] ConnectionError: {e}")
        return None, "No se pudo conectar con el web service de conciertos."
    except requests.exceptions.Timeout:
        print(f"[WS] Timeout")
        return None, "El web service tardó demasiado en responder."
    except requests.exceptions.HTTPError as e:
        print(f"[WS] HTTPError: {e}")
        return None, "Recurso no encontrado en el web service."


# ══════════════════════════════════════════════════════════════════════════════
#  CONCIERTOS — solo lectura desde el WS
# ══════════════════════════════════════════════════════════════════════════════

def concierto_list(request):
    data, error = _ws_get("conciertos/")
    return render(request, "app/concierto_list.html", {
        "conciertos": data or [],
        "error": error,
    })


def concierto_detail(request, pk):
    data, error = _ws_get(f"conciertos/{pk}/")
    return render(request, "app/concierto_detail.html", {
        "concierto": data,
        "error": error,
    })


# ══════════════════════════════════════════════════════════════════════════════
#  ARTISTAS — solo lectura desde el WS
# ══════════════════════════════════════════════════════════════════════════════

def artista_list(request):
    data, error = _ws_get("artistas/")
    return render(request, "app/artista_list.html", {
        "artistas": data or [],
        "error": error,
    })


def artista_detail(request, pk):
    data, error = _ws_get(f"artistas/{pk}/")
    return render(request, "app/artista_detail.html", {
        "artista": data,
        "error": error,
    })


# ══════════════════════════════════════════════════════════════════════════════
#  CLIENTES — CRUD completo (BD propia + formularios HTML)
# ══════════════════════════════════════════════════════════════════════════════

from .models import Boleto, Cliente, Factura


def cliente_list(request):
    clientes = Cliente.objects.all()
    return render(request, "app/cliente_list.html", {"clientes": clientes})


def cliente_create(request):
    if request.method == "POST":
        nombre = request.POST.get("nombre", "").strip()
        cedula = request.POST.get("cedula", "").strip()
        if nombre and cedula:
            Cliente.objects.create(nombre=nombre, cedula=cedula)
            messages.success(request, "Cliente registrado correctamente.")
            return redirect("cliente-list")
        messages.error(request, "Todos los campos son obligatorios.")
    return render(request, "app/cliente_form.html", {"accion": "Registrar", "cliente": None})


def cliente_edit(request, pk):
    try:
        cliente = Cliente.objects.get(pk=pk)
    except Cliente.DoesNotExist:
        messages.error(request, "Cliente no encontrado.")
        return redirect("cliente-list")

    if request.method == "POST":
        nombre = request.POST.get("nombre", "").strip()
        cedula = request.POST.get("cedula", "").strip()
        if nombre and cedula:
            cliente.nombre = nombre
            cliente.cedula = cedula
            cliente.save()
            messages.success(request, "Cliente actualizado correctamente.")
            return redirect("cliente-list")
        messages.error(request, "Todos los campos son obligatorios.")

    return render(request, "app/cliente_form.html", {"accion": "Editar", "cliente": cliente})


def cliente_delete(request, pk):
    try:
        cliente = Cliente.objects.get(pk=pk)
    except Cliente.DoesNotExist:
        messages.error(request, "Cliente no encontrado.")
        return redirect("cliente-list")

    if request.method == "POST":
        cliente.delete()
        messages.success(request, "Cliente eliminado correctamente.")
        return redirect("cliente-list")

    return render(request, "app/cliente_confirm_delete.html", {"cliente": cliente})


# ══════════════════════════════════════════════════════════════════════════════
#  FACTURAS — CRUD completo (BD propia + formularios HTML)
# ══════════════════════════════════════════════════════════════════════════════

def factura_list(request):
    facturas = Factura.objects.all()
    return render(request, "app/factura_list.html", {"facturas": facturas})


def factura_create(request):
    if request.method == "POST":
        fecha = request.POST.get("fecha", "").strip()
        iva   = request.POST.get("iva", "").strip()
        if fecha and iva:
            Factura.objects.create(fecha=fecha or None, iva=iva or None)
            messages.success(request, "Factura creada correctamente.")
            return redirect("factura-list")
        messages.error(request, "Todos los campos son obligatorios.")
    return render(request, "app/factura_form.html", {"accion": "Crear", "factura": None})


def factura_edit(request, pk):
    try:
        factura = Factura.objects.get(pk=pk)
    except Factura.DoesNotExist:
        messages.error(request, "Factura no encontrada.")
        return redirect("factura-list")

    if request.method == "POST":
        fecha = request.POST.get("fecha", "").strip()
        iva   = request.POST.get("iva", "").strip()
        if fecha and iva:
            factura.fecha = fecha
            factura.iva   = iva
            factura.save()
            messages.success(request, "Factura actualizada correctamente.")
            return redirect("factura-list")
        messages.error(request, "Todos los campos son obligatorios.")

    return render(request, "app/factura_form.html", {"accion": "Editar", "factura": factura})


def factura_delete(request, pk):
    try:
        factura = Factura.objects.get(pk=pk)
    except Factura.DoesNotExist:
        messages.error(request, "Factura no encontrada.")
        return redirect("factura-list")

    if request.method == "POST":
        factura.delete()
        messages.success(request, "Factura eliminada correctamente.")
        return redirect("factura-list")

    return render(request, "app/factura_confirm_delete.html", {"factura": factura})


# ══════════════════════════════════════════════════════════════════════════════
#  BOLETOS — CRUD completo
# ══════════════════════════════════════════════════════════════════════════════

def boleto_list(request):
    boletos = Boleto.objects.select_related("id_cliente", "id_factura").all()
    conciertos, _ = _ws_get("conciertos/")
    return render(request, "app/boleto_list.html", {
        "boletos":    boletos,
        "conciertos": conciertos or [],
    })


def boleto_create(request):
    conciertos, ws_error = _ws_get("conciertos/")
    clientes = Cliente.objects.all()
    facturas = Factura.objects.all()

    if request.method == "POST":
        id_cliente   = request.POST.get("id_cliente")
        id_factura   = request.POST.get("id_factura")
        fila         = request.POST.get("fila", "").strip()
        asiento      = request.POST.get("asiento", "").strip()
        sector       = request.POST.get("sector", "").strip()
        id_concierto = request.POST.get("id_concierto", "").strip()  # ← nuevo

        if id_cliente and id_factura and fila and asiento and sector and id_concierto:
            Boleto.objects.create(
                id_cliente_id=id_cliente,
                id_factura_id=id_factura,
                fila=fila,
                asiento=asiento,
                sector=sector,
                id_concierto=id_concierto,                           # ← nuevo
            )
            messages.success(request, "Boleto emitido correctamente.")
            return redirect("boleto-list")
        messages.error(request, "Todos los campos son obligatorios.")

    return render(request, "app/boleto_form.html", {
        "accion":     "Emitir",
        "boleto":     None,
        "clientes":   clientes,
        "facturas":   facturas,
        "conciertos": conciertos or [],
        "ws_error":   ws_error,                                      # ← nuevo
    })


def boleto_edit(request, pk):
    try:
        boleto = Boleto.objects.select_related("id_cliente", "id_factura").get(pk=pk)
    except Boleto.DoesNotExist:
        messages.error(request, "Boleto no encontrado.")
        return redirect("boleto-list")

    conciertos, ws_error = _ws_get("conciertos/")
    clientes = Cliente.objects.all()
    facturas = Factura.objects.all()

    if request.method == "POST":
        id_cliente   = request.POST.get("id_cliente")
        id_factura   = request.POST.get("id_factura")
        fila         = request.POST.get("fila", "").strip()
        asiento      = request.POST.get("asiento", "").strip()
        sector       = request.POST.get("sector", "").strip()
        id_concierto = request.POST.get("id_concierto", "").strip()  # ← nuevo

        if id_cliente and id_factura and fila and asiento and sector and id_concierto:
            boleto.id_cliente_id = id_cliente
            boleto.id_factura_id = id_factura
            boleto.fila         = fila
            boleto.asiento      = asiento
            boleto.sector       = sector
            boleto.id_concierto = id_concierto                       # ← nuevo
            boleto.save()
            messages.success(request, "Boleto actualizado correctamente.")
            return redirect("boleto-list")
        messages.error(request, "Todos los campos son obligatorios.")

    return render(request, "app/boleto_form.html", {
        "accion":     "Editar",
        "boleto":     boleto,
        "clientes":   clientes,
        "facturas":   facturas,
        "conciertos": conciertos or [],
        "ws_error":   ws_error,                                      # ← nuevo
    })


def boleto_delete(request, pk):
    try:
        boleto = Boleto.objects.get(pk=pk)
    except Boleto.DoesNotExist:
        messages.error(request, "Boleto no encontrado.")
        return redirect("boleto-list")

    # Resuelve el nombre del concierto para mostrarlo en la confirmación
    concierto_nombre = None
    if boleto.id_concierto:
        conciertos, _ = _ws_get("conciertos/")
        if conciertos:
            match = next((c for c in conciertos if str(c["id"]) == boleto.id_concierto), None)
            concierto_nombre = match["nombre"] if match else None

    if request.method == "POST":
        boleto.delete()
        messages.success(request, "Boleto anulado correctamente.")
        return redirect("boleto-list")

    return render(request, "app/boleto_confirm_delete.html", {
        "boleto":           boleto,
        "concierto_nombre": concierto_nombre,
    })