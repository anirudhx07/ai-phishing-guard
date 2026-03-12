const API = "http://127.0.0.1:5000/api";

async function login(e) {
    e.preventDefault();

    const email = document.getElementById("email").value;
    const password = document.getElementById("password").value;

    const res = await fetch(`${API}/login`, {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ email, password })
    });

    const data = await res.json();

    if (res.ok) {
        localStorage.setItem("token", data.token);
        alert("Login successful ✅");
        window.location.href = "../../main-frontend/index.html"
    } else {
        alert(data.error);
    }
}

async function signup(e) {
    e.preventDefault();

    const email = document.getElementById("email").value;
    const password = document.getElementById("password").value;

    const res = await fetch(`${API}/signup`, {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ email, password })
    });

    const data = await res.json();

    if (res.ok) {
        alert("Account created 🎉");
        window.location.href = "index.html";
    } else {
        alert(data.error);
    }
}

function goSignup() {
    window.location.href = "signup.html";
}

function goLogin() {
    window.location.href = "index.html";
}
