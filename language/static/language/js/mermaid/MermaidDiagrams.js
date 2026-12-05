/**
 * Rendu des diagrammes Mermaid des cours.
 *
 * Le serveur (core/highlighted_code_extension.py) produit, pour chaque bloc « ```mermaid » :
 *
 *   <figure class="mermaid-figure" data-state="pending">
 *     <div class="mermaid-canvas"></div>          <- le diagramme SVG est dessiné ici
 *     <div class="code-block">…source…</div>      <- repli : source du diagramme (bouton « Code »)
 *   </figure>
 *
 * Ce module charge Mermaid.js (copie locale, static/vendor/mermaid/) uniquement quand un diagramme
 * approche de l'écran, puis le dessine avec les couleurs du thème clair ou sombre du site.
 * États de la figure (data-state) : pending -> loading -> rendered | error.
 */
const COLOR_HEX = /^#([\da-f]{3}|[\da-f]{6})$/i;

/* ---------- Couleurs ---------- */
const toRgb = (hex) => {
    const value = hex.length === 4 ? [...hex.slice(1)].map((c) => c + c).join("") : hex.slice(1);
    return [0, 2, 4].map((i) => parseInt(value.slice(i, i + 2), 16));
};
const toHex = (rgb) => `#${rgb.map((c) => Math.round(c).toString(16).padStart(2, "0")).join("")}`;

/** Mélange deux couleurs #rrggbb : `amount` = part de `top` (0 à 1). Mermaid ne lit pas color-mix(). */
const mix = (base, top, amount) => {
    const [a, b] = [toRgb(base), toRgb(top)];
    return toHex(a.map((channel, i) => channel + (b[i] - channel) * amount));
};

/** Valeur d'une variable CSS du thème (static/css/theme.css), ou `fallback` si elle n'est pas un #hex. */
const token = (name, fallback) => {
    const value = getComputedStyle(document.documentElement).getPropertyValue(name).trim();
    return COLOR_HEX.test(value) ? value : fallback;
};

