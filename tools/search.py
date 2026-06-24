import requests

def search_web(query):
    try:
        url = f"https://api.duckduckgo.com/?q={query}&format=json"

        response = requests.get(url)

        if response.status_code == 200:
            data = response.json()

            result = data.get("AbstractText")

            if result:
                return result

            return "No search results found."

        return "Search request failed."

    except Exception as e:
        return f"Search Error: {e}"