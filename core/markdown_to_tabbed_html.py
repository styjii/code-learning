"""
markdown_to_tabbed_html.py
==========================

Convertit un fichier Markdown en HTML structuré pour les pages de cours.

Structure produite
------------------
::

    <div class="doc" data-sections="N">
      <header class="doc-hero">      <- titre du document + texte d'introduction (optionnel)
      <ul class="tab-bar">           <- une entrée par section (omis s'il n'y a qu'une section)
      <div class="tab-content" id="…" role="tabpanel" data-label="…">
        <h1 class="section-title">…</h1> …
      </div>
      …
    </div>

Règles
------
- Le titre du document est soit le premier ``<h1>`` d'un bloc ``<div align="center">``,
  soit un ``<h1>`` unique, soit un premier ``<h1>`` suivi de sections ``<h2>``.
- Chaque ``<h1>`` restant devient une section ; s'il n'y en a pas, chaque ``<h2>`` en devient une.
- Le contenu situé avant la première section devient une section « Présentation ».
- Les titres reçoivent un identifiant de type GitHub (``1-introduction``) : les liens de
  sommaire écrits en Markdown (``[Intro](#1-introduction)``) fonctionnent donc tels quels.

Dépendances : ``markdown``, ``beautifulsoup4``, ``pygments``.
"""

import re
import unicodedata
from pathlib import Path
from typing import List, Optional, Set, Union

import markdown
from bs4 import BeautifulSoup, NavigableString, Tag
from markdown.extensions.extra import ExtraExtension
from markdown.extensions.fenced_code import FencedCodeExtension
from markdown.extensions.tables import TableExtension

from core.highlighted_code_extension import CodeHiliteWithLanguage

# À incrémenter quand le format du HTML produit change : les pages en base sont régénérées.
CONVERTER_VERSION = "6"

_NON_SLUG_CHARS = re.compile(r"[^\w\s-]", re.UNICODE)
_SPACES = re.compile(r"\s")


def slugify(text: str, separator: str = "-") -> str:
    """Identifiant façon GitHub : minuscules, ponctuation et emojis retirés, espaces -> tirets."""
    text = _NON_SLUG_CHARS.sub("", text.strip().lower())
    return _SPACES.sub(separator, text) or "section"


def _toc_slugify(value: str, separator: str) -> str:
    return slugify(value, separator)


# Encadrés : une citation dont la première ligne est un libellé en gras (« > **Attention.** … »)
# devient un encadré typé. Les règles sont testées dans l'ordre, sur le libellé sans accent ni casse.
_CALLOUT_RULES = [
    (re.compile(r"^(exemple|cas pratique|demo)"), "example"),
    (re.compile(r"^(definition|analogie|equivalence|vocabulaire|terminologie)"), "definition"),
    (re.compile(r"^(astuce|bonne pratique|conseil|bon reflexe|recommandation|a faire)"), "tip"),
    (re.compile(r"^(securite|faille|risque)"), "security"),
    (re.compile(r"^(danger|erreur|interdit|jamais|a eviter|retire|supprime|deprecie|obsolete)"), "danger"),
    (re.compile(r"^(attention|piege|avertissement|warning|prudence|limite)"), "warning"),
    (re.compile(r"^(important|a retenir|regle|retenir|essentiel|a savoir|en resume)"), "important"),
    (re.compile(r"^(version|note de version|a jour|aujourd|mise a jour|nouveaute|disponible)"), "version"),
]
_DEFAULT_CALLOUT = "note"
_TASK_MARK = re.compile(r"^\s*\[([ xX])\]\s+")


def _fold(text: str) -> str:
    """Minuscules sans accents ni ponctuation initiale (« À éviter. » -> « a eviter »)."""
    decomposed = unicodedata.normalize("NFD", text.strip().lower())
    plain = "".join(c for c in decomposed if not unicodedata.combining(c))
    return re.sub(r"^[^a-z0-9]+", "", plain.replace("\u2019", "'"))


def callout_type(label: str) -> str:
    """Type d'encadré (note, tip, warning, danger, security, important, definition, example, version)."""
    folded = _fold(label)
    for pattern, kind in _CALLOUT_RULES:
        if pattern.match(folded):
            return kind
    return _DEFAULT_CALLOUT


