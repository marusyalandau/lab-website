document.addEventListener('DOMContentLoaded', () => {
  document.querySelectorAll('.card-gallery').forEach(gallery => {
    const mainImage = gallery.querySelector('.gallery-main-image');
    const thumbnails = gallery.querySelectorAll('.gallery-thumbnail');
    const prevBtn = gallery.querySelector('.gallery-prev');
    const nextBtn = gallery.querySelector('.gallery-next');

    let currentIndex = 0;

    function showImage(index) {
      if (!thumbnails[index]) return;

      mainImage.src = thumbnails[index].src;

      thumbnails.forEach(t => t.classList.remove('active'));
      thumbnails[index].classList.add('active');

      currentIndex = index;
    }

    thumbnails.forEach((thumb, index) => {
      thumb.addEventListener('click', () => showImage(index));
    });

    if (prevBtn) {
      prevBtn.addEventListener('click', () => {
        showImage((currentIndex - 1 + thumbnails.length) % thumbnails.length);
      });
    }

    if (nextBtn) {
      nextBtn.addEventListener('click', () => {
        showImage((currentIndex + 1) % thumbnails.length);
      });
    }
  });
});
