from io import BytesIO

from django.http import HttpRequest, HttpResponse, JsonResponse
from django.core.paginator import Paginator
from django.shortcuts import render, get_object_or_404, redirect
from reportlab.pdfgen import canvas
from django.http import HttpResponse
from reportlab.lib.pagesizes import letter


# Create your views here.
from django.shortcuts import render, get_object_or_404, redirect
from .models import Pedido
from .forms import PedidoForm
# Crear las vistas para las operaciones CRUD


def listar_pedidos(request: HttpRequest):
    pedidos = Pedido.objects.all()

    paginator = Paginator(pedidos, 5)

    page_number = request.GET.get('page')
    page = paginator.get_page(page_number)

    return render(request, 'pedidos/listar_pedidos.html', {"page": page})


def report_pdf(request: HttpRequest, pk: int):
    pedido = get_object_or_404(Pedido, pk=pk)

    # Almacena el archivo temporal
    buffer = BytesIO()

    cc = canvas.Canvas(buffer, pagesize=letter)

    cc.setFont('Helvetica-Bold', 22)
    cc.drawString(100, 750, 'REPORTE DEL PEDIDO')

    cc.setFont('Helvetica', 16)
    cc.drawString(100, 700, f'ID: {pedido.id}')
    cc.drawString(100, 670, f'Cliente: {pedido.cliente}')
    cc.drawString(100, 640, f'Producto: {pedido.producto}')
    cc.drawString(100, 610, f'Cantidad: {pedido.cantidad}')
    cc.drawString(100, 590, f'Estado: {pedido.estado}')

    cc.showPage()
    cc.save()

    buffer.seek(0)

    # Respondemos con el archivo
    return HttpResponse(buffer, content_type="application/pdf", headers={'Content-Disposition': 'attachment; filename="pedido.pdf"'})


def crear_pedido(request):
    if request.method == 'POST':
        form = PedidoForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('listar_pedidos')
    else:
        form = PedidoForm()
    return render(request, 'pedidos/crear_pedido.html', {'form': form})


def ver_pedido(request, pk):
    pedido = get_object_or_404(Pedido, pk=pk)
    return render(request, 'pedidos/ver_pedido.html', {'pedido': pedido})


def actualizar_pedido(request, pk):
    pedido = get_object_or_404(Pedido, pk=pk)
    if request.method == 'POST':
        form = PedidoForm(request.POST, instance=pedido)
        if form.is_valid():
            form.save()
            return redirect('listar_pedidos')
    else:
        form = PedidoForm(instance=pedido)
    return render(request, 'pedidos/actualizar_pedido.html', {'form': form, 'pedido': pedido})


def eliminar_pedido(request, pk):
    pedido = get_object_or_404(Pedido, pk=pk)
    pedido.delete()
    return redirect('listar_pedidos')
