(function () {

    const btnEliminacion = document.querySelectorAll(".btnEliminacion");
    var ruta = window.location.pathname;
    var mensaje;
    if (ruta.substring(0, ruta.lastIndexOf('/')) == "/Repartos/Crud") {
        mensaje = "el Reparto"
    }
    else if (ruta.substring(0, ruta.lastIndexOf('/')) == "/Cobranzas/Crud") {
        mensaje = "la Cobranza"
    }
    else if (ruta.substring(0, ruta.lastIndexOf('/')) == "/Aportes/Crud") {
        mensaje = "el Aporte"
    }
    else if (ruta.substring(0, ruta.lastIndexOf('/')) == "/Gas/Crud") {
        mensaje = "el Consumo de Gas"
    }
    else if (ruta.substring(0, ruta.lastIndexOf('/')) == "/Electricidad/Crud") {
        mensaje = "el Consumo de Electricidad"
    }
    else if (ruta.substring(0, ruta.lastIndexOf('/')) == "/Postulantes/Crud") {
        mensaje = "el Postulante"
    }
    else if (ruta.substring(0, ruta.lastIndexOf('/')) == "/Postulantes/Crud/EntrevistasXPostulante") {
        mensaje = "la Entrevista"
    }

    btnEliminacion.forEach(btn => {
        btn.addEventListener("click", (e) => {
            const confirmacion = confirm("¿Realmente desea eliminar " + mensaje + " ?");
            if (!confirmacion) {
                e.preventDefault();
            }
        });
    });

})();
