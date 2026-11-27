document.addEventListener('DOMContentLoaded', () => {
    document.addEventListener('click', (e) => {
        const boton = e.target.closest('.btn-eliminar');
        if (!boton) return;

        e.preventDefault();
        const id = boton.dataset.id;
        const nombre = boton.dataset.nombre;
        const form = document.getElementById(`form-eliminar-${id}`);

        Swal.fire({
            title: '¿Estás seguro?',
            text: `¿Deseas eliminar a ${nombre}?`,
            icon: 'warning',
            draggable: true,
            showCancelButton: true,
            confirmButtonColor: '#dc3545',
            cancelButtonColor: '#6c757d',
            confirmButtonText: 'Sí, eliminar',
            cancelButtonText: 'Cancelar'
        }).then((result) => {
            if (result.isConfirmed && form) {
                form.submit();
            }
        });
    });
});