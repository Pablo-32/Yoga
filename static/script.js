const nextBtn = document.querySelector('.next-btn');
const prevBtn = document.querySelector('.prev-btn');
const slides = document.querySelectorAll('.slide');
const numberOfSlides = slides.length;
let slideNumber = 0;

//SLIDER NEXT BOTON

nextBtn.onclick = () =>{
    slides.forEach((slide)=> {
        slide.classList.remove('activate');
    });
    
    slideNumber++;

    if(slideNumber >(numberOfSlides -1)){
        slideNumber = 0;
    }

    slides[slideNumber].classList.add('activate');
}

//SLIDER PREV BOTON

prevbtn.onclick = () =>{
    slides.forEach((slide)=> {
        slide.classList.remove('activate');
    });
    
    slideNumber--;

    if(slideNumber < 0) {
        slideNumber = numberOfSlides - 1;
    }

    slides[slideNumber].classList.add('activate');
}

/*VIDEOS */

  // Obtenemos los datos JSON desde el script oculto
  const videos = JSON.parse(document.getElementById("videos-data").textContent);
  let indiceActual = 0;

  // Referencias a elementos del DOM
  const listaVideos = document.getElementById("video-list");
  const reproductor = document.getElementById("video-play");
  const iframeVideo = document.getElementById("video-frame");
  const tituloVideo = document.getElementById("titulo_video");
  const btnPrev = document.getElementById("prev-video");
  const btnSig = document.getElementById("sig-video");
  const btnVolver = document.getElementById("volver_lista");


    // Función para generar la URL embed correcta
  function generarEmbed(url) {
    if (url.includes("watch?v=")) {
      return url.replace("watch?v=", "embed/");
    } else if (url.includes("youtu.be")) {
      // Maneja URLs cortas como https://youtu.be/xxxx
      const id = url.split("/").pop();
      return `https://www.youtube.com/embed/${id}`;
    }
    return url; // Si ya viene en formato embed
  }

   // Cargar el video actual en el reproductor central
  function cargarVideo(index) {
    const video = videos[index];
    iframeVideo.src = generarEmbed(video.url);
    tituloVideo.textContent = video.titulo;
  }

  /* Función para cargar un video en el reproductor
  function cargarVideo(index) {
    const video = videos[index];
    if (!video) return;
    const url = video.url.replace("watch?v=", "embed/");
    iframeVideo.src = url;
    tituloVideo.textContent = video.titulo;
  }*/


  // Evento: clic en "Ver video" → abrir reproductor
  document.querySelectorAll(".ver-video").forEach((btn) => {
    btn.addEventListener("click", () => {
      indiceActual = parseInt(btn.dataset.index);
      listaVideos.style.display = "none";
      reproductor.style.display = "block";
      cargarVideo(indiceActual);
    });
  });

  // Botón "Siguiente"
  btnSig.addEventListener("click", () => {
    indiceActual = (indiceActual + 1) % videos.length;
    cargarVideo(indiceActual);
  });

  // Botón "Anterior"
  btnPrev.addEventListener("click", () => {
    indiceActual = (indiceActual - 1 + videos.length) % videos.length;
    cargarVideo(indiceActual);
  });

  // Botón "Volver a la lista"
  btnVolver.addEventListener("click", () => {
    reproductor.style.display = "none";
    listaVideos.style.display = "block";
    iframeVideo.src = "";
  });

