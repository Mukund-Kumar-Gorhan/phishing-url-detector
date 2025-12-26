document.addEventListener('DOMContentLoaded', () => {
    const checkBtn = document.getElementById('checkBtn');
    const urlInput = document.getElementById('urlInput');
    const modal = document.getElementById('resultModal');
    const closeBtn = document.querySelector('.close-btn');

    const statusText = document.getElementById('statusText');
    const riskValue = document.getElementById('riskValue');
    const riskBar = document.getElementById('riskBar');
    const explanationText = document.getElementById('explanationText');

    checkBtn.addEventListener('click', async () => {
        const url = urlInput.value.trim();
        if (!url) return alert("Please enter a URL");

        checkBtn.innerText = "Analyzing...";
        checkBtn.disabled = true;

        try {
            const response = await fetch('/check-url', {
                method: 'POST',
                headers: { 'Content-Type': 'application/json' },
                body: JSON.stringify({ url: url })
            });

            const data = await response.json();
            displayResult(data);
        } catch (error) {
            console.error("Error:", error);
            alert("Failed to connect to backend server.");
        } finally {
            checkBtn.innerText = "Analyze URL";
            checkBtn.disabled = false;
        }
    });

    function displayResult(data) {
        modal.style.display = "block";
        statusText.innerText = data.status;
        riskValue.innerText = `Risk Level: ${data.risk_percentage}%`;
        explanationText.innerText = data.explanation;

        // Dynamic Styling
        const color = data.risk_percentage >= 50 ? "#ef4444" : "#22c55e";
        statusText.style.color = color;
        riskBar.style.backgroundColor = color;
        
        // Animate bar
        setTimeout(() => {
            riskBar.style.width = `${data.risk_percentage}%`;
        }, 100);
    }

    closeBtn.onclick = () => {
        modal.style.display = "none";
        riskBar.style.width = "0%";
    };

    window.onclick = (event) => {
        if (event.target == modal) {
            modal.style.display = "none";
            riskBar.style.width = "0%";
        }
    };
});