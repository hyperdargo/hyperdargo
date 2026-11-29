"""Generate the animated project cards in assets/cards/.

Run: python scripts/make_cards.py
GitHub strips inline styles from README HTML, so the cards are SVG images,
which keep their gradients, fonts and CSS animations when shown with <img>.
"""
from html import escape
from pathlib import Path

OUT = Path(__file__).resolve().parents[1] / "assets" / "cards"
W, H = 460, 230
FONT = "'Segoe UI', Ubuntu, 'Helvetica Neue', Arial, sans-serif"
MONO = "'JetBrains Mono', Consolas, 'SFMono-Regular', Menlo, monospace"

CARDS = [
    ("dtgym", "DTGym", "AI gym platform", "#10B981", "NEW",
     ["React 19", "Fastify", "Kotlin"],
     ["AI coach that plans from the member's real routine",
      "Check-ins, streaks, water goals, per-muscle videos",
      "Member site, admin dashboard and an Android app"]),
    ("pericore", "PeriCore", "One hub. Every peripheral.", "#F97316", "RUST",
     ["Rust", "Windows", "5 MB"],
     ["Replaces 136 MB vendor apps with one tiny .exe",
      "Opens in ~0.2 s, sits in the tray at ~13 MB RAM",
      "Live battery % per device, settings in one window"]),
    ("adventure", "DTEmpire Adventure", "Multiplayer card RPG", "#EAB308", "LIVE",
     ["TypeScript", "Node", "SQLite", "PWA"],
     ["100-floor tower and a 20-chapter story",
      "Roguelite dungeon, pets, fusing and forging",
      "Real-time PvP, installs as an app"]),
    ("switchforge", "SwitchForge", "One endpoint. Limitless intelligence.", "#C99B3D", "API",
     ["React", "Node 22", "Cloudflare R2"],
     ["OpenAI-compatible /v1 model gateway",
      "Free and premium routing behind one key",
      "OTP signup, expiring keys, usage accounting"]),
    ("disaster", "Nature Disaster Alert", "Live early-warning map", "#EF4444", "LIVE",
     ["TypeScript", "Java", "Docker"],
     ["Hazards near you, distance computed in-browser",
      "Impact figures down to district level",
      "One-tap emergency numbers, works offline"]),
    ("aiplugin", "DTEmpire AI Plugin", "AI game master + anti-cheat", "#22D3EE", "JAVA",
     ["Java 17", "Paper 1.21", "SQLite"],
     ["Honeypot KillAura trap, reach/speed/x-ray checks",
      "AI-run server events and per-player daily quests",
      "Discord ban cards with an appeal flow"]),
    ("homeserver", "Homeserver Ops", "Homelab control center", "#A3E635", "OPS",
     ["Python", "Flask", "Docker"],
     ["Sub-millisecond cached telemetry",
      "Docker, SMART thermals and journal triage",
      "Zero-recon UI with a sandboxed AI guest chat"]),
    ("dtempire", "DTEmpire v2", "Discord bot & automation engine", "#5865F2", "v2.6.9",
     ["Node 18", "Discord.js", "54+ commands"],
     ["AI chat, image and video generation",
      "Moderation, economy, tickets, auto-rooms",
      "Music player and YouTube alerts"]),
    ("claudeskills", "Claude Skills & Master Prompt", "Toolkit for Claude Code", "#7C3AED", "AI",
     ["333 skills", "9 plugins", "10 web effects"],
     ["Curated skills with a safe, non-overwriting installer",
      "Signature web-effects plugin and marketplace",
      "Master engineering prompt v3.1"]),
    ("alluva", "Alluva", "Movies, TV and anime in one place", "#00F0FF", "LIVE",
     ["Node", "Express", "TMDB / AniList"],
     ["Unified catalog across many sources",
      "Indexer search with automated catalog sync",
      "Glassmorphic UI with native VLC hand-off"]),
]


def tag_row(tags, accent, y):
    x, parts = 28, []
    for t in tags:
        w = 14 + len(t) * 7.2
        parts.append(
            f'<rect x="{x}" y="{y}" width="{w:.0f}" height="22" rx="11" fill="{accent}" fill-opacity=".14" stroke="{accent}" stroke-opacity=".55"/>'
            f'<text x="{x + w / 2:.0f}" y="{y + 15}" text-anchor="middle" class="tag">{escape(t)}</text>')
        x += w + 8
    return "".join(parts)


