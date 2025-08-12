// script.js
console.log("MavunoLink JavaScript loaded successfully!");

// ---------------------
// Mobile menu toggle
// ---------------------
document.addEventListener("DOMContentLoaded", () => {
    const menuToggle = document.querySelector(".menu-toggle");
    const navMenu = document.querySelector(".nav-menu");

    if (menuToggle && navMenu) {
        menuToggle.addEventListener("click", () => {
            navMenu.classList.toggle("active");
        });
    }
});

// ---------------------
// CSRF Token Handling for fetch()
// ---------------------
function getCookie(name) {
    let cookieValue = null;
    if (document.cookie && document.cookie !== '') {
        const cookies = document.cookie.split(';');
        for (let i = 0; i < cookies.length; i++) {
            const cookie = cookies[i].trim();
            if (cookie.substring(0, name.length + 1) === (name + '=')) {
                cookieValue = decodeURIComponent(cookie.substring(name.length + 1));
                break;
            }
        }
    }
    return cookieValue;
}

const csrftoken = getCookie('csrftoken');

// ---------------------
// Register form submit via fetch()
// ---------------------
const registerForm = document.querySelector('#registerForm');
if (registerForm) {
    registerForm.addEventListener('submit', function (e) {
        e.preventDefault();

        const formData = {
            username: registerForm.querySelector('[name="username"]').value,
            password: registerForm.querySelector('[name="password"]').value,
            confirm_password: registerForm.querySelector('[name="confirm_password"]').value,
            role: registerForm.querySelector('[name="role"]').value,
            location: registerForm.querySelector('[name="location"]').value,
            phone: registerForm.querySelector('[name="phone"]').value
        };

        fetch('/accounts/register/', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json',
                'X-CSRFToken': csrftoken
            },
            body: JSON.stringify({
                username: formData.username,
                password: formData.password,
                confirm_password: formData.confirm_password,
                role: formData.role,
                location: formData.location,
                phone: formData.phone
            })
        })
        .then(response => {
            if (response.ok) {
                window.location.href = '/accounts/login/';
            } else {
                console.error('Registration failed');
            }
        })
        .catch(error => console.error('Error:', error));
    });
}
