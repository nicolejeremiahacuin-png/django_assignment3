document.addEventListener('DOMContentLoaded', function() {
    const btn = document.querySelector('.toggle-button');
    const truncated = document.querySelector('.truncated-text');
    const full = document.querySelector('.full-text');
    if (btn && truncated && full) {
        btn.addEventListener('click', function() {
            if (full.style.display === 'none') {
                full.style.display = 'block';
                truncated.style.display = 'none';
                btn.textContent = 'Read less';
            } else {
                full.style.display = 'none';
                truncated.style.display = 'block';
                btn.textContent = 'Read more';
            }
        });
    }
});