def card(slug, title, subtitle, accent, badge, tags, lines):
    bw = 16 + len(badge) * 7.5
    body = "".join(
        f'<g>'
        f'<circle cx="34" cy="{148 + i * 22}" r="2.5" fill="{accent}"/>'
        f'<text x="44" y="{152 + i * 22}" class="body">{escape(l)}</text></g>'
        for i, l in enumerate(lines))
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" aria-label="{escape(title)}: {escape(subtitle)}">
<title>{escape(title)}: {escape(subtitle)}</title>
<defs>
  <linearGradient id="bg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#0F172A"/><stop offset="1" stop-color="#1E293B"/></linearGradient>
  <linearGradient id="edge" x1="0" y1="0" x2="1" y2="0">
    <stop offset="0" stop-color="{accent}" stop-opacity="0"/><stop offset=".5" stop-color="{accent}"/><stop offset="1" stop-color="{accent}" stop-opacity="0"/>
  </linearGradient>
  <radialGradient id="glow" cx="1" cy="0" r="1"><stop offset="0" stop-color="{accent}" stop-opacity=".28"/><stop offset=".6" stop-color="{accent}" stop-opacity="0"/></radialGradient>
  <clipPath id="c"><rect width="{W}" height="{H}" rx="16"/></clipPath>
</defs>
<style>
  .title {{ font: 700 22px {FONT}; fill: #F8FAFC; }}
  .sub   {{ font: 600 13px {FONT}; fill: {accent}; }}
  .body  {{ font: 400 12.5px {FONT}; fill: #CBD5E1; }}
  .tag   {{ font: 600 11px {MONO}; fill: #E2E8F0; }}
  .badge {{ font: 700 10.5px {MONO}; fill: #0F172A; letter-spacing: .5px; }}
  .sweep {{ animation: sweep 5s cubic-bezier(.65,0,.35,1) infinite; }}
  .pulse {{ animation: pulse 2.4s ease-in-out infinite; transform-origin: center; transform-box: fill-box; }}
  @keyframes sweep {{ 0% {{ transform: translateX(-{W}px); }} 60%,100% {{ transform: translateX({W}px); }} }}
  @keyframes pulse {{ 0%,100% {{ opacity: .35; transform: scale(1); }} 50% {{ opacity: 0; transform: scale(1.6); }} }}
  @media (prefers-reduced-motion: reduce) {{
    .sweep {{ animation: none; opacity: 0; }} .pulse {{ animation: none; opacity: 0; }}
  }}
</style>
<g clip-path="url(#c)">
  <rect width="{W}" height="{H}" fill="url(#bg)"/>
  <rect width="{W}" height="{H}" fill="url(#glow)"/>
  <rect x="0" y="0" width="4" height="{H}" fill="{accent}"/>
  <rect class="sweep" x="0" y="0" width="{W}" height="2" fill="url(#edge)"/>
  <path d="M{W - 70} {H} l70 -70 v70z" fill="{accent}" fill-opacity=".07"/>
</g>
<rect x=".5" y=".5" width="{W - 1}" height="{H - 1}" rx="15.5" fill="none" stroke="#334155"/>
<g>
  <text x="28" y="46" class="title">{escape(title)}</text>
  <text x="28" y="68" class="sub">{escape(subtitle)}</text>
</g>
<rect class="pulse" x="{W - 24 - bw:.0f}" y="26" width="{bw:.0f}" height="20" rx="10" fill="{accent}"/>
<rect x="{W - 24 - bw:.0f}" y="26" width="{bw:.0f}" height="20" rx="10" fill="{accent}"/>
<text x="{W - 24 - bw / 2:.0f}" y="40" text-anchor="middle" class="badge">{escape(badge)}</text>
{tag_row(tags, accent, 88)}
{body}
</svg>
'''


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    for c in CARDS:
        (OUT / f"{c[0]}.svg").write_text(card(*c), encoding="utf-8")
    print(f"Wrote {len(CARDS)} cards to {OUT}")


if __name__ == "__main__":
    main()
