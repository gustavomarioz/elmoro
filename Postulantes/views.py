from django.shortcuts import render, redirect
from django.contrib import messages
from Postulantes.models import Postulante, Entrevista
from Postulantes.forms import PostulanteForm, EntrevistaForm

# Create your views here.


def postulantecrud(request):

    postulantescrud = Postulante.objects.all()
    return render(
        request,
        "postulantecrud.html",
        {"postulantescrud": postulantescrud},
    )


def crearpostulante(request):

    if request.method == "POST":
        postulante_form = PostulanteForm(request.POST, request.FILES)
        if postulante_form.is_valid():
            postulante_form.save()
            return redirect("/Postulantes/Crud/CrearPostulante/")
        else:
            messages.error(request, "Error en el ingreso de datos")
            return redirect("/Postulantes/Crud/CrearPostulante/")
    else:
        postulante_form = PostulanteForm()
    return render(request, "crearpostulante.html", {"form": postulante_form})


def editarpostulante(request, id):

    try:
        postulante = Postulante.objects.get(idpostulante=id)
    except Postulante.DoesNotExist:
        messages.error(request, "No existe el Postulante a editar")
        return redirect("/Postulantes/Crud/")

    if request.method == "POST":
        postulante_form = PostulanteForm(
            request.POST,
            request.FILES,
            instance=postulante
        )
        if postulante_form.is_valid():
            postulante_form.save()
            return redirect("/Postulantes/Crud/")
    else:
        postulante_form = PostulanteForm(instance=postulante)

    return render(request, "editarpostulante.html", {"form": postulante_form})


def eliminarpostulante(request, id):

    postulante = Postulante.objects.get(idpostulante=id)
    postulante.delete()
    return redirect("/Postulantes/Crud")


def entrevistasxpostulante(request, id):

    postulante = Postulante.objects.get(idpostulante=id)
    entrevistas = Entrevista.objects.filter(idpostulante_id=id)
    return render(
        request,
        "entrevistasxpostulante.html",
        {"entrevistas": entrevistas, "postulante": postulante}
    )


def crearentrevista(request, id):

    postulante = Postulante.objects.get(idpostulante=id)

    if request.method == "POST":
        valor = request.POST.get("accion")
        entrevista_form = EntrevistaForm(request.POST)
        if entrevista_form.is_valid():
            instancia = entrevista_form.save(commit=False)
            instancia.idpostulante_id = valor
            instancia.save()
            return redirect("EntrevistasXPostulante", postulante.idpostulante)
        else:
            messages.error(request, "Error en el ingreso de datos")
            return redirect("CrearEntrevista", postulante.idpostulante)
    else:
        entrevista_form = EntrevistaForm()
    return render(
        request,
        "crearentrevista.html",
        {"form": entrevista_form, "postulante": postulante}
    )


def editarentrevista(request, idp, ide):

    postulante = Postulante.objects.get(idpostulante=idp)

    try:
        entrevista = Entrevista.objects.get(identrevista=ide)
    except Entrevista.DoesNotExist:
        messages.error(request, "No existe la Engtrevista a editar")
        return redirect("EntrevistasXPostulante", postulante.idpostulante)

    if request.method == "POST":
        valor = request.POST.get("accion")
        entrevista_form = EntrevistaForm(request.POST, instance=entrevista)
        if entrevista_form.is_valid():
            instancia = entrevista_form.save(commit=False)
            instancia.idpostulante_id = valor
            instancia.save()
            return redirect("EntrevistasXPostulante", postulante.idpostulante)
        else:
            messages.error(request, "Error en el ingreso de datos")
            return redirect(
                "EditarEntrevista",
                entrevista.identrevista,
                postulante.idpostulante
            )
    else:
        entrevista_form = EntrevistaForm(instance=entrevista)
    return render(
        request,
        "editarentrevista.html",
        {"form": entrevista_form, "postulante": postulante}
    )


def eliminarentrevista(request, ide, idp):

    entrevista = Entrevista.objects.get(identrevista=ide)
    entrevista.delete()
    return redirect("EntrevistasXPostulante", idp)


def listarpostulante(request):

    # postulantes = Postulante.objects.all()
    postulantes = Postulante.objects.prefetch_related("entrevista_set").all()
    return render(
        request,
        "listapostulante.html",
        {"postulantes": postulantes}
    )


def cv(request, idpostulante):

    cv = Postulante.objects.get(idpostulante=idpostulante)
    return render(request, "cv.html", {"cv": cv})


def listaentrevistas(request, idp, apynom):

    nombre = apynom
    entrevistas = Entrevista.objects.filter(idpostulante_id=idp)
    return render(
        request,
        "listaentrevistas.html",
        {"entrevistas": entrevistas, "nombre": nombre}
    )
