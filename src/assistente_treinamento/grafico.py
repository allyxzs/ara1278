"""Deterministic SVG chart from demo items."""

def svg(items):
    parts = ['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 900 500">',
             '<rect width="900" height="500" fill="#120a24"/>',
             '<text x="40" y="48" font-family="sans-serif" font-size="28" font-weight="bold" fill="#f5f3ff">ARA 1278 — Internal Training Assistant</text>']
    for i, it in enumerate(items[:6]):
        y = 84 + i * 62
        w = min(520, round(it["score"] * 5.2))
        name = it["name"][:44].replace("&", "&amp;")
        parts.append(f'<text x="40" y="{y}" font-family="sans-serif" font-size="17" fill="#c3b8e8">{name}</text>')
        parts.append(f'<rect x="40" y="{y + 8}" width="520" height="16" rx="8" fill="#ffffff22"/>')
        parts.append(f'<rect x="40" y="{y + 8}" width="{w}" height="16" rx="8" fill="#c4b5fd"/>')
        parts.append(f'<text x="580" y="{y + 22}" font-family="sans-serif" font-size="18" font-weight="bold" fill="#c4b5fd">{it["score"]:.1f}</text>')
    parts.append("</svg>")
    return "\n".join(parts) + "\n"
