from django.contrib import messages
from django.contrib.auth import get_user_model
from django.contrib.auth.decorators import login_required
from django.core.exceptions import PermissionDenied
from django.db import transaction
from django.shortcuts import redirect, render
from django.views.decorators.http import require_POST

from .models_directiva import HistorialDirectiva


Usuario = get_user_model()

# IMPORTANTE: confirma estos valores en el modelo Resident de SUT.
ROL_ADMIN = "ADMIN"
ROL_DIRECTIVA = "DIRECTIVA"
ROL_RESIDENTE = "RESIDENTE"

ROLES_GESTIONABLES = {
    ROL_ADMIN,
    ROL_DIRECTIVA,
    ROL_RESIDENTE,
}


def puede_gestionar_directiva(usuario):
    return (
        usuario.is_authenticated
        and usuario.is_active
        and (
            usuario.is_superuser
            or getattr(usuario, "role", None) == ROL_ADMIN
        )
    )


@login_required
def gestionar_directiva(request):
    if not puede_gestionar_directiva(request.user):
        raise PermissionDenied(
            "No tienes permiso para gestionar la directiva."
        )

    busqueda = request.GET.get("q", "").strip()

    usuarios = Usuario.objects.filter(
        is_active=True,
    ).order_by("pk")

    if busqueda:
        # El campo de acceso puede ser 'rut' u otro campo
        # definido como USERNAME_FIELD en el modelo de SUT.
        campo_login = Usuario.USERNAME_FIELD
        usuarios = usuarios.filter(
            **{f"{campo_login}__icontains": busqueda}
        )

    historial = HistorialDirectiva.objects.select_related(
        "usuario",
        "realizado_por",
    )[:50]

    return render(
        request,
        "portal/gestionar_directiva.html",
        {
            "usuarios": usuarios,
            "historial": historial,
            "busqueda": busqueda,
            "roles": [
                (ROL_ADMIN, "Administrador"),
                (ROL_DIRECTIVA, "Directiva"),
                (ROL_RESIDENTE, "Residente"),
            ],
        },
    )


@login_required
@require_POST
def cambiar_rol_directiva(request):
    nuevo_rol = request.POST.get("rol", "").strip()
    motivo = request.POST.get("motivo", "").strip()
    usuario_id = request.POST.get("usuario_id", "").strip()

    if not motivo:
        messages.error(
            request,
            "Debes indicar el motivo del cambio de cargo."
        )
        return redirect("portal:gestionar_directiva")

    if nuevo_rol not in ROLES_GESTIONABLES:
        messages.error(request, "El rol solicitado no es válido.")
        return redirect("portal:gestionar_directiva")

    if not usuario_id.isdigit():
        messages.error(request, "Usuario no válido.")
        return redirect("portal:gestionar_directiva")

    with transaction.atomic():
        # Revalidamos los permisos en cada solicitud POST.
        actor = (
            Usuario.objects.select_for_update()
            .filter(pk=request.user.pk)
            .first()
        )

        if actor is None or not puede_gestionar_directiva(actor):
            raise PermissionDenied(
                "Ya no tienes permisos para realizar esta acción."
            )

        usuario = (
            Usuario.objects.select_for_update()
            .filter(pk=int(usuario_id))
            .first()
        )

        if usuario is None:
            messages.error(request, "El usuario no existe.")
            return redirect("portal:gestionar_directiva")

        if usuario.pk == actor.pk:
            messages.error(
                request,
                "No puedes modificar tu propio cargo."
            )
            return redirect("portal:gestionar_directiva")

        if usuario.is_superuser:
            messages.error(
                request,
                "Los superusuarios no se modifican desde este panel."
            )
            return redirect("portal:gestionar_directiva")

        if not usuario.is_active:
            messages.error(
                request,
                "No puedes asignar cargos a cuentas inactivas."
            )
            return redirect("portal:gestionar_directiva")

        rol_anterior = usuario.role

        if rol_anterior == nuevo_rol:
            messages.info(
                request,
                "El usuario ya tiene ese cargo."
            )
            return redirect("portal:gestionar_directiva")

        # En PostgreSQL las filas bloqueadas impiden que dos
        # revocaciones simultáneas retiren al último ADMIN.
        admins = list(
            Usuario.objects.select_for_update()
            .filter(role=ROL_ADMIN, is_active=True)
            .order_by("pk")
            .values_list("pk", flat=True)
        )

        if (
            rol_anterior == ROL_ADMIN
            and nuevo_rol != ROL_ADMIN
            and len(admins) <= 1
        ):
            messages.error(
                request,
                "No puedes revocar al último administrador activo."
            )
            return redirect("portal:gestionar_directiva")

        usuario.role = nuevo_rol
        usuario.save(update_fields=["role"])

        if nuevo_rol == ROL_RESIDENTE:
            accion = HistorialDirectiva.Accion.REVOCACION
        elif rol_anterior == ROL_RESIDENTE:
            accion = HistorialDirectiva.Accion.NOMBRAMIENTO
        else:
            accion = HistorialDirectiva.Accion.CAMBIO

        HistorialDirectiva.objects.create(
            usuario=usuario,
            realizado_por=actor,
            accion=accion,
            rol_anterior=rol_anterior,
            rol_nuevo=nuevo_rol,
            motivo=motivo,
        )

    messages.success(
        request,
        "El cargo fue actualizado y registrado en el historial."
    )
    return redirect("portal:gestionar_directiva")
