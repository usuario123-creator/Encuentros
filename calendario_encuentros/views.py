from django.shortcuts import render, redirect, get_object_or_404
from django.http import JsonResponse
from .models import Encuentro, Rama, Equipo, Categoria
from .forms import EncuentroForm
from email.message import EmailMessage
import smtplib

# Vista para filtrar equipos por rama y categoría
def cargar_equipos(request):
    rama_id = request.GET.get('id_rama')
    categoria_id = request.GET.get('id_categoria')

    filtros = {}
    if rama_id:
        filtros['rama_id'] = rama_id
    if categoria_id:
        filtros['categoria_id'] = categoria_id

    equipos = list(Equipo.objects.filter(**filtros).values('id', 'nombre'))
    return JsonResponse(equipos, safe=False)

# Vista principal del calendario
def calendario(request):
    ramas = Rama.objects.all()
    categorias = Categoria.objects.all()
    rama_id = request.GET.get('rama')
    categoria_id = request.GET.get('categoria')

    jornadas = list(
        Encuentro.objects.values_list('jornada', flat=True).distinct().order_by('jornada')
    )

    if not jornadas:
        return render(request, 'calendario.html', {
            'partidos': [],
            'jornadas': [],
            'jornada_seleccionada': None,
            'mostrar_mensaje': True,
            'ramas': ramas,
            'categorias': categorias,
            'rama_seleccionada': rama_id,
            'categoria_seleccionada': categoria_id,
            'equipos_filtrados': [],
        })

    jornada_seleccionada = request.GET.get('jornada') or jornadas[0]

    partidos = Encuentro.objects.filter(jornada=jornada_seleccionada).order_by('hora')

    if rama_id:
        partidos = partidos.filter(id_rama=rama_id)
    if categoria_id:
        partidos = partidos.filter(categoria_id=categoria_id)

    equipos_filtrados = Equipo.objects.all()
    if rama_id:
        equipos_filtrados = equipos_filtrados.filter(rama_id=rama_id)
    if categoria_id:
        equipos_filtrados = equipos_filtrados.filter(categoria_id=categoria_id)

    return render(request, 'calendario.html', {
        'partidos': partidos,
        'jornadas': jornadas,
        'jornada_seleccionada': jornada_seleccionada,
        'mostrar_mensaje': False,
        'ramas': ramas,
        'categorias': categorias,
        'rama_seleccionada': rama_id,
        'categoria_seleccionada': categoria_id,
        'equipos_filtrados': equipos_filtrados,
    })

# Vista para agregar encuentro
def agregar_encuentro(request):
    if request.method == 'POST':
        form = EncuentroForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('calendario')
    else:
        form = EncuentroForm()

    ramas = Rama.objects.all()
    categorias = Categoria.objects.all()

    return render(request, 'agregar_encuentro.html', {
        'form': form,
        'ramas': ramas,
        'categorias': categorias,
    })

# Detalles, editar y eliminar encuentros
def detalles_encuentro(request, id_encuentro):
    encuentro = get_object_or_404(Encuentro, id_encuentro=id_encuentro)
    return render(request, "detalles_encuentro.html", {"encuentro": encuentro})

def editar_encuentro(request, id_encuentro):
    encuentro = get_object_or_404(Encuentro, id_encuentro=id_encuentro)
    if request.method == "POST":
        form = EncuentroForm(request.POST, instance=encuentro)
        if form.is_valid():
            form.save()
            return redirect("detalles_encuentro", id_encuentro=encuentro.id_encuentro)
    else:
        form = EncuentroForm(instance=encuentro)
    return render(request, "editar_encuentro.html", {"form": form, "encuentro": encuentro})

def eliminar_encuentro(request, id_encuentro):
    encuentro = get_object_or_404(Encuentro, id_encuentro=id_encuentro)
    encuentro.delete()
    return redirect("calendario")




######## mensajes ########

def notificar_encuentro(request):
    if request.method == 'GET':
        return render(request, 'contact.html')
    else:
        try:
            remitente = "programadores303@gmail.com"
            destinatarios = request.POST['emails'].split(',')
            # destinatario = request.POST['email']  # correo 
            password_app = "vmtujjfepajxyrem"

            # MENSAJE DE NOTIFICACIÓN
            mensaje = """
Saludos.

Se han realizado actualizaciones en el calendario de encuentros deportivos.

Por favor, ingrese al sistema para consultar los detalles del encuentro programado.

Atentamente,
IMCUFIDE, Villa del Carbón
            """

            email = EmailMessage()
            email["From"] = remitente
            # email["To"] = destinatario
            email["To"] = ", ".join(destinatarios)
            email["Subject"] = "Actualizaciones realizadas"
            email.set_content(mensaje)

            # ENVIAR CORREO
            smtp = smtplib.SMTP("smtp.gmail.com", 587)
            smtp.starttls()
            smtp.login(remitente, password_app)
            # smtp.sendmail(remitente, destinatario, email.as_string())
            smtp.sendmail(remitente, destinatarios, email.as_string())
            smtp.quit()

            return redirect('calendario')

        except Exception as e:
            return render(request, 'contact.html', {
                'error': f'Error al enviar correo: {str(e)}'
            })