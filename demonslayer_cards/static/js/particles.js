document.addEventListener('DOMContentLoaded', () => {
    const container = document.getElementById('particles');
    const particleCount = 30; // Количество частиц

    for (let i = 0; i < particleCount; i++) {
        createParticle(container);
    }
});

function createParticle(container) {
    const particle = document.createElement('div');
    particle.classList.add('particle');

    // Рандомный размер
    const size = Math.random() * 5 + 2 + 'px';
    particle.style.width = size;
    particle.style.height = size;

    // Рандомная позиция по горизонтали
    particle.style.left = Math.random() * 100 + 'vw';

    // Рандомная длительность анимации
    const duration = Math.random() * 5 + 5 + 's';
    particle.style.animationDuration = duration;

    // Рандомная задержка
    particle.style.animationDelay = '-' + Math.random() * 5 + 's';

    // Цвет (немного варьируем между белым и золотым/красным)
    const colors = ['rgba(255,255,255,0.3)', 'rgba(231, 76, 60, 0.4)', 'rgba(241, 196, 15, 0.3)'];
    particle.style.backgroundColor = colors[Math.floor(Math.random() * colors.length)];

    container.appendChild(particle);

    // Удаляем и создаем заново, когда анимация кончится (хотя у нас infinite, это для ресайза полезно)
    particle.addEventListener('animationiteration', () => {
        particle.style.left = Math.random() * 100 + 'vw';
    });
}