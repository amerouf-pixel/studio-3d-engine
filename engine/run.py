import json
import os
import re
import subprocess
import sys
import tempfile
from pathlib import Path
import requests


def slugify(value: str) -> str:
    value = (value or "projet-3d").lower().strip()
    value = re.sub(r"[^a-z0-9]+", "-", value).strip("-")
    return value or "projet-3d"


def sb_headers(key: str) -> dict:
    return {
        "apikey": key,
        "Authorization": f"Bearer {key}",
        "Content-Type": "application/json",
        "Prefer": "return=representation",
    }


def fetch_project(sb_url: str, sb_key: str, project_id: str | None) -> dict:
    headers = sb_headers(sb_key)
    if project_id:
        url = f"{sb_url}/rest/v1/studio_3d_projets?id=eq.{project_id}&select=*"
        r = requests.get(url, headers=headers, timeout=20)
        if r.ok and r.json():
            return r.json()[0]

    url = (
        f"{sb_url}/rest/v1/studio_3d_projets"
        "?status=eq.en_cours_v1&order=created_at.desc&limit=1&select=*"
    )
    r = requests.get(url, headers=headers, timeout=20)
    if r.ok and r.json():
        return r.json()[0]
    return {}


def update_project(sb_url: str, sb_key: str, project_id: str | None, data: dict) -> None:
    if not project_id or not data:
        return
    url = f"{sb_url}/rest/v1/studio_3d_projets?id=eq.{project_id}"
    payload = dict(data)
    for _ in range(5):
        r = requests.patch(url, headers=sb_headers(sb_key), json=payload, timeout=20)
        if r.ok:
            return
        if r.status_code == 400 and "PGRST204" in r.text:
            import re as _re
            m = _re.search(r"Could not find the '([^']+)' column", r.text)
            col = m.group(1) if m else None
            if col and col in payload:
                print(f"[Supabase] Colonne absente ignorée: {col}")
                payload.pop(col, None)
                if not payload:
                    return
                continue
        msg = f"[Supabase] Erreur update ({project_id}): {r.status_code} {r.text[:300]}"
        print(msg)
        raise RuntimeError(msg)