/** Variables de thème Mermaid dérivées des couleurs du site : le diagramme suit le thème clair/sombre. */
function buildThemeVariables(dark) {
    const surface = token("--surface", dark ? "#151b23" : "#ffffff");
    const surface2 = token("--surface-2", dark ? "#1b222c" : "#f0f2f5");
    const surface3 = token("--surface-3", dark ? "#242c38" : "#e6e9ee");
    const text = token("--text", dark ? "#d3d9e3" : "#1c2432");
    const strong = token("--text-strong", dark ? "#f2f5fa" : "#0c1320");
    const muted = token("--muted", dark ? "#9aa6b8" : "#586577");
    const faint = token("--faint", dark ? "#6c7788" : "#8692a4");
    const border = token("--border", dark ? "#262e3a" : "#e1e5eb");
    const borderStrong = token("--border-strong", dark ? "#354052" : "#ccd3dd");

    const blue = token("--c-note", dark ? "#7ba5ff" : "#2a6bd8");
    const green = token("--c-tip", dark ? "#4cc38a" : "#1b8559");
    const amber = token("--c-warning", dark ? "#e5a53d" : "#b5620a");
    const red = token("--c-danger", dark ? "#f27384" : "#c5334a");
    const magenta = token("--c-important", dark ? "#f080b9" : "#b2337e");
    const cyan = token("--c-definition", dark ? "#47c4d1" : "#0e7a85");
    const violet = token("--c-example", dark ? "#ad9bf6" : "#6f55d0");

    // Catégories : 12 teintes bien distinctes (sections, parts de camembert, branches Git, mindmap…)
    const palette = [
        blue, green, amber, red, violet, cyan, magenta,
        mix(green, amber, 0.5), mix(amber, red, 0.5), mix(green, cyan, 0.5), mix(blue, violet, 0.5), mix(red, magenta, 0.5),
    ];
    const onFill = dark ? token("--bg", "#0d1117") : "#ffffff"; // texte lisible sur une teinte pleine
    const tint = (color, amount = dark ? 0.24 : 0.13) => mix(surface, color, amount);

    const variables = {
        darkMode: dark,
        background: surface,
        fontSize: "15px",
        textColor: text,
        lineColor: muted,
        titleColor: strong,
        edgeLabelBackground: surface,

        primaryColor: tint(blue), primaryBorderColor: blue, primaryTextColor: strong,
        secondaryColor: tint(green), secondaryBorderColor: green, secondaryTextColor: strong,
        tertiaryColor: tint(violet), tertiaryBorderColor: violet, tertiaryTextColor: strong,
        mainBkg: tint(blue), nodeBorder: blue, nodeTextColor: strong,
        clusterBkg: surface2, clusterBorder: borderStrong,

        noteBkgColor: tint(amber, dark ? 0.28 : 0.2), noteBorderColor: amber, noteTextColor: strong,

        // Séquence
        actorBkg: tint(blue), actorBorder: blue, actorTextColor: strong, actorLineColor: faint,
        signalColor: text, signalTextColor: text,
        labelBoxBkgColor: tint(violet), labelBoxBorderColor: violet, labelTextColor: strong, loopTextColor: text,
        activationBkgColor: tint(green, dark ? 0.34 : 0.22), activationBorderColor: green,
        sequenceNumberColor: surface, altBackground: surface2,

        // Classes, états, entités
        classText: strong,
        stateBkg: tint(blue), stateLabelColor: strong, compositeBackground: surface2, compositeBorder: borderStrong,
        compositeTitleBackground: tint(violet), transitionColor: muted, transitionLabelColor: text,
        specialStateColor: muted, labelBackgroundColor: surface,
        attributeBackgroundColorOdd: surface, attributeBackgroundColorEven: surface2,

        // Gantt
        sectionBkgColor: tint(blue, dark ? 0.16 : 0.08), altSectionBkgColor: surface, sectionBkgColor2: tint(violet, dark ? 0.16 : 0.08),
        excludeBkgColor: surface3, gridColor: border, todayLineColor: red,
        taskBkgColor: tint(blue, dark ? 0.4 : 0.22), taskBorderColor: blue,
        taskTextColor: strong, taskTextLightColor: strong, taskTextDarkColor: strong,
        taskTextOutsideColor: text, taskTextClickableColor: blue,
        activeTaskBkgColor: tint(green, dark ? 0.45 : 0.28), activeTaskBorderColor: green,
        doneTaskBkgColor: surface3, doneTaskBorderColor: faint,
        critBkgColor: tint(red, dark ? 0.45 : 0.25), critBorderColor: red,

        // Camembert
        pieTitleTextColor: strong, pieSectionTextColor: onFill, pieLegendTextColor: text,
        pieStrokeColor: surface, pieStrokeWidth: "2px", pieOuterStrokeColor: borderStrong, pieOuterStrokeWidth: "1px",
        pieOpacity: "1",

        // Git
        commitLabelColor: strong, commitLabelBackground: surface2, commitLabelFontSize: "12px",
        tagLabelColor: strong, tagLabelBackground: tint(amber, dark ? 0.3 : 0.2), tagLabelBorder: amber, tagLabelFontSize: "12px",

        errorBkgColor: tint(red), errorTextColor: red,

        // Graphiques XY, quadrants
        quadrant1Fill: tint(green, 0.16), quadrant2Fill: tint(blue, 0.16),
        quadrant3Fill: tint(amber, 0.16), quadrant4Fill: tint(red, 0.16),
        quadrant1TextFill: strong, quadrant2TextFill: strong, quadrant3TextFill: strong, quadrant4TextFill: strong,
        quadrantPointFill: blue, quadrantPointTextFill: strong, quadrantTitleFill: strong,
        quadrantXAxisTextFill: muted, quadrantYAxisTextFill: muted,
        quadrantInternalBorderStrokeFill: borderStrong, quadrantExternalBorderStrokeFill: borderStrong,
        xyChart: {
            backgroundColor: surface, titleColor: strong,
            xAxisLabelColor: muted, xAxisTitleColor: text, xAxisTickColor: faint, xAxisLineColor: faint,
            yAxisLabelColor: muted, yAxisTitleColor: text, yAxisTickColor: faint, yAxisLineColor: faint,
            plotColorPalette: palette.join(","),
        },
    };

    palette.forEach((color, i) => {
        variables[`pie${i + 1}`] = color;
        variables[`cScale${i}`] = color;
        variables[`cScaleLabel${i}`] = onFill;
        if (i < 8) {
            variables[`git${i}`] = color;
            variables[`gitBranchLabel${i}`] = onFill;
            variables[`fillType${i}`] = color;
        }
    });
    return variables;
}

