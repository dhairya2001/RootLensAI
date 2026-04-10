import openai
import os

openai.api_key = os.getenv("OPENAI_API_KEY")

def detect_anomalies(logs):
    anomalies = []
    for log in logs:
        if "ERROR" in log or "timeout" in log:
            anomalies.append(log)
    return anomalies


def analyze_logs(logs):
    anomalies = detect_anomalies(logs)

    prompt = f"""
    You are an SRE expert.

    Logs:
    {anomalies}

    Identify:
    1. Root cause
    2. Affected services
    3. Suggested fix
    """

    response = openai.ChatCompletion.create(
        model="gpt-4",
        messages=[{"role": "user", "content": prompt}]
    )

    return response["choices"][0]["message"]["content"]