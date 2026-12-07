from django.shortcuts import render, get_object_or_404, redirect
from .forms import ReservaForm
from .models import Comic, Editorial, Reserva
from django.contrib import messages
from .forms import ReservaForm, RegistroForm 
from django.contrib.auth.views import redirect_to_login
from django.contrib.auth.decorators import login_required



def catalogo(request):
    comics = Comic.objects.filter(disponible=True).select_related('editorial')
    q = request.GET.get('q', '').strip()
    editorial_id = request.GET.get('editorial', '')

    if q:
        comics = comics.filter(titulo__icontains=q)
    if editorial_id:
        comics = comics.filter(editorial_id=editorial_id)

    return render(request, 'catalogo/catalogo.html', {
        'comics': comics,
        'editoriales': Editorial.objects.all(),
        'q': q,
        'editorial_id': editorial_id,
    })
    
def detalle(request, pk):
    comic = get_object_or_404(Comic, pk=pk, disponible=True)
    if request.method == 'POST' and not request.user.is_authenticated:
        return redirect_to_login(request.get_full_path())
    usuario = request.user if request.user.is_authenticated else None
    if request.method == 'POST' and comic.stock > 0:
        form = ReservaForm(request.POST, comic=comic, usuario=usuario)
        if form.is_valid():
            reserva = form.save()
            return redirect('comprobante', codigo=reserva.codigo)
    else:
        form = ReservaForm(comic=comic, usuario=usuario)
    return render(request, 'catalogo/detalle.html', {'comic': comic, 'form': form})

def comprobante(request, codigo):
    reserva = get_object_or_404(Reserva, codigo=codigo)
    return render(request, 'catalogo/comprobante.html', {'reserva': reserva})


def registro(request):
    if request.method == 'POST':
        form = RegistroForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Cuenta creada. Ya puedes iniciar sesión.')
            return redirect('login')
    else:
        form = RegistroForm()
    return render(request, 'catalogo/registro.html', {'form': form})

@login_required
def comprobante(request, codigo):
    reserva = get_object_or_404(Reserva, codigo=codigo, usuario=request.user)
    return render(request, 'catalogo/comprobante.html', {'reserva': reserva})

@login_required
def mis_reservas(request):
    reservas = Reserva.objects.filter(usuario=request.user).select_related('comic').order_by('-fecha')
    return render(request, 'catalogo/mis_reservas.html', {'reservas': reservas})