# Alertes GitHub : « > [!NOTE] » (NOTE, TIP, IMPORTANT, WARNING, CAUTION) -> type d'encadré + libellé.
_GITHUB_ALERTS = {
    "note": ("note", "Note"),
    "tip": ("tip", "Astuce"),
    "important": ("important", "Important"),
    "warning": ("warning", "Attention"),
    "caution": ("danger", "Danger"),
}
_GITHUB_ALERT_MARK = re.compile(r"^\s*\[!(note|tip|important|warning|caution)\][ \t]*\n?", re.IGNORECASE)


def _convert_github_alert(soup: BeautifulSoup, paragraph: Tag) -> Optional[str]:
    """Transforme le marqueur « [!NOTE] » d'un paragraphe en libellé en gras ; retourne le type d'encadré."""
    first = next((c for c in paragraph.contents if not (isinstance(c, NavigableString) and not c.strip())), None)
    if not isinstance(first, NavigableString):
        return None
    match = _GITHUB_ALERT_MARK.match(str(first))
    if not match:
        return None
    kind, label = _GITHUB_ALERTS[match.group(1).lower()]
    strong = soup.new_tag("strong")
    strong.string = label
    first.replace_with(NavigableString(str(first)[match.end():]))
    paragraph.insert(0, strong)
    return kind


def _decorate_callouts(soup: BeautifulSoup) -> None:
    """Ajoute les classes ``callout callout-<type>`` aux citations introduites par un libellé en gras."""
    for quote in soup.find_all("blockquote"):
        first = next((c for c in quote.children if isinstance(c, Tag)), None)
        if first is None or first.name != "p":
            continue
        alert_kind = _convert_github_alert(soup, first)
        if alert_kind is not None:
            quote["class"] = (quote.get("class") or []) + ["callout", f"callout-{alert_kind}"]
            quote["data-callout"] = alert_kind
            first.find("strong")["class"] = ["callout-label"]
            continue
        lead = next((c for c in first.contents if not (isinstance(c, NavigableString) and not c.strip())), None)
        if not isinstance(lead, Tag) or lead.name != "strong":
            continue
        kind = callout_type(lead.get_text())
        quote["class"] = (quote.get("class") or []) + ["callout", f"callout-{kind}"]
        quote["data-callout"] = kind
        lead["class"] = (lead.get("class") or []) + ["callout-label"]


# Libellés de langage affichés dans l'en-tête des blocs de code (même table que CodeBlockUtils.js)
_CODE_LABELS = {
    "js": "JavaScript", "javascript": "JavaScript", "ts": "TypeScript", "typescript": "TypeScript",
    "py": "Python", "python": "Python", "pycon": "Python", "html": "HTML", "css": "CSS", "json": "JSON",
    "php": "PHP", "c": "C", "cpp": "C++", "sql": "SQL", "yaml": "YAML", "yml": "YAML", "xml": "XML",
    "bash": "Terminal", "sh": "Terminal", "shell": "Terminal", "console": "Terminal", "powershell": "PowerShell",
    "django": "Django", "jinja": "Jinja", "diff": "Diff", "md": "Markdown", "markdown": "Markdown",
    "text": "Texte", "txt": "Texte", "ini": "INI", "toml": "TOML", "scss": "SCSS", "java": "Java",
}
_LANG_CLASS = re.compile(r"language-([\w+#-]+)")
_COPY_ICON = (
    '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" '
    'stroke-linejoin="round" aria-hidden="true"><rect x="9" y="9" width="11" height="11" rx="2"/>'
    '<path d="M5 15V5a2 2 0 0 1 2-2h10"/></svg>'
)


def _code_label(code: Tag) -> str:
    match = _LANG_CLASS.search(" ".join(code.get("class") or []))
    if not match:
        return "Texte"
    lang = match.group(1).lower()
    return _CODE_LABELS.get(lang, lang[:1].upper() + lang[1:])


