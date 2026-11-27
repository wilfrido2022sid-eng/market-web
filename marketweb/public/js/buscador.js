document.addEventListener('DOMContentLoaded', function () {
    const inputBuscar = document.getElementById('inputBuscar');
    const formBuscador = document.getElementById('formBuscador');
    let temporizador;

    if (inputBuscar && formBuscador) {
        // Mantiene el cursor al final del texto tras la recarga
        const val = inputBuscar.value;
        inputBuscar.focus();
        inputBuscar.setSelectionRange(val.length, val.length);

        // Captura cada tecla
        inputBuscar.addEventListener('input', function () {
            clearTimeout(temporizador);
            // Espera 350ms antes de enviar
            temporizador = setTimeout(() => {
                formBuscador.submit();
            }, 350);
        });
    }
});