/** Réglages de Mermaid : rendu sûr (securityLevel « strict »), libellés HTML, thème du site. */
function buildConfig(dark) {
    const bodyStyle = getComputedStyle(document.body);
    const fontFamily = bodyStyle.fontFamily || "sans-serif";
    return {
        startOnLoad: false,
        securityLevel: "strict",
        theme: "base",
        themeVariables: { ...buildThemeVariables(dark), fontFamily },
        fontFamily,
        logLevel: 5,
        maxTextSize: 100000,
        suppressErrorRendering: true,
        flowchart: { htmlLabels: true, curve: "basis", useMaxWidth: true, padding: 14, nodeSpacing: 42, rankSpacing: 52 },
        sequence: { useMaxWidth: true, mirrorActors: false, actorMargin: 60, boxMargin: 8, messageMargin: 38, noteMargin: 12 },
        gantt: { useMaxWidth: true, useWidth: 960, barHeight: 28, barGap: 8, topPadding: 56, leftPadding: 96, fontSize: 13, sectionFontSize: 14 },
        er: { useMaxWidth: true },
        class: { useMaxWidth: true },
        state: { useMaxWidth: true },
        pie: { useMaxWidth: true },
        journey: { useMaxWidth: true },
        timeline: { useMaxWidth: true },
        mindmap: { useMaxWidth: true, padding: 14 },
        gitGraph: { useMaxWidth: true },
    };
}

/* ---------- Libellé du type de diagramme ---------- */
const KINDS = {
    graph: "Flowchart", flowchart: "Flowchart", "flowchart-elk": "Flowchart", sequencediagram: "Séquence",
    classdiagram: "Classes", statediagram: "États", "statediagram-v2": "États", erdiagram: "Entité-relation",
    gantt: "Gantt", pie: "Camembert", mindmap: "Carte mentale", gitgraph: "Git", journey: "Parcours utilisateur",
    timeline: "Chronologie", quadrantchart: "Quadrant", requirementdiagram: "Exigences", c4context: "C4",
    c4container: "C4", c4component: "C4", c4dynamic: "C4", c4deployment: "C4", "sankey-beta": "Sankey", sankey: "Sankey",
    "xychart-beta": "Graphique XY", xychart: "Graphique XY", "block-beta": "Blocs", block: "Blocs",
    "packet-beta": "Paquet", packet: "Paquet", "architecture-beta": "Architecture", architecture: "Architecture",
    kanban: "Kanban", "radar-beta": "Radar", radar: "Radar", "treemap-beta": "Treemap", treemap: "Treemap",
    zenuml: "ZenUML", "venn-beta": "Venn", venn: "Venn", "ishikawa-beta": "Ishikawa", "wardley-beta": "Wardley",
};

const kindOf = (source) => {
    const body = source
        .replace(/^\s*---[\s\S]*?\n---\s*/, "")        // front matter (title, config)
        .replace(/^(\s*%%.*\n)+/g, "");                // directives et commentaires
    const word = body.trim().match(/^[A-Za-z][\w-]*/)?.[0]?.toLowerCase();
    return KINDS[word] ?? "Diagramme";
};

/* ---------- Icônes (SVG inline, sans emoji) ---------- */
const svgIcon = (paths) =>
    `<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">${paths}</svg>`;
const ICONS = {
    code: svgIcon('<path d="m16 18 6-6-6-6"/><path d="m8 6-6 6 6 6"/>'),
    chart: svgIcon('<rect x="3" y="3" width="7" height="7" rx="1.5"/><rect x="14" y="14" width="7" height="7" rx="1.5"/><path d="M10 6.5h4a3 3 0 0 1 3 3V14"/>'),
    expand: svgIcon('<path d="M15 3h6v6"/><path d="M9 21H3v-6"/><path d="m21 3-7 7"/><path d="m3 21 7-7"/>'),
    close: svgIcon('<path d="M18 6 6 18"/><path d="m6 6 12 12"/>'),
    plus: svgIcon('<path d="M12 5v14"/><path d="M5 12h14"/>'),
    minus: svgIcon('<path d="M5 12h14"/>'),
    fit: svgIcon('<path d="M8 3H5a2 2 0 0 0-2 2v3"/><path d="M21 8V5a2 2 0 0 0-2-2h-3"/><path d="M3 16v3a2 2 0 0 0 2 2h3"/><path d="M16 21h3a2 2 0 0 0 2-2v-3"/>'),
};