def generate_3d_site_with_gemini(api_key: str, project: dict, payload: dict) -> dict[str, str]:
    brand = project.get("brand_name") or payload.get("brand_name") or "10JITAL Studio 3D"
    tagline = project.get("tagline") or payload.get("tagline") or "Expériences web 3D immersives"
    activity = project.get("activity") or payload.get("activity") or "Studio 3D sur mesure"
    accent = project.get("accent_color") or payload.get("accent_color") or "#38bdf8"
    logo_url = project.get("logo_url") or payload.get("logo_url") or ""
    chapters = project.get("chapters") or payload.get("chapters") or [
        "Votre marque en 3D",
        "Design immersif au scroll",
        "Rapide sur mobile et bureau",
        "Lancez votre projet sur 10jital.com",
    ]

    fallback_html = f"""<!doctype html>
<html lang="fr">
<head>
  <meta charset="utf-8" />
  <meta name="viewport" content="width=device-width,initial-scale=1" />
  <title>{brand} — Studio 3D</title>
  <style>
    :root {{ --accent: {accent}; }}
    * {{ box-sizing: border-box; margin: 0; padding: 0; }}
    body {{ font-family: system-ui, -apple-system, sans-serif; background: #07090f; color: #f8fafc; overflow-x: hidden; }}
    canvas {{ position: fixed; inset: 0; z-index: 0; }}
    main {{ position: relative; z-index: 1; }}
    section {{ min-height: 92vh; display: flex; flex-direction: column; justify-content: center; padding: 4rem 7vw; max-width: 1100px; }}
    .pill {{ display: inline-flex; gap: .5rem; align-items: center; padding: .45rem .9rem; border-radius: 999px; border: 1px solid rgba(255,255,255,.15); background: rgba(15,23,42,.65); width: fit-content; margin-bottom: 1.25rem; font-size: .85rem; color: var(--accent); }}
    h1 {{ font-size: clamp(2.5rem, 6vw, 5rem); line-height: 1.02; letter-spacing: -.03em; margin-bottom: 1rem; }}
    p.lead {{ font-size: clamp(1.05rem, 2vw, 1.35rem); color: #cbd5e1; max-width: 62ch; line-height: 1.6; }}
    .cta {{ margin-top: 2rem; display: inline-flex; align-items: center; gap: .6rem; padding: .95rem 1.5rem; border-radius: 12px; background: var(--accent); color: #050811; font-weight: 700; text-decoration: none; width: fit-content; }}
    .chapter-num {{ font-size: .85rem; letter-spacing: .16em; text-transform: uppercase; color: var(--accent); margin-bottom: .5rem; }}
    h2 {{ font-size: clamp(1.8rem, 4vw, 3.2rem); margin-bottom: .75rem; }}
    .logo {{ width: 56px; height: 56px; border-radius: 14px; object-fit: cover; margin-bottom: 1rem; border: 1px solid rgba(255,255,255,.2); }}
  </style>
</head>
<body>
  <canvas id="scene"></canvas>
  <main>
    <section>
      {f'<img class="logo" src="{logo_url}" alt="{brand}" />' if logo_url else ''}
      <div class="pill">10JITAL · Moteur 3D</div>
      <h1>{brand}</h1>
      <p class="lead">{tagline} — {activity}</p>
      <a class="cta" href="https://10jital.com" target="_blank" rel="noreferrer">Commander un site similaire</a>
    </section>
    {''.join(f'<section><div class="chapter-num">Chapitre 0{i+1}</div><h2>{ch}</h2><p class="lead">{activity}</p></section>' for i, ch in enumerate(chapters[:4]))}
  </main>
  <script type="module">
    import * as THREE from 'https://unpkg.com/three@0.169.0/build/three.module.js';
    const canvas = document.getElementById('scene');
    const renderer = new THREE.WebGLRenderer({{ canvas, antialias: true, alpha: true }});
    renderer.setSize(window.innerWidth, window.innerHeight);
    renderer.setPixelRatio(Math.min(window.devicePixelRatio, 2));
    const scene = new THREE.Scene();
    const camera = new THREE.PerspectiveCamera(50, window.innerWidth / window.innerHeight, 0.1, 100);
    camera.position.z = 5;
    const accent = new THREE.Color('{accent}');
    const geo = new THREE.TorusKnotGeometry(1.25, 0.36, 180, 32);
    const mat = new THREE.MeshStandardMaterial({{ color: accent, metalness: 0.65, roughness: 0.22, wireframe: false }});
    const mesh = new THREE.Mesh(geo, mat);
    scene.add(mesh);
    scene.add(new THREE.AmbientLight(0xffffff, 0.8));
    const dir = new THREE.DirectionalLight(0xffffff, 2.2);
    dir.position.set(4, 5, 6);
    scene.add(dir);
    let scrollY = 0;
    window.addEventListener('scroll', () => {{ scrollY = window.scrollY * 0.002; }});
    window.addEventListener('resize', () => {{
      camera.aspect = window.innerWidth / window.innerHeight;
      camera.updateProjectionMatrix();
      renderer.setSize(window.innerWidth, window.innerHeight);
    }});
    function animate(t) {{
      requestAnimationFrame(animate);
      mesh.rotation.y = t * 0.0005 + scrollY;
      mesh.rotation.x = t * 0.0003 + scrollY * 0.5;
      renderer.render(scene, camera);
    }}
    animate(0);
  </script>
</body>
</html>
"""

    if not api_key:
        return {"index.html": fallback_html}

    prompt = (
        "Génère un site vitrine 3D complet en un seul fichier index.html (HTML5 + CSS moderne dark + Three.js via CDN ES module, "
        "animation réactive au scroll). "
        f"Marque: {brand}. Slogan: {tagline}. Activité: {activity}. Couleur accent: {accent}. "
        f"Logo URL: {logo_url or 'aucun'}. Chapitres: {json.dumps(chapters, ensure_ascii=False)}. "
        "Réponds UNIQUEMENT avec le code HTML brut, sans ```."
    )
    url = f"https://generativelanguage.googleapis.com/v1beta/models/gemini-2.5-flash:generateContent?key={api_key}"
    try:
        r = requests.post(
            url,
            json={"contents": [{"parts": [{"text": prompt}]}]},
            timeout=60,
        )
        if r.ok:
            parts = r.json()["candidates"][0]["content"]["parts"]
            text = "".join(p.get("text", "") for p in parts).strip()
            text = re.sub(r"^```(?:html)?\s*", "", text)
            text = re.sub(r"\s*```$", "", text)
            if "<html" in text.lower():
                return {"index.html": text}
    except Exception as exc:
        print(f"[Gemini] Fallback activé: {exc}")

    return {"index.html": fallback_html}


def ensure_github_repo(gh_pat: str, owner: str, repo_name: str) -> str:
    headers = {
        "Authorization": f"Bearer {gh_pat}",
        "Accept": "application/vnd.github+json",
    }
    check = requests.get(f"https://api.github.com/repos/{owner}/{repo_name}", headers=headers, timeout=20)
    if check.status_code == 404:
        create = requests.post(
            "https://api.github.com/user/repos",
            headers=headers,
            json={"name": repo_name, "private": True, "auto_init": True},
            timeout=20,
        )
        if not create.ok:
            raise RuntimeError(f"Création repo GitHub échouée: {create.status_code} {create.text[:300]}")
    return f"https://x-access-token:{gh_pat}@github.com/{owner}/{repo_name}.git"


