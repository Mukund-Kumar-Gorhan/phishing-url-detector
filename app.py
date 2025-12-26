import re
from flask import Flask, render_template, request, jsonify
from urllib.parse import urlparse

app = Flask(__name__)

def analyze_url(url):
    risk_score = 0
    reasons = []

    # 1. Check for HTTPS
    if not url.startswith('https://'):
        risk_score += 25
        reasons.append("Connection is not encrypted (Missing HTTPS).")

    # 2. Check URL Length
    if len(url) > 75:
        risk_score += 20
        reasons.append("URL length is unusually long, often used to hide the real domain.")

    # 3. Check for IP address in domain
    domain = urlparse(url).netloc
    ip_pattern = r"^(?:[0-9]{1,3}\.){3}[0-9]{1,3}$"
    if re.match(ip_pattern, domain):
        risk_score += 30
        reasons.append("URL uses an IP address instead of a domain name.")

    # 4. Check for @ symbol (used to redirect)
    if "@" in url:
        risk_score += 15
        reasons.append("URL contains an '@' symbol, which can be used to bypass security filters.")

    # 5. Check for Suspicious Keywords
    suspicious_keywords = ['login', 'verify', 'bank', 'free', 'secure', 'account', 'update', 'paypal']
    found_keywords = [word for word in suspicious_keywords if word in url.lower()]
    if found_keywords:
        risk_score += 15
        reasons.append(f"Contains sensitive keywords: {', '.join(found_keywords)}.")

    # Cap risk score at 100
    risk_percentage = min(risk_score, 100)
    
    status = "Suspicious" if risk_percentage >= 50 else "Safe"
    if not reasons:
        reasons.append("No common phishing patterns detected.")

    return {
        "risk_percentage": risk_percentage,
        "status": status,
        "explanation": " ".join(reasons)
    }

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/check-url', methods=['POST'])
def check_url():
    data = request.get_json()
    url = data.get('url', '').strip()

    if not url:
        return jsonify({"error": "No URL provided"}), 400

    # Basic validation to ensure protocol exists for parsing
    if not url.startswith(('http://', 'https://')):
        url = 'http://' + url

    result = analyze_url(url)
    return jsonify(result)

if __name__ == '__main__':
    app.run(debug=True)