const el = (tag, className, html) => {
    const node = document.createElement(tag);
    if (className) node.className = className;
    if (html !== undefined) node.innerHTML = html;
    return node;
};

const button = (label, icon, action, className = "mermaid-btn") => {
    const node = el("button", className, `${icon}<span>${label}</span>`);
    node.type = "button";
    node.title = label;
    node.setAttribute("aria-label", label);
    node.dataset.action = action;
    return node;
};

/* ---------- Dimensions du SVG ---------- */
/** Largeur proportionnelle à l'espace disponible, bornée : jamais minuscule, défilement si très large. */
function sizeSvg(svg) {
    const box = svg.viewBox?.baseVal;
    if (!box?.width) return;
    svg.removeAttribute("height");
    svg.setAttribute("width", "100%");
    svg.style.width = "100%";
    svg.style.height = "auto";
    svg.style.maxWidth = `${Math.round(box.width * 1.15)}px`;
    svg.style.minWidth = `${Math.round(Math.min(box.width, Math.max(box.width * 0.62, 260)))}px`;
}

/* ---------- Visionneuse plein écran (zoom, déplacement) ---------- */
class DiagramViewer {
    static ZOOM_STEP = 1.25;

    constructor(svg, title) {
        const box = svg.viewBox.baseVal;
        this.width = box.width;
        this.height = box.height;
        this.scale = 1;
        this.opener = document.activeElement;

        this.svg = svg.cloneNode(true);
        this.svg.removeAttribute("style");
        this.dialog = el("dialog", "mermaid-viewer");
        this.dialog.setAttribute("aria-label", `Diagramme : ${title}`);

        const bar = el("div", "mv-bar");
        bar.append(el("span", "mv-title", ""));
        bar.firstChild.textContent = title;
        const actions = el("div", "mv-actions");
        actions.append(
            button("Réduire", ICONS.minus, "zoom-out", "mv-btn"),
            button("Agrandir", ICONS.plus, "zoom-in", "mv-btn"),
            button("Ajuster", ICONS.fit, "fit", "mv-btn"),
            button("Fermer", ICONS.close, "close", "mv-btn mv-close"),
        );
        bar.append(actions);

        this.stage = el("div", "mv-stage");
        this.stage.tabIndex = 0;
        this.sheet = el("div", "mv-sheet");
        this.sheet.append(this.svg);
        this.stage.append(this.sheet);
        this.dialog.append(bar, this.stage);
        this.bind();
    }

    open() {
        document.body.append(this.dialog);
        this.dialog.showModal();
        this.fit();
        this.stage.focus({ preventScroll: true });
    }

    close() {
        this.dialog.close();
    }