def push_files_to_repo(remote_url: str, files: dict[str, str]) -> None:
    with tempfile.TemporaryDirectory() as tmp:
        repo_dir = Path(tmp)
        for rel_path, content in files.items():
            target = repo_dir / rel_path
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_text(content, encoding="utf-8")

        env = {**os.environ, "GIT_TERMINAL_PROMPT": "0"}
        subprocess.run(["git", "init", "-b", "main"], cwd=repo_dir, check=True, env=env)
        subprocess.run(["git", "config", "user.name", "10JITAL Bot"], cwd=repo_dir, check=True, env=env)
        subprocess.run(["git", "config", "user.email", "bot@10jital.com"], cwd=repo_dir, check=True, env=env)
        subprocess.run(["git", "add", "."], cwd=repo_dir, check=True, env=env)
        subprocess.run(["git", "commit", "-m", "feat: generate 3d showcase site"], cwd=repo_dir, check=True, env=env)
        clean_remote = re.sub(r"^https?://(?:https?://)+", "https://", remote_url)
        subprocess.run(["git", "remote", "add", "origin", clean_remote], cwd=repo_dir, check=True, env=env)
        subprocess.run(["git", "push", "-f", "origin", "main"], cwd=repo_dir, check=True, env=env)


def deploy_vercel_project(vercel_token: str, project_name: str, files: dict[str, str]) -> str:
    headers = {
        "Authorization": f"Bearer {vercel_token}",
        "Content-Type": "application/json",
    }
    payload_files = [
        {"file": path, "data": content}
        for path, content in files.items()
    ]
    body = {
        "name": project_name,
        "files": payload_files,
        "target": "production",
        "projectSettings": {"framework": None},
    }
    r = requests.post("https://api.vercel.com/v13/deployments", headers=headers, json=body, timeout=90)
    if not r.ok:
        raise RuntimeError(f"Déploiement Vercel échoué: {r.status_code} {r.text[:400]}")
    data = r.json()
    url = data.get("url") or ""
    return f"https://{url}" if url and not url.startswith("http") else url


def main() -> None:
    raw_payload = os.getenv("CLIENT_PAYLOAD", "{}")
    try:
        parsed = json.loads(raw_payload) if raw_payload else {}
        payload = parsed if isinstance(parsed, dict) else {}
    except (json.JSONDecodeError, TypeError):
        payload = {}

    sb_url = os.getenv("SUPABASE_URL", "").rstrip("/")
    sb_key = os.getenv("SUPABASE_SERVICE_ROLE_KEY", "")
    gemini_key = os.getenv("GEMINI_API_KEY", "")
    gh_pat = os.getenv("GH_PAT", "")
    vercel_token = os.getenv("VERCEL_TOKEN", "")

    if not sb_url or not sb_key:
        print("[Engine] Manque SUPABASE_URL ou SUPABASE_SERVICE_ROLE_KEY")
        sys.exit(1)

    project_id = payload.get("project_id") or payload.get("id")
    project = fetch_project(sb_url, sb_key, project_id)
    project_id = project.get("id") or project_id

    brand = project.get("brand_name") or payload.get("brand_name") or "10jital-3d"
    slug = slugify(f"studio3d-{brand}")
    owner = (os.getenv("GITHUB_REPOSITORY_OWNER") or "amerouf-pixel").split("/")[0]

    print(f"[Engine] Projet: {brand} ({project_id}) -> {slug}")
    update_project(sb_url, sb_key, project_id, {"status": "en_cours_v1", "progress": 25})

    files = generate_3d_site_with_gemini(gemini_key, project, payload)
    update_project(sb_url, sb_key, project_id, {"progress": 55})

    repo_url = ""
    if gh_pat:
        remote_url = ensure_github_repo(gh_pat, owner, slug)
        push_files_to_repo(remote_url, files)
        repo_url = f"https://github.com/{owner}/{slug}"
        print(f"[Engine] Repo GitHub prêt: {repo_url}")

    live_url = ""
    if vercel_token:
        live_url = deploy_vercel_project(vercel_token, slug, files)
        print(f"[Engine] Site Vercel en ligne: {live_url}")

    update_project(
        sb_url,
        sb_key,
        project_id,
        {
            "status": "termine_v1",
            "progress": 100,
            "github_repo_url": repo_url or None,
            "vercel_url": live_url or None,
        },
    )
    print("[Engine] Cycle terminé.")


if __name__ == "__main__":
    main()
