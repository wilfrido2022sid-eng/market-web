document.addEventListener('DOMContentLoaded', function () {
    const checkoutForm = document.getElementById('checkoutForm');
    if (!checkoutForm) return;

    // 1. Mostrar/ocultar detalles de método de pago al seleccionar un radio button
    const paymentRadios = document.querySelectorAll('.payment-radio');
    
    paymentRadios.forEach(radio => {
        radio.addEventListener('change', function () {
            // Ocultar todos los paneles de detalles y quitar resaltado
            document.querySelectorAll('.payment-details').forEach(panel => {
                panel.classList.add('d-none');
            });
            document.querySelectorAll('.payment-card').forEach(card => {
                card.classList.remove('border-primary', 'bg-light');
            });

            // Resaltar la tarjeta seleccionada
            const parentCard = this.closest('.payment-card');
            if (parentCard) {
                parentCard.classList.add('border-primary');
                const activeDetail = parentCard.querySelector('.payment-details');
                if (activeDetail) {
                    activeDetail.classList.remove('d-none');
                }
            }

            // Ocultar mensaje de error de selección de método de pago
            const fpErrorGroup = document.getElementById('fpErrorGroup');
            if (fpErrorGroup) fpErrorGroup.classList.remove('has-error');
        });
    });

    // 2. Validación completa al enviar el formulario
    checkoutForm.addEventListener('submit', function (e) {
        let hasError = false;

        // Validar campos de datos del cliente
        const requiredFields = ['nombre', 'apellido', 'identificacion', 'celular', 'direccion'];
        requiredFields.forEach(function (fieldId) {
            const input = document.getElementById(fieldId);
            if (!input) return;
            const parent = input.closest('.form-group-checkout');

            if (!input.value.trim()) {
                if (parent) parent.classList.add('has-error');
                hasError = true;
            } else {
                if (parent) parent.classList.remove('has-error');
            }
        });

        // Validar selección de método de pago
        const selectedPayment = document.querySelector('input[name="forma_pago"]:checked');
        const fpErrorGroup = document.getElementById('fpErrorGroup');

        if (!selectedPayment) {
            if (fpErrorGroup) fpErrorGroup.classList.add('has-error');
            hasError = true;
        } else {
            if (fpErrorGroup) fpErrorGroup.classList.remove('has-error');

            // Validar campos de tarjeta de crédito si el panel está desplegado
            const cardPanel = document.getElementById('details_card');
            if (cardPanel && !cardPanel.classList.contains('d-none')) {
                const cardFields = ['card_number', 'card_exp', 'card_cvv', 'card_holder'];
                cardFields.forEach(fieldId => {
                    const input = document.getElementById(fieldId);
                    if (!input) return;
                    const parent = input.closest('.form-group-checkout');

                    if (!input.value.trim()) {
                        if (parent) parent.classList.add('has-error');
                        hasError = true;
                    } else {
                        if (parent) parent.classList.remove('has-error');
                    }
                });
            }
        }

        // Si hay un error, frena el envío y desplaza la pantalla al primer error
        if (hasError) {
            e.preventDefault();
            const firstError = document.querySelector('.has-error');
            if (firstError) {
                firstError.scrollIntoView({ behavior: 'smooth', block: 'center' });
            }
        }
    });

    // 3. Quitar alerta roja en tiempo real cuando el usuario escribe
    document.querySelectorAll('.checkout-input').forEach(input => {
        input.addEventListener('input', function () {
            if (this.value.trim()) {
                const parent = this.closest('.form-group-checkout');
                if (parent) parent.classList.remove('has-error');
            }
        });
    });
});