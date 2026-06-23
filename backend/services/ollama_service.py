import requests

def explain_price(cost, competitor, demand, predicted_price):
    try:
        prompt = f"""
        Cost: {cost}
        Competitor: {competitor}
        Demand: {demand}
        Predicted Price: {predicted_price}

        Explain briefly pricing strategy in 2-3 lines.
        """

        response = requests.post(
            "http://localhost:11434/api/generate",
            json={
                "model": "llama3:8b",
                "prompt": prompt,
                "stream": False
            },
            timeout=120
        )

        # 🔥 DEBUG
        print("STATUS:", response.status_code)
        print("RAW:", response.text)

        if response.status_code != 200:
            return f"Ollama Error: {response.text}"

        try:
            data = response.json()
            return data.get("response", "No explanation generated")
        except:
            return f"Invalid JSON response: {response.text}"

    except Exception as e:
        return f"LLM Exception: {str(e)}"