    bind() {
        this.dialog.addEventListener("close", () => {
            this.dialog.remove();
            this.opener?.focus?.({ preventScroll: true });
        });
        this.dialog.addEventListener("click", (event) => {
            const action = event.target.closest("[data-action]")?.dataset.action;
            if (action === "close") this.close();
            else if (action === "zoom-in") this.zoom(DiagramViewer.ZOOM_STEP);
            else if (action === "zoom-out") this.zoom(1 / DiagramViewer.ZOOM_STEP);
            else if (action === "fit") this.fit();
            else if (event.target === this.dialog) this.close();
        });
        this.stage.addEventListener("wheel", (event) => {
            if (!(event.ctrlKey || event.metaKey)) return;
            event.preventDefault();
            this.zoom(event.deltaY < 0 ? DiagramViewer.ZOOM_STEP : 1 / DiagramViewer.ZOOM_STEP, event);
        }, { passive: false });
        this.stage.addEventListener("keydown", (event) => {
            if (event.key === "+" || event.key === "=") this.zoom(DiagramViewer.ZOOM_STEP);
            else if (event.key === "-") this.zoom(1 / DiagramViewer.ZOOM_STEP);
            else if (event.key === "0") this.fit();
            else return;
            event.preventDefault();
        });

        // Déplacement à la souris / au doigt par glisser-déposer
        let drag = null;
        this.stage.addEventListener("pointerdown", (event) => {
            if (event.button !== 0) return;
            drag = { x: event.clientX, y: event.clientY, left: this.stage.scrollLeft, top: this.stage.scrollTop };
            this.stage.setPointerCapture(event.pointerId);
            this.stage.classList.add("is-dragging");
        });
        this.stage.addEventListener("pointermove", (event) => {
            if (!drag) return;
            this.stage.scrollLeft = drag.left - (event.clientX - drag.x);
            this.stage.scrollTop = drag.top - (event.clientY - drag.y);
        });
        const stop = () => {
            drag = null;
            this.stage.classList.remove("is-dragging");
        };
        this.stage.addEventListener("pointerup", stop);
        this.stage.addEventListener("pointercancel", stop);
    }

    apply(scale) {
        this.scale = Math.min(Math.max(scale, 0.1), 8);
        this.svg.style.width = `${this.width * this.scale}px`;
        this.svg.style.height = `${this.height * this.scale}px`;
        this.svg.style.maxWidth = "none";
        this.svg.style.minWidth = "0";
    }

    /** Ajuste le diagramme à la zone visible (sans dépasser 2x). */
    fit() {
        const room = 40;
        const scale = Math.min(
            (this.stage.clientWidth - room) / this.width,
            (this.stage.clientHeight - room) / this.height,
            2,
        );
        this.apply(scale > 0 ? scale : 1);
        this.stage.scrollTo(0, 0);
    }

    /** Zoom centré sur le point `anchor` (événement souris) ou sur le centre de la zone visible. */
    zoom(factor, anchor) {
        const rect = this.stage.getBoundingClientRect();
        const x = anchor ? anchor.clientX - rect.left : rect.width / 2;
        const y = anchor ? anchor.clientY - rect.top : rect.height / 2;
        const before = this.scale;
        const pointX = (this.stage.scrollLeft + x) / before;
        const pointY = (this.stage.scrollTop + y) / before;
        this.apply(before * factor);
        this.stage.scrollLeft = pointX * this.scale - x;
        this.stage.scrollTop = pointY * this.scale - y;
    }
}

/* ---------- Gestionnaire des diagrammes de la page ---------- */
export class MermaidDiagrams {
    static #counter = 0;
    static #library = null;

    static init() {
        const figures = [...document.querySelectorAll(".markdown-body .mermaid-figure")];
        if (figures.length) new MermaidDiagrams(figures).start();
    }

    constructor(figures) {
        this.figures = figures;
        this.queue = Promise.resolve();
        this.configuredFor = null;
        this.observer = new IntersectionObserver((entries) => this.onIntersect(entries), { rootMargin: "700px 0px" });
    }

    start() {
        this.figures.forEach((figure) => {
            this.buildToolbar(figure);
            this.observer.observe(figure);
        });
        document.addEventListener("themechange", () => this.onThemeChange());
    }

    /* ----- Barre d'outils ----- */
    buildToolbar(figure) {
        const source = figure.querySelector(".mermaid-source, code").textContent;
        figure.dataset.kind = kindOf(source);

        const toolbar = el("div", "mermaid-toolbar");
        const label = el("span", "mermaid-kind");
        label.textContent = figure.dataset.kind;

        const actions = el("div", "mermaid-actions");
        const codeBtn = button("Code", ICONS.code, "source");
        codeBtn.setAttribute("aria-pressed", "false");
        const expandBtn = button("Plein écran", ICONS.expand, "expand");
        expandBtn.hidden = true;
        actions.append(codeBtn, expandBtn);
        toolbar.append(label, actions);
        figure.prepend(toolbar);

        figure.addEventListener("click", (event) => {
            const action = event.target.closest(".mermaid-btn")?.dataset.action;
            if (action === "source") this.toggleSource(figure);
            else if (action === "expand") this.expand(figure);
        });
    }

