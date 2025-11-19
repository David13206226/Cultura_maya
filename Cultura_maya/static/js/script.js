// Script principal
document.addEventListener('DOMContentLoaded', function() {
    console.log('DOM cargado - Cultura Maya');
    
    // Animar cards al hacer scroll
    const cards = document.querySelectorAll('.articulo-card, .periodo-card, .idioma-card, .estructura-card, .deidad-card, .mito-card, .ritual-card');
    
    const observer = new IntersectionObserver((entries) => {
        entries.forEach(entry => {
            if (entry.isIntersecting) {
                entry.target.style.opacity = '1';
                entry.target.style.transform = 'translateY(0)';
            }
        });
    }, {
        threshold: 0.1
    });
    
    cards.forEach(card => {
        card.style.opacity = '0';
        card.style.transform = 'translateY(20px)';
        card.style.transition = 'opacity 0.5s ease, transform 0.5s ease';
        observer.observe(card);
    });
    
    // Smooth scroll para los links
    document.querySelectorAll('a[href^="#"]').forEach(anchor => {
        anchor.addEventListener('click', function (e) {
            e.preventDefault();
            const target = document.querySelector(this.getAttribute('href'));
            if (target) {
                target.scrollIntoView({
                    behavior: 'smooth'
                });
            }
        });
    });
});

// Función para filtrar contenido
function filterByCategory(category) {
    const items = document.querySelectorAll('.item');
    items.forEach(item => {
        if (item.dataset.category === category || category === 'all') {
            item.style.display = 'block';
        } else {
            item.style.display = 'none';
        }
    });
}

// Función para búsqueda local
function searchContent(query) {
    const items = document.querySelectorAll('.item');
    const lowerQuery = query.toLowerCase();
    
    items.forEach(item => {
        const text = item.textContent.toLowerCase();
        if (text.includes(lowerQuery)) {
            item.style.display = 'block';
        } else {
            item.style.display = 'none';
        }
    });
}
