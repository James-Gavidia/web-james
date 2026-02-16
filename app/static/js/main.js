document.addEventListener('DOMContentLoaded', function() {
    
    // --- BUSCADOR EN TIEMPO REAL ---
    const searchInput = document.getElementById('searchOpo');
    
    if(searchInput) {
        searchInput.addEventListener('keyup', function(e) {
            const term = e.target.value.toLowerCase();
            const cards = document.querySelectorAll('.oposicion-card'); // Buscamos las tarjetas
            
            cards.forEach(card => {
                const title = card.querySelector('.card-title').textContent.toLowerCase();
                const body = card.querySelector('.card-body').textContent.toLowerCase();
                
                // Si el título o el texto coincide, mostramos. Si no, ocultamos.
                if(title.includes(term) || body.includes(term)) {
                    card.parentElement.style.display = 'block'; // Mostramos la columna padre
                } else {
                    card.parentElement.style.display = 'none'; // Ocultamos
                }
            });
        });
    }

    // --- CERRAR ALERTAS AUTOMÁTICAMENTE ---
    // Las notificaciones desaparecen solas a los 4 segundos
    setTimeout(function() {
        let alerts = document.querySelectorAll('.alert');
        alerts.forEach(alert => {
            let bsAlert = new bootstrap.Alert(alert);
            bsAlert.close();
        });
    }, 4000);
});