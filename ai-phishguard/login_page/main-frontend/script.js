const token = localStorage.getItem("token");

// ❌ If user is NOT logged in
if (!token) {
    window.location.href = "../login/frontend/index.html";
}


// 🔐 STEP 4: Verify token with backend
// fetch("http://ai-phishguard.onrender.com/api/verify", {
//     method: "GET",
//     headers: {
//         Authorization: `Bearer ${token}`
//     }
// })
// .then((res) => {
//     if (!res.ok) {
//         localStorage.removeItem("token");
//         window.location.href = "../login/frontend/index.html";
//     }
// })
// .catch(() => {
//     localStorage.removeItem("token");
//     window.location.href = "../login/frontend/index.html";
// });





const API_URL = "https://ai-phishguard.onrender.com/api";

const elements = {
    inputText: document.getElementById('inputText'),
    analyzeBtn: document.getElementById('analyzeBtn'),
    clearBtn: document.getElementById('clearBtn'),
    loadingIndicator: document.getElementById('loadingIndicator'),
    resultsSection: document.getElementById('resultsSection'),
    inputTypeBadge: document.getElementById('inputTypeBadge'),
    verdictIcon: document.getElementById('verdictIcon'),
    verdictText: document.getElementById('verdictText'),
    riskBar: document.getElementById('riskBar'),
    riskPercentage: document.getElementById('riskPercentage'),
    explanationText: document.getElementById('explanationText'),
    reasonsCard: document.getElementById('reasonsCard'),
    reasonsList: document.getElementById('reasonsList'),
    featuresCard: document.getElementById('featuresCard'),
    featuresList: document.getElementById('featuresList'),
    safetyList: document.getElementById('safetyList'),
    confidenceText: document.getElementById('confidenceText'),
    totalScans: document.getElementById('totalScans'),
    phishingDetected: document.getElementById('phishingDetected'),
    safeMessages: document.getElementById('safeMessages')
};

const exampleMessages = {
    'phishing-text': "ALERT: Your bank account has been suspended due to suspicious activity Click here to verify immediately or your account will be permanently closed.",
    'safe-text': "Hi team, our weekly meeting is tomorrow at 2 PM.",
    'phishing-url': "http://paypal-security-verify.com/login",
    'safe-url': "https://www.paypal.com/signin"
};

document.addEventListener('DOMContentLoaded', () => {
    elements.inputText.value = "";
    loadStatistics();

    elements.analyzeBtn.addEventListener('click', analyzeMessage);
    elements.clearBtn.addEventListener('click', clearInput);

    document.querySelectorAll('.example-btn').forEach(btn => {
        btn.addEventListener('click', () => {
            elements.inputText.value = exampleMessages[btn.dataset.example];
            elements.inputText.focus();
        });
    });

    elements.inputText.addEventListener('keydown', e => {
        if (e.ctrlKey && e.key === 'Enter') analyzeMessage();
    });
});

async function analyzeMessage() {
    const text = elements.inputText.value.trim();

    if (!text) return showError('Please enter a message or URL');
    if (text.length < 5) return showError('Input too short');

    // 🔴 RESET UI STATE (CRITICAL FIX)
    elements.resultsSection.style.display = 'none';
    elements.reasonsCard.style.display = 'none';
    elements.featuresCard.style.display = 'none';
    document.body.classList.remove('thanos-mode');

    elements.analyzeBtn.disabled = true;
    elements.loadingIndicator.style.display = 'block';

    try {
        const response = await fetch(`${API_URL}/predict`, {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify({ text })
        });

        if (!response.ok) throw new Error(`HTTP ${response.status}`);

        const result = await response.json();

        if (result.success) {
            displayResults(result.data);
            loadStatistics();
            return;
        }

        showError(result.error || 'Analysis failed');

    } catch (err) {
        console.error(err);
        showError('Failed to connect to backend');
    } finally {
        elements.analyzeBtn.disabled = false;
        elements.loadingIndicator.style.display = 'none';
    }
}

