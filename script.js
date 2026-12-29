const searchInput = document.getElementById("carSearch");

searchInput.addEventListener("input", function () {
    const searchValue = searchInput.value.toLowerCase();

    const carCards = document.querySelectorAll(".car-card");

    carCards.forEach(function (card) {
        const carName = card.querySelector("h3").textContent.toLowerCase();

        if (carName.includes(searchValue)) {
            card.style.display = "block";
        } else {
            card.style.display = "none";
        }
    });
});
const backToTopButton = document.getElementById("backToTop");

window.addEventListener("scroll", function () {
    if (window.scrollY > 300) {
        backToTopButton.style.display = "block";
    } else {
        backToTopButton.style.display = "none";
    }
});