def _decorate_code_blocks(soup: BeautifulSoup) -> None:
    """
    Enveloppe chaque ``<pre>`` dans ``div.code-block`` et lui donne son en-tête (langage + bouton Copier).

    Rendu côté serveur : le bloc a sa forme définitive dès le premier affichage, sans saut de mise
    en page quand le JavaScript démarre (CodeBlockUtils.js ne fait plus que brancher le bouton).
    """
    for pre in soup.find_all("pre"):
        if pre.find_parent(class_="code-block"):
            continue
        code = pre.find("code") or pre

        host = pre.parent
        if host is None or "codehilite" not in (host.get("class") or []):
            host = soup.new_tag("div")
            pre.replace_with(host)
            host.append(pre)
        host["class"] = (host.get("class") or []) + ["code-block"]

        header = soup.new_tag("div", **{"class": "code-header"})
        label = soup.new_tag("span", **{"class": "code-lang"})
        label.string = _code_label(code)
        button = soup.new_tag("button", type="button", **{"class": "copy-button"})
        button.append(BeautifulSoup(_COPY_ICON, "html.parser"))
        text = soup.new_tag("span")
        text.string = "Copier"
        button.append(text)
        actions = soup.new_tag("div", **{"class": "code-actions"})
        actions.append(button)
        header.append(label)
        header.append(actions)
        host.insert(host.contents.index(pre), header)


def _decorate_task_lists(soup: BeautifulSoup) -> None:
    """Transforme ``- [ ] texte`` / ``- [x] texte`` en cases à cocher (non mémorisées)."""
    for item in soup.find_all("li"):
        holder = item.find("p", recursive=False) or item
        first = next((c for c in holder.contents if not (isinstance(c, NavigableString) and not c.strip())), None)
        if not isinstance(first, NavigableString):
            continue
        match = _TASK_MARK.match(str(first))
        if not match:
            continue

        first.replace_with(NavigableString(str(first)[match.end():]))
        box = soup.new_tag("input", type="checkbox", **{"class": "task-box"})
        box["aria-label"] = (item.get_text(" ", strip=True)[:80] or "Élément de liste")
        if match.group(1).lower() == "x":
            box["checked"] = "checked"
        holder.insert(0, box)

        item["class"] = (item.get("class") or []) + ["task-item"]

    # Une liste n'est une « liste de tâches » que si tous ses éléments le sont
    # (Python-Markdown fusionne parfois des listes voisines en une seule).
    for lst in soup.find_all(["ul", "ol"]):
        items = lst.find_all("li", recursive=False)
        if items and all("task-item" in (li.get("class") or []) for li in items):
            lst["class"] = (lst.get("class") or []) + ["task-list"]


# Extensions GitHub que Python-Markdown ne connaît pas : ~~barré~~ et liens automatiques (https://…).
_INLINE_EXTRAS = re.compile(
    r"~~(?P<del>(?=\S)[^~\n]+?(?<=\S))~~|(?<![\w/@=\"'])(?P<url>https?://[^\s<>\"'`]+)"
)
_SKIP_INLINE_IN = {"code", "pre", "a", "kbd", "script", "style", "samp"}
_URL_TRAILING = ".,;:!?*_"


def _split_url(url: str):
    """Retire la ponctuation finale d'une URL (point de phrase, parenthèse fermante non appariée)."""
    tail = ""
    while url and (url[-1] in _URL_TRAILING or (url[-1] == ")" and url.count(")") > url.count("("))):
        tail = url[-1] + tail
        url = url[:-1]
    return url, tail


def _decorate_inline_extras(soup: BeautifulSoup) -> None:
    """Applique le texte barré et les liens automatiques hors code, liens et blocs préformatés."""
    for node in list(soup.find_all(string=True)):
        if not isinstance(node, NavigableString) or type(node) is not NavigableString:
            continue  # commentaires, CDATA…
        if ("~~" not in node and "http" not in node) or any(p.name in _SKIP_INLINE_IN for p in node.parents):
            continue

        parts, cursor, text = [], 0, str(node)
        for match in _INLINE_EXTRAS.finditer(text):
            if match.group("del") is not None:
                element = soup.new_tag("del")
                element.string = match.group("del")
                trailing = ""
            else:
                url, trailing = _split_url(match.group("url"))
                if not url or url.endswith("://"):
                    continue
                element = soup.new_tag("a", href=url)
                element.string = url
            parts.append(NavigableString(text[cursor:match.start()]))
            parts.append(element)
            cursor = match.end() - len(trailing)
        if not parts:
            continue
        parts.append(NavigableString(text[cursor:]))
        for part in reversed(parts):
            node.insert_after(part)
        node.extract()