function displayResults(data) {
    const isPhishing = data.verdict === "PHISHING";

    // Thanos Mode
    if (isPhishing) document.body.classList.add('thanos-mode');

    // Verdict
    elements.verdictIcon.textContent = isPhishing ? '⚠️' : '✅';
    elements.verdictText.textContent = data.verdict;
    elements.verdictText.className = isPhishing
        ? 'verdict-text verdict-phishing'
        : 'verdict-text verdict-safe';

    // Input Type
    elements.inputTypeBadge.textContent = `📌 Type: ${data.input_type}`;

    // Risk Score (FINAL SOURCE OF TRUTH)
    const risk = Number(data.risk_score);
    elements.riskPercentage.textContent = risk + "%";
    elements.riskBar.style.width = risk + "%";
    elements.riskBar.className =
        risk < 30 ? "risk-bar risk-low"
            : risk < 70 ? "risk-bar risk-medium"
                : "risk-bar risk-high";

    // Explanation + Confidence
    elements.explanationText.textContent = data.explanation;
    elements.confidenceText.textContent = data.confidence + "%";

    // Reasons
    if (data.detailed_reasons && data.detailed_reasons.length > 0) {
        elements.reasonsCard.style.display = 'block';
        elements.reasonsList.innerHTML = '';
        data.detailed_reasons.forEach((reason, i) => {
            elements.reasonsList.innerHTML += `
                <div class="reason-item">
                    <div class="reason-number">${i + 1}</div>
                    <div class="reason-text">${reason}</div>
                </div>`;
        });
    }

    // Features
    if (data.suspicious_features && data.suspicious_features.length > 0) {
        elements.featuresCard.style.display = 'block';
        elements.featuresList.innerHTML = '';
        data.suspicious_features.forEach(f => {
            const li = document.createElement('li');
            li.textContent = f;
            elements.featuresList.appendChild(li);
        });
    }

    // Safety tips
    elements.safetyList.innerHTML = '';
    data.safety_tips.forEach(tip => {
        const li = document.createElement('li');
        li.textContent = tip;
        elements.safetyList.appendChild(li);
    });

    elements.resultsSection.style.display = 'block';
    elements.resultsSection.scrollIntoView({ behavior: 'smooth' });
}

async function loadStatistics() {
    try {
        const res = await fetch(`${API_URL}/stats`);
        const result = await res.json();
        if (result.success) {
            animateCounter(elements.totalScans, result.data.total_scans);
            animateCounter(elements.phishingDetected, result.data.phishing_detected);
            animateCounter(elements.safeMessages, result.data.safe_messages);
        }
    } catch (e) {
        console.error("Stats error", e);
    }
}

function animateCounter(el, target) {
    let current = parseInt(el.textContent) || 0;
    const inc = Math.ceil((target - current) / 20);
    if (current < target) {
        el.textContent = current + inc;
        setTimeout(() => animateCounter(el, target), 30);
    } else {
        el.textContent = target;
    }
}

function clearInput() {
    elements.inputText.value = '';
    elements.resultsSection.style.display = 'none';
    document.body.classList.remove('thanos-mode');
}

function showError(msg) {
    alert('⚠️ Error: ' + msg);
}
function updateRiskUI(verdict, riskScore) {
  const circle = document.getElementById("progressCircle");
  const verdictText = document.getElementById("verdictText");
  const riskText = document.getElementById("riskText");
  const statusText = document.getElementById("statusText");

  const radius = 95;
  const circumference = 2 * Math.PI * radius;
  const offset = circumference - (riskScore / 100) * circumference;

  circle.style.strokeDasharray = circumference;
  circle.style.strokeDashoffset = offset;

  if (verdict === "PHISHING") {
    circle.classList.remove("safe");
    circle.classList.add("phishing");
    verdictText.textContent = "PHISHING";
    statusText.textContent = "High risk phishing detected";
  } else {
    circle.classList.remove("phishing");
    circle.classList.add("safe");
    verdictText.textContent = "SAFE";
    statusText.textContent = "No major phishing indicators";
  }

  verdictText.className = verdict === "PHISHING" ? "phishing" : "safe";
  riskText.textContent = `Risk Score: ${riskScore}%`;
}
