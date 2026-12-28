console.log("script is connected");

const button = document.querySelector(".word");

button.addEventListener("click", function() {
    const word = button.dataset.lookup;
    document.querySelector(`[data-word="${word}"]`).hidden = false;
}
)