class _TabTransformer:
    """Transforme le HTML brut en documents à sections (voir l'en-tête du module)."""

    LEAD_TAGS = {"p", "blockquote"}

    # ---- helpers -------------------------------------------------------
    @staticmethod
    def _tags(parent: Tag) -> List[Tag]:
        return [child for child in parent.children if isinstance(child, Tag)]

    @staticmethod
    def _trim_rules(nodes: List[Tag]) -> List[Tag]:
        """Retire les <hr> en début et fin de section."""
        while nodes and nodes[0].name == "hr":
            nodes.pop(0)
        while nodes and nodes[-1].name == "hr":
            nodes.pop()
        return nodes

    @staticmethod
    def _unique(candidate: str, used: Set[str]) -> str:
        slug, n = candidate, 1
        while slug in used:
            slug = f"{candidate}-{n}"
            n += 1
        used.add(slug)
        return slug

    def _find_hero(self, nodes: List[Tag]) -> Optional[Tag]:
        """Bloc <div class="doc-center"> contenant le titre, situé avant tout <h1> de premier niveau."""
        for node in nodes:
            if node.name == "h1":
                return None
            if node.name == "div" and "doc-center" in (node.get("class") or []) \
                    and node.find("h1", recursive=False):
                return node
        return None

    def _is_title_h1(self, nodes: List[Tag]) -> bool:
        """Le premier <h1> est un titre (et non une section) s'il est seul ou suivi de sections <h2>."""
        h1_positions = [i for i, n in enumerate(nodes) if n.name == "h1"]
        if not h1_positions:
            return False
        if len(h1_positions) == 1:
            return True
        between = nodes[h1_positions[0] + 1:h1_positions[1]]
        return any(n.name == "h2" for n in between)

    # ---- transformation ------------------------------------------------
    def transform(self, html: str) -> str:
        soup = BeautifulSoup(html, "html.parser")
        nodes = self._tags(soup)
        if not nodes:
            return html

        used_ids: Set[str] = {t["id"] for t in soup.find_all(id=True)}

        _decorate_inline_extras(soup)
        _decorate_callouts(soup)
        _decorate_task_lists(soup)
        _decorate_code_blocks(soup)

        # 1. Titre du document + introduction
        title: Optional[Tag] = None
        lead: List[Tag] = []
        hero_div = self._find_hero(nodes)
        if hero_div is not None:
            title = hero_div.find("h1", recursive=False)
            lead = [t for t in self._tags(hero_div) if t is not title]
            nodes.remove(hero_div)
        elif self._is_title_h1(nodes):
            idx = next(i for i, n in enumerate(nodes) if n.name == "h1")
            title = nodes.pop(idx)
            while idx < len(nodes) and nodes[idx].name in self.LEAD_TAGS:
                lead.append(nodes.pop(idx))

        # 2. Niveau de découpage en sections
        tab_level = "h1" if any(n.name == "h1" for n in nodes) else "h2"

        preamble: List[Tag] = []
        sections: List[dict] = []
        for node in nodes:
            if node.name == tab_level:
                sections.append({"heading": node, "nodes": []})
            elif sections:
                sections[-1]["nodes"].append(node)
            else:
                preamble.append(node)

        preamble = self._trim_rules(preamble)
        if preamble and sections:
            heading = soup.new_tag(tab_level)
            heading.string = "Présentation"
            sections.insert(0, {"heading": heading, "nodes": preamble, "synthetic": True})
        elif preamble:
            heading = soup.new_tag("h1")
            heading.string = title.get_text(strip=True) if title else "Contenu"
            sections.append({"heading": heading, "nodes": preamble, "synthetic": True, "hide_heading": True})

        # 3. Construction du résultat
        doc = soup.new_tag("div", **{"class": "doc"})
        doc["data-sections"] = str(len(sections))

        if title is not None or lead:
            hero = soup.new_tag("header", **{"class": "doc-hero"})
            if title is not None:
                title.attrs = {"class": "doc-title"}
                hero.append(title)
            for el in lead:
                hero.append(el.extract())
            doc.append(hero)

        tab_list = soup.new_tag("ul", **{"class": "tab-bar", "role": "tablist"})
        panels: List[Tag] = []

        for index, section in enumerate(sections):
            heading: Tag = section["heading"]
            label = heading.get_text(" ", strip=True)
            existing = heading.get("id")
            if existing and not section.get("synthetic"):
                used_ids.discard(existing)
                section_id = self._unique(existing, used_ids)
            else:
                section_id = self._unique(slugify(label), used_ids)

            panel = soup.new_tag("div", **{"class": "tab-content", "id": section_id, "role": "tabpanel"})
            panel["data-label"] = label

            if not section.get("hide_heading"):
                heading.attrs = {"class": "section-title"}
                panel.append(heading.extract() if heading.parent else heading)
            for el in self._trim_rules(section["nodes"]):
                panel.append(el.extract())
            panels.append(panel)

            item = soup.new_tag("li", **{"class": "tab-item", "aria-selected": str(index == 0).lower()})
            link = soup.new_tag("a", href=f"#{section_id}", **{
                "aria-controls": section_id, "class": "tab-link", "role": "tab",
            })
            link.string = label
            item.append(link)
            tab_list.append(item)

        if len(panels) > 1:
            doc.append(tab_list)
        for panel in panels:
            doc.append(panel)
        return str(doc)


