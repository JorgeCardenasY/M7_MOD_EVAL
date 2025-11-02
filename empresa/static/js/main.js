document.addEventListener('DOMContentLoaded', function() {
    const toggleButton = document.getElementById('toggle-colors');
    
    if (toggleButton) {
        toggleButton.addEventListener('click', function() {
            const body = document.body;
            const isDarkMode = body.classList.toggle('dark-theme');

            if (isDarkMode) {
                // Modo 2: Dark mode
                body.style.backgroundColor = '#333333'; // Dark grey
                body.style.color = '#ffffff'; // Texto blanco
                
                // Cambiar bordes a blanco
                document.querySelectorAll('.border-black').forEach(function(element) {
                    element.classList.remove('border-black');
                    element.classList.add('border-white');
                });
                
                // Cambiar texto a blanco
                document.querySelectorAll('.text-black, .text-gray-600').forEach(function(element) {
                    element.classList.remove('text-black', 'text-gray-600');
                    element.classList.add('text-white');
                });
                
                // Cambiar botones - fondo gris oscuro con borde blanco
                document.querySelectorAll('.bg-white').forEach(function(element) {
                    element.classList.remove('bg-white', 'hover:bg-gray-100');
                    element.classList.add('bg-gray-700', 'hover:bg-gray-600');
                });
                
                // Cambiar enlaces
                document.querySelectorAll('a').forEach(function(element) {
                    element.classList.remove('hover:underline');
                    element.classList.add('hover:text-gray-300');
                });
                
                // Invertir colores de la imagen
                const footerImage = document.querySelector('footer img');
                if (footerImage) {
                    footerImage.style.filter = 'invert(1)';
                }
                
            } else {
                // Modo 1: Light mode (por defecto)
                body.style.backgroundColor = '#ffffff'; // Fondo blanco
                body.style.color = '#000000'; // Texto negro
                
                // Restaurar bordes a negro
                document.querySelectorAll('.border-white').forEach(function(element) {
                    element.classList.remove('border-white');
                    element.classList.add('border-black');
                });
                
                // Restaurar texto a negro/gris
                document.querySelectorAll('.text-white').forEach(function(element) {
                    element.classList.remove('text-white');
                    // Restaurar colores originales
                    if (element.classList.contains('text-gray-600')) {
                        element.classList.add('text-gray-600');
                    } else {
                        element.classList.add('text-black');
                    }
                });
                
                // Restaurar botones - fondo blanco con borde negro
                document.querySelectorAll('.bg-gray-700, .bg-gray-600').forEach(function(element) {
                    element.classList.remove('bg-gray-700', 'bg-gray-600', 'hover:bg-gray-600');
                    element.classList.add('bg-white', 'hover:bg-gray-100');
                });
                
                // Restaurar enlaces
                document.querySelectorAll('a').forEach(function(element) {
                    element.classList.remove('hover:text-gray-300');
                    element.classList.add('hover:underline');
                });
                
                // Restaurar colores de la imagen
                const footerImage = document.querySelector('footer img');
                if (footerImage) {
                    footerImage.style.filter = 'invert(0)';
                }
            }
        });
    }
});
