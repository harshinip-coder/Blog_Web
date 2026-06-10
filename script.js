// static/js/script.js

console.log("Blog Platform Loaded Successfully 🚀");

// -----------------------------
// Flash message auto hide
// -----------------------------
document.addEventListener("DOMContentLoaded", function () {
    const flashMessages = document.querySelectorAll("div[style*='background:#e8f5e9']");

    flashMessages.forEach((msg) => {
        setTimeout(() => {
            msg.style.transition = "opacity 0.5s ease";
            msg.style.opacity = "0";

            setTimeout(() => {
                msg.remove();
            }, 500);
        }, 3000); // disappears after 3 seconds
    });
});

// -----------------------------
// Confirm delete safety (extra layer)
// -----------------------------
function confirmDelete(message) {
    return confirm(message || "Are you sure you want to delete this?");
}