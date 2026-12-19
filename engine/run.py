import html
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
    brand = str(project.get("brand_name") or payload.get("brand_name") or "10JITAL Studio 3D")
    tagline = str(project.get("tagline") or payload.get("tagline") or "Expériences web 3D immersives")
    activity = str(project.get("activity") or payload.get("activity") or "Studio 3D sur mesure")
    accent = str(project.get("accent_color") or payload.get("accent_color") or "#38bdf8")
    if not re.fullmatch(r"#(?:[0-9a-fA-F]{3}|[0-9a-fA-F]{6})", accent):
        accent = "#38bdf8"
    logo_url = str(project.get("logo_url") or payload.get("logo_url") or "").strip()
    if not re.match(r"^https?://", logo_url):
        logo_url = ""
    chapters = project.get("chapters") or payload.get("chapters") or [
        "Votre marque en 3D",
        "Design immersif au scroll",
        "Rapide sur mobile et bureau",
        "Lancez votre projet sur 10jital.com",
    ]
    if not isinstance(chapters, list):
        chapters = [str(chapters)]
    chapters = [str(chapter).strip() for chapter in chapters if str(chapter).strip()]
    chapters = (chapters + ["Immersion 3D", "Performance mobile", "Conversion", "Lancement"])[
        :4
    ]

    safe_brand = html.escape(brand, quote=True)
    safe_tagline = html.escape(tagline, quote=True)
    safe_activity = html.escape(activity, quote=True)
    safe_logo_url = html.escape(logo_url, quote=True)
    logo_markup = (
        f'<img class="brand-logo" src="{safe_logo_url}" alt="{safe_brand}" />'
        if safe_logo_url
        else ""
    )
    chapter_markup = "".join(
        f'<article class="value-card"><span>0{i + 1}</span><h3>{html.escape(chapter, quote=True)}</h3>'
        f'<p>{safe_activity}</p></article>'
        for i, chapter in enumerate(chapters)
    )

    fallback_html = """<!doctype html>
<html lang="fr">
<head>
  <meta charset="utf-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1" />
  <meta name="theme-color" content="#06070a" />
  <meta name="description" content="__TAGLINE__" />
  <title>__BRAND__ — Studio 3D</title>
  <style>
    :root {
      --ink: #06070a;
      --paper: #f7f5ff;
      --muted: #aaa9b6;
      --accent: __ACCENT__;
      --violet: #8b5cf6;
      --emerald: #36d399;
      --gold: #e6b85c;
      --line: rgba(255,255,255,.12);
      --glass: rgba(18,18,25,.72);
    }
    * { box-sizing: border-box; margin: 0; padding: 0; }
    html { scroll-behavior: smooth; background: var(--ink); }
    body {
      min-width: 320px;
      overflow-x: hidden;
      background:
        radial-gradient(circle at 78% 12%, color-mix(in srgb, var(--accent) 18%, transparent), transparent 34rem),
        radial-gradient(circle at 10% 70%, rgba(139,92,246,.12), transparent 32rem),
        var(--ink);
      color: var(--paper);
      font-family: Inter, ui-sans-serif, system-ui, -apple-system, BlinkMacSystemFont, "Segoe UI", sans-serif;
      line-height: 1.5;
    }
    a { color: inherit; }
    .page-shell { width: min(1180px, calc(100% - 2rem)); margin: auto; }
    header {
      position: relative;
      z-index: 10;
      display: flex;
      align-items: center;
      justify-content: space-between;
      min-height: 76px;
      border-bottom: 1px solid var(--line);
    }
    .brand { display: flex; align-items: center; gap: .75rem; font-weight: 800; letter-spacing: -.02em; }
    .brand-logo { width: 42px; height: 42px; border-radius: 12px; object-fit: cover; border: 1px solid var(--line); }
    .brand-mark {
      width: 42px; height: 42px; display: grid; place-items: center;
      border: 1px solid var(--line); border-radius: 12px;
      background: linear-gradient(145deg, color-mix(in srgb, var(--accent) 30%, transparent), rgba(255,255,255,.04));
      color: var(--accent); font-size: .78rem;
    }
    .header-link { color: var(--muted); text-decoration: none; font-size: .9rem; }
    .hero {
      display: grid;
      gap: 2.25rem;
      align-items: center;
      min-height: calc(100svh - 76px);
      padding: 3.25rem 0 5rem;
    }
    .eyebrow {
      display: inline-flex; align-items: center; gap: .55rem;
      width: fit-content; padding: .48rem .78rem;
      border: 1px solid var(--line); border-radius: 999px;
      background: rgba(255,255,255,.035); color: var(--accent);
      font-size: .78rem; font-weight: 750; letter-spacing: .12em; text-transform: uppercase;
    }
    .eyebrow::before { content: ""; width: 7px; height: 7px; border-radius: 50%; background: var(--emerald); box-shadow: 0 0 16px var(--emerald); }
    h1 {
      max-width: 12ch; margin-top: 1.2rem;
      font-size: clamp(3.15rem, 13vw, 7.8rem);
      line-height: .88; letter-spacing: -.075em;
      text-wrap: balance;
    }
    .gradient-text {
      background: linear-gradient(115deg, var(--paper) 8%, var(--accent) 48%, var(--violet) 76%, var(--gold));
      -webkit-background-clip: text; background-clip: text; color: transparent;
    }
    .lead { max-width: 38rem; margin-top: 1.35rem; color: #c5c3cf; font-size: clamp(1.02rem, 2.5vw, 1.25rem); }
    .actions { display: flex; flex-wrap: wrap; gap: .85rem; margin-top: 1.7rem; }
    .btn {
      display: inline-flex; align-items: center; justify-content: center;
      min-height: 52px; padding: 0 1.25rem; border-radius: 14px;
      border: 1px solid var(--line); text-decoration: none;
      font-weight: 750; letter-spacing: -.01em;
    }
    .btn-primary { background: var(--accent); color: #05070a; border-color: transparent; box-shadow: 0 16px 44px color-mix(in srgb, var(--accent) 24%, transparent); }
    .btn-secondary { background: rgba(255,255,255,.035); color: var(--paper); backdrop-filter: blur(14px); }
    .scene-shell {
      position: relative; isolation: isolate;
      min-height: 360px; overflow: hidden;
      border: 1px solid var(--line); border-radius: 26px;
      background:
        linear-gradient(rgba(255,255,255,.035) 1px, transparent 1px),
        linear-gradient(90deg, rgba(255,255,255,.035) 1px, transparent 1px),
        radial-gradient(circle at 50% 45%, color-mix(in srgb, var(--accent) 22%, transparent), transparent 54%);
      background-size: 34px 34px, 34px 34px, auto;
      box-shadow: inset 0 1px rgba(255,255,255,.08), 0 28px 80px rgba(0,0,0,.42);
    }
    #scene { position: absolute; inset: 0; width: 100%; height: 100%; display: block; }
    .fallback-orb {
      position: absolute; inset: 50% auto auto 50%; width: 210px; height: 210px;
      transform: translate(-50%, -50%); border-radius: 50%;
      background: radial-gradient(circle at 35% 25%, #fff, var(--accent) 18%, var(--violet) 48%, #08090d 72%);
      box-shadow: 0 0 75px color-mix(in srgb, var(--accent) 42%, transparent);
      animation: float 5s ease-in-out infinite;
    }
    .webgl-ready .fallback-orb { display: none; }
    .scene-label {
      position: absolute; left: 1rem; bottom: 1rem; z-index: 2;
      padding: .55rem .75rem; border: 1px solid var(--line); border-radius: 10px;
      background: rgba(6,7,10,.72); color: #d7d5df; font-size: .72rem; letter-spacing: .08em;
      text-transform: uppercase; backdrop-filter: blur(12px);
    }
    .proofs {
      display: grid; grid-template-columns: repeat(3, 1fr);
      border-block: 1px solid var(--line); margin-bottom: 5.5rem;
    }
    .proof { padding: 1.35rem .8rem; text-align: center; border-right: 1px solid var(--line); }
    .proof:last-child { border-right: 0; }
    .proof strong { display: block; font-size: clamp(1.45rem, 5vw, 2.25rem); color: var(--accent); }
    .proof span { color: var(--muted); font-size: .78rem; }
    .section-head { max-width: 760px; margin-bottom: 2rem; }
    .kicker { color: var(--accent); font-size: .78rem; font-weight: 800; letter-spacing: .14em; text-transform: uppercase; }
    h2 { margin-top: .55rem; font-size: clamp(2.25rem, 8vw, 4.8rem); line-height: .98; letter-spacing: -.055em; text-wrap: balance; }
    .value-grid { display: grid; gap: 1rem; }
    .value-card {
      padding: 1.35rem; border: 1px solid var(--line); border-radius: 20px;
      background: var(--glass); backdrop-filter: blur(18px);
      box-shadow: inset 0 1px rgba(255,255,255,.06);
    }
    .value-card span { color: var(--accent); font-size: .76rem; letter-spacing: .14em; }
    .value-card h3 { margin-top: 1.5rem; font-size: 1.35rem; }
    .value-card p { margin-top: .55rem; color: var(--muted); }
    .cta-block {
      margin: 5.5rem 0; padding: 2rem;
      border: 1px solid var(--line); border-radius: 28px;
      background:
        linear-gradient(125deg, color-mix(in srgb, var(--accent) 15%, transparent), transparent 54%),
        rgba(255,255,255,.035);
    }
    .cta-block h2 { max-width: 13ch; font-size: clamp(2.25rem, 8vw, 4.2rem); }
    .cta-block p { max-width: 34rem; margin-top: 1rem; color: var(--muted); }
    footer {
      display: flex; flex-wrap: wrap; justify-content: space-between; gap: 1rem;
      padding: 2.2rem 0 3rem; border-top: 1px solid var(--line);
      color: var(--muted); font-size: .82rem;
    }
    @keyframes float { 50% { transform: translate(-50%, -56%) scale(1.03); } }
    @media (min-width: 760px) {
      .page-shell { width: min(1180px, calc(100% - 4rem)); }
      .hero { grid-template-columns: 1.05fr .95fr; min-height: calc(100svh - 76px); }
      .scene-shell { min-height: 560px; }
      .value-grid { grid-template-columns: repeat(3, 1fr); }
      .cta-block { display: flex; align-items: flex-end; justify-content: space-between; gap: 2rem; padding: 3.25rem; }
    }
    @media (prefers-reduced-motion: reduce) {
      html { scroll-behavior: auto; }
      .fallback-orb { animation: none; }
    }
  </style>
</head>
<body>
  <header class="page-shell">
    <div class="brand">__LOGO__<span>__BRAND__</span></div>
    <a class="header-link" href="#offres">Découvrir ↓</a>
  </header>
  <main class="page-shell">
    <section class="hero">
      <div>
        <div class="eyebrow">Expérience 3D premium</div>
        <h1><span class="gradient-text">__BRAND__</span></h1>
        <p class="lead">__TAGLINE__ — __ACTIVITY__</p>
        <div class="actions">
          <a class="btn btn-primary" href="https://wa.me/?text=Bonjour%20je%20souhaite%20un%20devis%20Studio%203D" target="_blank" rel="noreferrer">Demander un devis</a>
          <a class="btn btn-secondary" href="#offres">Voir les possibilités</a>
        </div>
      </div>
      <div class="scene-shell" aria-label="Scène 3D interactive">
        <canvas id="scene"></canvas>
        <div class="fallback-orb" aria-hidden="true"></div>
        <span class="scene-label">Déplacez votre pointeur</span>
      </div>
    </section>

    <section class="proofs" aria-label="Indicateurs">
      <div class="proof"><strong>3D</strong><span>Immersion native</span></div>
      <div class="proof"><strong>100%</strong><span>Responsive</span></div>
      <div class="proof"><strong>1</strong><span>Expérience mémorable</span></div>
    </section>

    <section id="offres">
      <div class="section-head">
        <span class="kicker">Design · Motion · Conversion</span>
        <h2>Une présence digitale qui laisse une empreinte.</h2>
      </div>
      <div class="value-grid">__CHAPTERS__</div>
    </section>

    <section class="cta-block">
      <div>
        <span class="kicker">Prêt à lancer ?</span>
        <h2>Transformons votre marque en expérience.</h2>
        <p>Une direction artistique claire, une scène 3D fluide et une interface pensée pour convertir sur mobile comme sur écran large.</p>
      </div>
      <a class="btn btn-primary" href="https://wa.me/?text=Bonjour%20je%20souhaite%20un%20devis%20Studio%203D" target="_blank" rel="noreferrer">Parler à 10JITAL</a>
    </section>
  </main>
  <footer class="page-shell">
    <span>__BRAND__ · Studio 3D</span>
    <span>Expérience conçue avec précision.</span>
  </footer>
  <script type="module">
    const canvas = document.getElementById('scene');
    try {
      const THREE = await import('https://unpkg.com/three@0.169.0/build/three.module.js');
      const renderer = new THREE.WebGLRenderer({ canvas, antialias: true, alpha: true });
      const mobileQuery = window.matchMedia('(max-width: 759px)');
      renderer.outputColorSpace = THREE.SRGBColorSpace;
      renderer.toneMapping = THREE.ACESFilmicToneMapping;
      renderer.toneMappingExposure = 1.15;

      const scene = new THREE.Scene();
      const camera = new THREE.PerspectiveCamera(43, 1, .1, 100);
      camera.position.set(0, .15, 6.2);

      const accent = new THREE.Color(__ACCENT_JS__);
      const group = new THREE.Group();
      scene.add(group);

      const knot = new THREE.Mesh(
        new THREE.TorusKnotGeometry(1.22, .34, 190, 34, 2, 3),
        new THREE.MeshPhysicalMaterial({
          color: accent,
          metalness: .82,
          roughness: .17,
          clearcoat: 1,
          clearcoatRoughness: .12,
          iridescence: .42,
          iridescenceIOR: 1.35,
          iridescenceThicknessRange: [100, 400]
        })
      );
      group.add(knot);

      const core = new THREE.Mesh(
        new THREE.IcosahedronGeometry(.48, 3),
        new THREE.MeshPhysicalMaterial({
          color: 0x09090d,
          metalness: .92,
          roughness: .1,
          clearcoat: 1,
          iridescence: .5
        })
      );
      group.add(core);

      const key = new THREE.PointLight(0xffffff, 34, 18);
      key.position.set(4.5, 4, 5);
      scene.add(key);
      const rim = new THREE.PointLight(0x8b5cf6, 28, 16);
      rim.position.set(-4, 1.5, -3);
      scene.add(rim);
      const fill = new THREE.PointLight(__ACCENT_JS__, 22, 15);
      fill.position.set(2.5, -3, 4);
      scene.add(fill);

      const particlePositions = new Float32Array(110 * 3);
      for (let i = 0; i < particlePositions.length; i += 3) {
        particlePositions[i] = (Math.random() - .5) * 11;
        particlePositions[i + 1] = (Math.random() - .5) * 8;
        particlePositions[i + 2] = (Math.random() - .5) * 7;
      }
      const particleGeo = new THREE.BufferGeometry();
      particleGeo.setAttribute('position', new THREE.BufferAttribute(particlePositions, 3));
      scene.add(new THREE.Points(
        particleGeo,
        new THREE.PointsMaterial({ color: 0xffffff, size: .025, transparent: true, opacity: .55 })
      ));

      const grid = new THREE.GridHelper(14, 18, 0x8b5cf6, 0x20212b);
      grid.position.y = -2.55;
      grid.material.opacity = .18;
      grid.material.transparent = true;
      scene.add(grid);

      const pointer = { x: 0, y: 0 };
      const target = { x: 0, y: 0 };
      const updatePointer = event => {
        const rect = canvas.getBoundingClientRect();
        pointer.x = ((event.clientX - rect.left) / rect.width - .5) * 2;
        pointer.y = ((event.clientY - rect.top) / rect.height - .5) * 2;
      };
      canvas.addEventListener('pointermove', updatePointer);
      canvas.addEventListener('pointerleave', () => { pointer.x = 0; pointer.y = 0; });
      canvas.addEventListener('touchmove', event => {
        if (event.touches[0]) updatePointer(event.touches[0]);
      }, { passive: true });

      const resize = () => {
        const rect = canvas.getBoundingClientRect();
        const pixelRatioLimit = mobileQuery.matches ? 1.5 : 2;
        renderer.setPixelRatio(Math.min(window.devicePixelRatio, pixelRatioLimit));
        renderer.setSize(rect.width, rect.height, false);
        camera.aspect = rect.width / Math.max(rect.height, 1);
        camera.updateProjectionMatrix();
      };
      window.addEventListener('resize', resize);
      resize();
      document.documentElement.classList.add('webgl-ready');

      const reducedMotion = window.matchMedia('(prefers-reduced-motion: reduce)').matches;
      const clock = new THREE.Clock();
      let animationFrame = 0;
      let visibleInViewport = true;
      let running = false;

      function animate() {
        animationFrame = 0;
        if (document.hidden || !visibleInViewport) {
          running = false;
          return;
        }

        const elapsed = clock.getElapsedTime();
        target.x += (pointer.x - target.x) * .045;
        target.y += (pointer.y - target.y) * .045;
        const motion = reducedMotion ? 0 : elapsed;
        group.rotation.y = motion * .16 + target.x * .28;
        group.rotation.x = motion * .07 + target.y * .18;
        knot.rotation.z = motion * .12;
        core.rotation.y = -motion * .22;
        grid.position.z = reducedMotion ? 0 : Math.sin(motion * .25) * .35;
        renderer.render(scene, camera);
        animationFrame = requestAnimationFrame(animate);
      }

      function startAnimation() {
        if (running || document.hidden || !visibleInViewport) return;
        running = true;
        animationFrame = requestAnimationFrame(animate);
      }

      document.addEventListener('visibilitychange', () => {
        if (document.hidden) {
          running = false;
          cancelAnimationFrame(animationFrame);
          animationFrame = 0;
        } else {
          startAnimation();
        }
      });

      const viewportObserver = new IntersectionObserver(entries => {
        visibleInViewport = entries[0].isIntersecting;
        if (visibleInViewport) {
          startAnimation();
        } else {
          running = false;
          cancelAnimationFrame(animationFrame);
          animationFrame = 0;
        }
      }, { threshold: 0 });
      viewportObserver.observe(canvas);

      startAnimation();
    } catch (error) {
      console.warn('WebGL indisponible, fallback visuel activé.', error);
      canvas.hidden = true;
    }
  </script>
</body>
</html>
""".replace("__BRAND__", safe_brand).replace("__TAGLINE__", safe_tagline).replace(
        "__ACTIVITY__", safe_activity
    ).replace("__ACCENT__", accent).replace("__LOGO__", logo_markup).replace(
        "__CHAPTERS__", chapter_markup
    ).replace("__ACCENT_JS__", json.dumps(accent))

    if not api_key:
        return {"index.html": fallback_html}

    prompt = (
        "Génère un site vitrine 3D complet en un seul fichier index.html. "
        "Direction artistique Dark Luxury & Futuriste: fond #06070a, accents violet/émeraude/or, "
        "typographie premium, cartes verre dépoli légères, boutons lisibles, mobile-first responsive. "
        "Ajoute un header minimaliste, hero asymétrique, bande de preuves, 3 cartes de valeur, "
        "CTA WhatsApp/devis, footer, scène Three.js avec éclairage key/rim/fill, reflets métalliques/"
        "iridescents contrôlés, orbite douce, réaction souris/tactile, grille perspective/particules "
        "et fallback CSS si WebGL échoue. Aucun voile sombre sur les médias. "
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