    toggleSource(figure) {
        const open = figure.toggleAttribute("data-source-open");
        const btn = figure.querySelector('[data-action="source"]');
        btn.setAttribute("aria-pressed", String(open));
        const label = open ? "Diagramme" : "Code";
        btn.innerHTML = `${open ? ICONS.chart : ICONS.code}<span>${label}</span>`;
        btn.title = label;
        btn.setAttribute("aria-label", label);
    }

    expand(figure) {
        const svg = figure.querySelector(".mermaid-canvas svg");
        if (svg) new DiagramViewer(svg, figure.dataset.kind).open();
    }

    /* ----- Chargement de Mermaid.js (une seule fois, à la demande) ----- */
    static load() {
        if (!MermaidDiagrams.#library) {
            const url = document.body.dataset.mermaid;
            MermaidDiagrams.#library = import(/* @vite-ignore */ url)
                .then((module) => module.default)
                .catch((error) => {
                    MermaidDiagrams.#library = null; // permet un nouvel essai au prochain diagramme
                    throw error;
                });
        }
        return MermaidDiagrams.#library;
    }

    /* ----- Rendu ----- */
    onIntersect(entries) {
        entries.forEach(({ isIntersecting, target }) => {
            if (!isIntersecting || target.dataset.state !== "pending") return;
            this.observer.unobserve(target);
            target.dataset.state = "loading";
            this.queue = this.queue.then(() => this.render(target));
        });
    }

    onThemeChange() {
        this.figures.forEach((figure) => {
            if (figure.dataset.state === "pending" || figure.dataset.state === "loading") return;
            figure.dataset.state = "pending";
            this.observer.unobserve(figure);
            this.observer.observe(figure); // redessine tout de suite si le diagramme est visible
        });
    }

    async render(figure) {
        const canvas = figure.querySelector(".mermaid-canvas");
        const source = figure.querySelector("code").textContent;
        const id = `mmd-${++MermaidDiagrams.#counter}`;

        try {
            const [mermaid] = await Promise.all([MermaidDiagrams.load(), document.fonts?.ready]);
            const dark = document.documentElement.getAttribute("data-theme") !== "light";
            if (this.configuredFor !== dark) {
                mermaid.initialize(buildConfig(dark));
                this.configuredFor = dark;
            }

            const { svg, bindFunctions } = await mermaid.render(id, source);
            const holder = el("div", "mermaid-svg", svg);
            const node = holder.querySelector("svg");
            sizeSvg(node);
            canvas.replaceChildren(holder);
            bindFunctions?.(holder);

            figure.querySelector(".mermaid-error")?.remove();
            figure.querySelector('[data-action="expand"]').hidden = false;
            figure.dataset.state = "rendered";
        } catch (error) {
            // Résidus laissés dans <body> par Mermaid quand le dessin échoue (jamais sur un succès :
            // l'élément « id » est alors le SVG affiché).
            document.getElementById(id)?.remove();
            document.getElementById(`d${id}`)?.remove();
            this.showError(figure, error);
        }
    }

    /** Erreur de syntaxe ou moteur indisponible : message clair + code source visible, la lecture continue. */
    showError(figure, error) {
        const message = String(error?.str ?? error?.message ?? error ?? "Erreur inconnue").trim();
        const engineMissing = error instanceof TypeError || /import|fetch|module/i.test(message);

        figure.querySelector(".mermaid-canvas").replaceChildren();
        figure.querySelector(".mermaid-error")?.remove();

        const box = el("div", "mermaid-error");
        box.setAttribute("role", "alert");
        const title = el("strong", "mermaid-error-title");
        title.textContent = engineMissing ? "Moteur de diagrammes indisponible" : "Diagramme non valide";
        const detail = el("pre", "mermaid-error-detail");
        detail.textContent = engineMissing
            ? "Mermaid.js n'a pas pu être chargé. Le code du diagramme est affiché ci-dessous."
            : message.split("\n").slice(0, 8).join("\n");
        box.append(title, detail);
        figure.querySelector(".mermaid-canvas").after(box);

        figure.querySelector('[data-action="expand"]').hidden = true;
        figure.dataset.state = "error";
    }
}
