var swiper = new Swiper(".mySwiper", {
    spaceBetween: 10,
    slidesPerView: 'auto',
    loop: true,
    loopAdditionalSlides: 1,
    watchSlidesProgress: true,
    autoplay: {
        delay: 2000,
        pauseOnMouseEnter: true,
    },
    navigation: {
        nextEl: ".swiper-button-next",
        prevEl: ".swiper-button-prev",
    },
});

document.querySelectorAll('.index-video').forEach(element => {
    element.addEventListener('click', () => {
        swiper.autoplay.stop();
        let url = element.dataset && element.dataset.url;
        if (!url) return;
        // try to extract YouTube id, fallback to raw value
        let vid = (url.includes('v=')) ? (url.split('v=')[1]) : url;
        const modalContent = document.querySelector('#modalForVideo .modal-content');
        if (!modalContent) return;
        modalContent.innerHTML = `<iframe src="https://www.youtube.com/embed/${vid}?autoplay=1" title="YouTube video player" frameborder="0" allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture; web-share" allowfullscreen></iframe>`;
    });
});

const modalForVideo = document.querySelector('#modalForVideo');
if (modalForVideo) {
    modalForVideo.addEventListener('hide.bs.modal', () => {
        const modalContent = document.querySelector('#modalForVideo .modal-content');
        if (modalContent) modalContent.innerHTML = '';
        if (swiper && swiper.autoplay) swiper.autoplay.start();
    });
}

window.addEventListener('load', () => {
    let index_about = document.querySelector('.index-about-background');
    if (!index_about) return;
    let bgimg = index_about.dataset && index_about.dataset.bgimg;
    if (!bgimg) return;
    document.getElementsByClassName('index-about-background')[0].style.backgroundImage = `url(${location.origin + bgimg})`;
});
