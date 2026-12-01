# Script de nettoyage automatique des balises HTML dans les descriptions produits
# Exécution locale ou serveur : python scripts/clean_html_descriptions.py
import os
import sys
import re
import html
import django

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, BASE_DIR)
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'onizouka.settings')
django.setup()

from shop.models import Product

HTML_TAG_RE = re.compile(r'<[a-zA-Z/][^>]*>')


def html_to_clean_text(text: str) -> str:
    if not text or not HTML_TAG_RE.search(text):
        return text

    s = text
    # Convert headings to clean standalone lines
    s = re.sub(r'<h[1-6][^>]*>\s*', '\n\n', s, flags=re.IGNORECASE)
    s = re.sub(r'\s*</h[1-6]>', '\n\n', s, flags=re.IGNORECASE)

    # Convert list items to clean bullet points
    s = re.sub(r'<li[^>]*>\s*', '\n• ', s, flags=re.IGNORECASE)
    s = re.sub(r'\s*</li>', '', s, flags=re.IGNORECASE)

    # Convert paragraphs and line breaks
    s = re.sub(r'<p[^>]*>\s*', '\n\n', s, flags=re.IGNORECASE)
    s = re.sub(r'\s*</p>', '\n\n', s, flags=re.IGNORECASE)
    s = re.sub(r'<br\s*/?>', '\n', s, flags=re.IGNORECASE)
    s = re.sub(r'</?(ul|ol)[^>]*>', '\n', s, flags=re.IGNORECASE)

    # Strip all remaining HTML tags (strong, b, em, span, div, etc.)
    s = re.sub(r'<[^>]+>', '', s)

    # Decode HTML entities (&amp;, &nbsp;, etc.)
    s = html.unescape(s)

    # Clean whitespace per line and collapse excessive blank lines
    lines = [re.sub(r'[ \t]+', ' ', line).strip() for line in s.splitlines()]
    cleaned = '\n'.join(lines)
    cleaned = re.sub(r'\n{3,}', '\n\n', cleaned)
    return cleaned.strip()


def main():
    updated = 0
    sample_printed = False

    for prod in Product.objects.all():
        changed = False
        if prod.description and HTML_TAG_RE.search(prod.description):
            new_desc = html_to_clean_text(prod.description)
            if not sample_printed:
                print("--- EXEMPLE APRÈS NETTOYAGE ---")
                print(new_desc)
                print("-------------------------------")
                sample_printed = True
            prod.description = new_desc
            changed = True

        if prod.short_description and HTML_TAG_RE.search(prod.short_description):
            prod.short_description = html_to_clean_text(prod.short_description)
            changed = True

        if changed:
            prod.save(update_fields=['description', 'short_description'])
            updated += 1

    remaining = sum(
        1 for p in Product.objects.all()
        if HTML_TAG_RE.search(p.description or '') or HTML_TAG_RE.search(p.short_description or '')
    )
    print(f"=== NETTOYAGE TERMINÉ : {updated} produits nettoyés | {remaining} restants avec HTML ===")


if __name__ == '__main__':
    main()
