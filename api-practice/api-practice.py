import json
import urllib.request

BASE_URL = "https://jsonplaceholder.typicode.com"


def fetch_users():
    """GET: ask the API for a list of users."""
    with urllib.request.urlopen(f"{BASE_URL}/users", timeout=10) as response:
        return json.loads(response.read().decode("utf-8"))


def get_names_and_emails(users):
    """Keep only the fields we care about."""
    return [{"name": u["name"], "email": u["email"]} for u in users]


def filter_by_city(users, city):
    """Filter users by the city in their address."""
    return [u for u in users if u["address"]["city"].lower() == city.lower()]


def create_post(title, body):
    """POST: send new data to the API (this API fakes saving it)."""
    payload = json.dumps({"title": title, "body": body, "userId": 1}).encode("utf-8")
    request = urllib.request.Request(
        f"{BASE_URL}/posts",
        data=payload,
        headers={"Content-Type": "application/json"},
        method="POST",
    )
    with urllib.request.urlopen(request, timeout=10) as response:
        return json.loads(response.read().decode("utf-8"))


def save_json(data, filename):
    with open(filename, "w") as file:
        json.dump(data, file, indent=2)


def load_json(filename):
    with open(filename) as file:
        return json.load(file)


if __name__ == "__main__":
    users = fetch_users()
    print(f"Fetched {len(users)} users")

    summary = get_names_and_emails(users)
    save_json(summary, "users_summary.json")
    print("First saved record:", load_json("users_summary.json")[0])

    print("Users in Gwenborough:", len(filter_by_city(users, "Gwenborough")))
    print("POST response:", create_post("Hello", "My first API call"))