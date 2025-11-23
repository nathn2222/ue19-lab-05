import requests
import sys

def get_joke():
    """
    Récupère une blague aléatoire depuis JokeAPI
    """
    url = "https://v2.jokeapi.dev/joke/Any"
    params = {
        "safe-mode": True,
        "type": "single"
    }
    
    try:
        print("Récupération d'une blague...\n")
        response = requests.get(url, params=params, timeout=10)
        response.raise_for_status()
        
        data = response.json()
        
        if data.get("error"):
            print(f"Erreur de l'API: {data.get('message')}")
            return False

        print(f"Catégorie: {data.get('category', 'N/A')}")
        
        if data.get("type") == "single":
            print(f"{data.get('joke')}")
        else:
            print(f"{data.get('setup')}")
            print(f"{data.get('delivery')}")
        
        print("=" * 60)
        return True
    except Exception as e:
        print(f"Erreur: {e}")
        return False

def main():
    """
    Fonction principale
    """
    print("   Bienvenue dans l'application JokeAPI!")
    success = get_joke()
    print("\nRelancez le programme pour une nouvelle blague!\n")
    sys.exit(0 if success else 1)

if __name__ == "__main__":
    main()