class MarkdownToTabbedHTML:
    """
    Convertit un fichier Markdown en HTML à sections.

    >>> converter = MarkdownToTabbedHTML("README.md")
    >>> html = converter.convert()
    >>> converter.save("output.html")
    """

    _CENTER_DIV = re.compile(r'^<div align="center">[ \t]*$', re.MULTILINE)
    _BARE_DETAILS = re.compile(r"^<details>[ \t]*$", re.MULTILINE)

    def __init__(self, markdown_file_path: Union[str, Path]) -> None:
        self.markdown_file_path: Path = Path(markdown_file_path)
        self._tab_transformer = _TabTransformer()

    def _validate_file_exists(self) -> None:
        if not self.markdown_file_path.exists():
            raise FileNotFoundError(f"Fichier introuvable : {self.markdown_file_path}")

    def _read_markdown(self) -> str:
        self._validate_file_exists()
        return self.markdown_file_path.read_text(encoding="utf-8")

    def _prepare(self, text: str) -> str:
        """Active le Markdown à l'intérieur des blocs HTML (centrage, <details>)."""
        text = self._CENTER_DIV.sub('<div class="doc-center" markdown="1">', text)
        return self._BARE_DETAILS.sub('<details markdown="1">', text)

    def convert(self) -> str:
        """Markdown -> HTML avec coloration syntaxique, identifiants de titres et sections."""
        raw_html = markdown.markdown(
            self._prepare(self._read_markdown()),
            extensions=[
                ExtraExtension(),
                TableExtension(),
                FencedCodeExtension(),
                CodeHiliteWithLanguage(),
                "toc",
            ],
            extension_configs={"toc": {"slugify": _toc_slugify, "permalink": False}},
            tab_length=4,
        )
        return self._tab_transformer.transform(raw_html)

    def save(self, output_path: Optional[Union[str, Path]] = None) -> str:
        """Enregistre le HTML dans un fichier (par défaut à côté du .md)."""
        html_output = self.convert()
        target = Path(output_path) if output_path else self.markdown_file_path.with_suffix(".html")
        target.write_text(html_output, encoding="utf-8")
        return f"HTML enregistré : {target}"


if __name__ == "__main__":
    root_dir = Path(__file__).resolve().parent.parent
    input_md = root_dir / "language" / "topics" / "python.md"
    output_html = root_dir / "core" / "python.html"
    print(MarkdownToTabbedHTML(input_md).save(output_html))
