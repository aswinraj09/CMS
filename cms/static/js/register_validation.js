document.addEventListener("DOMContentLoaded", () => {
    const form = document.querySelector(".auth-form");

    // Add blur event listeners for real-time validation
    const fullnameInput = document.getElementById("fullname");
    const emailInput = document.getElementById("email");
    const phoneInput = document.getElementById("phone");
    const passwordInput = document.getElementById("password");
    const confirmPasswordInput = document.getElementById("confirm-password");

    if (fullnameInput) {
        fullnameInput.addEventListener("blur", fullname);
    }
    if (emailInput) {
        emailInput.addEventListener("blur", email);
    }
    if (phoneInput) {
        phoneInput.addEventListener("blur", number);
    }
    if (passwordInput) {
        passwordInput.addEventListener("blur", password);
    }
    if (confirmPasswordInput) {
        confirmPasswordInput.addEventListener("blur", confirm_password);
        // Also validate confirm password when password changes
        if (passwordInput) {
            passwordInput.addEventListener("blur", () => {
                if (confirmPasswordInput.value) {
                    confirm_password();
                }
            });
        }
    }

    // Password toggle functionality
    const passwordToggles = document.querySelectorAll(".password-toggle");
    passwordToggles.forEach((toggle) => {
        toggle.addEventListener("click", function() {
            const passwordField = this.parentElement.querySelector("input");
            const icon = this.querySelector("i");
            
            if (passwordField.type === "password") {
                passwordField.type = "text";
                icon.classList.remove("bi-eye");
                icon.classList.add("bi-eye-slash");
            } else {
                passwordField.type = "password";
                icon.classList.remove("bi-eye-slash");
                icon.classList.add("bi-eye");
            }
        });
    });

    form?.addEventListener("submit", (event) => {
        const validations = [
            fullname(),
            email(),
            number(),
            password(),
            confirm_password()
        ];

        if (validations.includes(false)) {
            event.preventDefault();
        }
    });
});

function setError(selector, message) {
    const errorSpan = document.querySelector(selector);
    if (!errorSpan) return;

    errorSpan.textContent = message;
    errorSpan.style.display = message ? "block" : "none";
}

function fullname() {
    const value = document.getElementById("fullname")?.value.trim() || "";
    const isValid = /^[A-Za-z\s]{3,}$/.test(value);
    setError(".error-name", isValid ? "" : "Only letters are allowed");
    return isValid;
}

function email() {
    const value = document.getElementById("email")?.value.trim() || "";
    const isValid = /^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(value);
    setError(".error-email", isValid ? "" : "Enter a valid email address");
    return isValid;
}

function number() {
    const value = document.getElementById("phone")?.value.trim() || "";
    const isValid = /^\d{10}$/.test(value);
    setError(".error-number", isValid ? "" : "Enter a valid 10-digit phone number");
    return isValid;
}

function password() {
    const value = document.getElementById("password")?.value || "";
    const isValid = /^(?=.*[a-z])(?=.*[A-Z])(?=.*\d).{8,}$/.test(value);
    setError(
        ".error-password",
        isValid ? "" : "Min 8 characters, include uppercase, lowercase, and number."
    );
    return isValid;
}

function confirm_password() {
    const passwordValue = document.getElementById("password")?.value || "";
    const confirmValue = document.getElementById("confirm-password")?.value || "";
    const isValid = passwordValue !== "" && passwordValue === confirmValue;
    setError(".error-confirm-password", isValid ? "" : "Passwords do not match.");
    return isValid;
}


