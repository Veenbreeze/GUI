document.addEventListener("DOMContentLoaded", () => {
    const imageGallery = document.getElementById("imageGallery");
    const videoGallery = document.getElementById("videoGallery");

    // Add click event listener for images
    if (imageGallery) {
        imageGallery.addEventListener("click", (event) => {
            if (event.target.tagName === "IMG") {
                alert(`You clicked on an image: ${event.target.src}`);
            }
        });
    }

    // Add click event listener for videos
    if (videoGallery) {
        videoGallery.addEventListener("click", (event) => {
            if (event.target.tagName === "VIDEO") {
                alert(`You clicked on a video: ${event.target.currentSrc}`);
            }
        });
    }
});
