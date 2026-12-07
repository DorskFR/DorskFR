import html
import pathlib
import re

ROOT = pathlib.Path(__file__).resolve().parent.parent
PROJECTS = [
    ("yt", "YouTrack CLI for coding agents"),
    ("scli", "Slack CLI for coding agents"),
    ("shop", "Search Japanese shops"),
    ("cssdiff", "Diff the computed CSS of two sites"),
    ("cctui", "Control plane for agent sessions"),
    ("yubisashi", "Point at UI, the agent gets the source"),
    ("hmm", "Drop-in feedback widget with screenshots"),
    ("journey", "Record once, replay as test, tour or video"),
    ("violet", "Drop documents, get them filed"),
    ("shirabe", "Media metadata APIs, self-hosted"),
    ("hoshizora", "Codebase as a 3D graph"),
    ("tegata", "mTLS client certs for your devices"),
    ("tsumikit", "Svelte 5 UI kit, 31 themes"),
    ("kakehashi", "Real Svelte 5 components inside React"),
]


def wrap(text, width=16):
    lines, cur = [], ""
    for word in text.split():
        if cur and len(cur) + 1 + len(word) > width:
            lines.append(cur)
            cur = word
        else:
            cur = f"{cur} {word}".strip()
    return lines + [cur]


def card(name, desc):
    icon = (ROOT / "assets" / f"{name}.svg").read_text().strip()
    inner = re.sub(r"^<svg[^>]*>|</svg>$", "", icon)
    text = "".join(
        f'<text x="54" y="{100 + i * 14}" font-size="11" fill="#9198a1" text-anchor="middle">{html.escape(line)}</text>'
        for i, line in enumerate(wrap(desc))
    )
    return (
        '<svg xmlns="http://www.w3.org/2000/svg" width="108" height="148" viewBox="0 0 108 148" '
        'font-family="-apple-system,Segoe UI,Helvetica,Arial,sans-serif">'
        '<rect x="0.5" y="0.5" width="107" height="147" rx="8" fill="#151b23" stroke="#3d444d"/>'
        f'<svg x="34" y="12" width="40" height="40" viewBox="0 0 32 32">{inner}</svg>'
        f'<text x="54" y="76" font-size="14" font-weight="600" fill="#4493f8" text-anchor="middle">{name}</text>'
        f"{text}</svg>\n"
    )


def main():
    links = []
    for name, desc in PROJECTS:
        (ROOT / "assets" / "cards" / f"{name}.svg").write_text(card(name, desc))
        links.append(
            f'<a href="https://github.com/DorskFR/{name}"><img src="assets/cards/{name}.svg" '
            f'width="108" height="148" alt="{name}: {html.escape(desc)}"/></a>'
        )
    readme = '<p align="center">\n' + "\n".join(links) + "\n</p>\n"
    (ROOT / "README.md").write_text(readme)


if __name__ == "__main__":
    main()
