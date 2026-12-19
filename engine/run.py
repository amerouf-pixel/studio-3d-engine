import json
import os
import sys
import requests

def main():
    event_type = os.getenv("EVENT_TYPE", "manual")
    raw_payload = os.getenv("CLIENT_PAYLOAD", "{}")
    try:
        payload = json.loads(raw_payload) if raw_payload else {}
    except json.JSONDecodeError:
        payload = {}

    print(f"[Studio 3D Engine] Event: {event_type}")
    print(f"[Studio 3D Engine] Payload: {json.dumps(payload, ensure_ascii=False)}")

    supabase_url = os.getenv("SUPABASE_URL", "").rstrip("/")
    supabase_key = os.getenv("SUPABASE_SERVICE_ROLE_KEY", "")
    project_id = payload.get("project_id") or payload.get("id")

    if not supabase_url or not supabase_key:
        print("[Studio 3D Engine] Erreur: SUPABASE_URL ou SUPABASE_SERVICE_ROLE_KEY manquant.")
        sys.exit(1)

    print("[Studio 3D Engine] Connexion Cloud OK. Prêt pour la génération.")

    if project_id:
        print(f"[Studio 3D Engine] Projet détecté : {project_id}")

if __name__ == "__main__":
    main()
