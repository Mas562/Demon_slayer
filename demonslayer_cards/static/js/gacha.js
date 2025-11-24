document.addEventListener('DOMContentLoaded', () => {
    const strip = document.getElementById('roulette-strip');
    const rollBtn = document.getElementById('roll-btn');
    const modal = document.getElementById('result-modal');
    const closeModal = document.getElementById('close-modal');

    const CARD_WIDTH = 200; // Ширина карты в пикселях

    // Функция для получения CSRF токена
    function getCookie(name) {
        let cookieValue = null;
        if (document.cookie && document.cookie !== '') {
            const cookies = document.cookie.split(';');
            for (let i = 0; i < cookies.length; i++) {
                const cookie = cookies[i].trim();
                if (cookie.substring(0, name.length + 1) === (name + '=')) {
                    cookieValue = decodeURIComponent(cookie.substring(name.length + 1));
                    break;
                }
            }
        }
        return cookieValue;
    }

    rollBtn.addEventListener('click', async () => {
        rollBtn.disabled = true;

        // 1. Запрос к серверу за результатом
        const response = await fetch('/gacha/api/roll/', {
            method: 'POST',
            headers: {
                'X-CSRFToken': getCookie('csrftoken')
            }
        });
        const result = await response.json();

        if (result.error) {
            alert('Ошибка: ' + result.error);
            rollBtn.disabled = false;
            return;
        }

        // 2. Генерация ленты (CS:GO стиль)
        // Создаем массив: 50 рандомных карт + 1 Победитель + 10 рандомных карт
        let cardsForRoll = [];
        for (let i = 0; i < 50; i++) {
            cardsForRoll.push(ALL_CARDS[Math.floor(Math.random() * ALL_CARDS.length)]);
        }
        cardsForRoll.push(result); // Победитель на 51 позиции (индекс 50)
        for (let i = 0; i < 10; i++) {
            cardsForRoll.push(ALL_CARDS[Math.floor(Math.random() * ALL_CARDS.length)]);
        }

        // 3. Отрисовка ленты
        strip.innerHTML = '';
        strip.style.transition = 'none';
        strip.style.transform = 'translateX(0px)';

        cardsForRoll.forEach(card => {
            const div = document.createElement('div');
            div.className = 'roulette-card';
            // Важно: тут используется url изображения. Если его нет, будет битая картинка
            div.innerHTML = `<img src="${card.image || '/static/images/placeholder.png'}" style="border: 2px solid ${getColorByRarity(card.rarity)}">`;
            strip.appendChild(div);
        });

        // 4. Анимация
        // Нужно сдвинуть ленту так, чтобы 51-я карта встала по центру
        // Центр экрана рулетки (ширина окна / 2) - (ширина карты / 2)
        const windowCenter = strip.parentElement.offsetWidth / 2;
        const targetIndex = 50;
        // Добавляем небольшой рандомный оффсет внутри карты, чтобы не останавливалось всегда идеально по центру
        const randomOffset = Math.floor(Math.random() * (CARD_WIDTH - 20)) + 10;

        const position = (targetIndex * CARD_WIDTH) - windowCenter + (CARD_WIDTH / 2);

        // Небольшая задержка перед стартом анимации
        setTimeout(() => {
            strip.style.transition = 'transform 4s cubic-bezier(0.1, 1, 0.1, 1)'; // Эффект замедления
            strip.style.transform = `translateX(-${position}px)`;
        }, 100);

        // 5. Показ результата
        setTimeout(() => {
            showResultModal(result);
            rollBtn.disabled = false;
        }, 4500); // Чуть больше времени анимации
    });

    function getColorByRarity(rarity) {
        if (rarity === 'ULTRA_RARE') return 'gold';
        if (rarity === 'RARE') return 'blue';
        return 'gray';
    }

    function showResultModal(card) {
        document.getElementById('res-title').innerText = card.name;
        document.getElementById('res-img').src = card.image;
        document.getElementById('res-desc').innerText = card.description;

        const glow = document.getElementById('res-glow');
        glow.className = 'glow-container ' + 'rarity-' + card.rarity;

        modal.classList.remove('hidden');
    }

    closeModal.addEventListener('click', () => {
        modal.classList.add('hidden');
    });
});