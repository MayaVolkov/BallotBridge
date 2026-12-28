console.log("script is connected");

const button = document.querySelector(".word");

button.addEventListener("click", function() {
    console.log("clicked!");
    document.querySelector('[data-word="due process"]').hidden = false;
}
)