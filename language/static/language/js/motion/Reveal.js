/**
 * Animations de lecture : apparition douce des blocs au défilement et entrée de section.
 *
 * Principes (voir css/motion.css) :
 *  - on n'anime que opacity / transform (pas de recalcul de mise en page) ;
 *  - seuls les blocs encore hors écran sont masqués : rien ne clignote au chargement ;
 *  - une fois affiché, un bloc retrouve son état normal (classes retirées) ;
 *  - aucune animation si l'utilisateur demande moins de mouvement.
 */
const TARGETS = [
    "h2", "h3", ".code-block", ".table-scroll", "blockquote.callout", "details",
    "figure", ".task-list", "p:has(> img:only-child)",
].join(", ");

const BELOW_FOLD = 0.92;      // part de la hauteur de l'écran au-delà de laquelle un bloc est « hors écran »
const STAGGER_MS = 70;
const STAGGER_MAX = 3;
const CLEANUP_MS = 900;

export class Reveal {
    constructor() {
        this.reduced = window.matchMedia("(prefers-reduced-motion: reduce)").matches;
        this.supported = "IntersectionObserver" in window;
        this.first = true;
        this.observer = this.supported ? new IntersectionObserver((entries) => this.onIntersect(entries), {
            rootMargin: "0px 0px -8% 0px",
        }) : null;
    }

    init() {
        if (this.reduced || !this.supported) return;
        document.addEventListener("section:change", (event) => this.onSection(event.detail.panel));
        window.addEventListener("beforeprint", () => this.revealAll());
    }

    onSection(panel) {
        const initial = this.first;
        this.first = false;
        if (!initial) this.enter(panel);   // pas d'animation d'entrée au chargement de la page
        this.prepare(panel);
    }

    /** Entrée de section : fondu + léger glissement, uniquement lors d'un changement de section. */
    enter(panel) {
        panel.classList.remove("is-entering");
        void panel.offsetWidth;            // relance l'animation
        panel.classList.add("is-entering");
        const done = () => panel.classList.remove("is-entering");
        panel.addEventListener("animationend", (e) => { if (e.target === panel) done(); }, { once: true });
        setTimeout(done, 1000);
    }

    /** Masque les blocs situés sous la ligne de flottaison ; ils apparaîtront en arrivant à l'écran. */
    prepare(panel) {
        const limit = window.innerHeight * BELOW_FOLD;
        panel.querySelectorAll(`:scope > :is(${TARGETS})`).forEach((el) => {
            if (el.classList.contains("reveal") || el.getBoundingClientRect().top <= limit) return;
            el.classList.add("reveal");
            this.observer.observe(el);
        });
    }

    onIntersect(entries) {
        let order = 0;
        for (const entry of entries) {
            const el = entry.target;
            const passed = !entry.isIntersecting && entry.boundingClientRect.bottom < 0;
            if (!entry.isIntersecting && !passed) continue;

            this.observer.unobserve(el);
            if (passed) {
                // Bloc déjà dépassé (saut par ancre) : affiché sans animation, pour ne pas laisser de trou.
                el.classList.add("is-skip", "is-in");
                this.release(el, 0);
                continue;
            }
            el.style.setProperty("--reveal-delay", `${Math.min(order++, STAGGER_MAX) * STAGGER_MS}ms`);
            requestAnimationFrame(() => el.classList.add("is-in"));
            this.release(el, CLEANUP_MS);
        }
    }

    /** Une fois l'apparition terminée, le bloc retrouve son style normal (survols, impression…). */
    release(el, delay) {
        setTimeout(() => {
            el.classList.remove("reveal", "is-in", "is-skip");
            el.style.removeProperty("--reveal-delay");
        }, delay);
    }

    revealAll() {
        document.querySelectorAll(".reveal").forEach((el) => {
            this.observer?.unobserve(el);
            el.classList.add("is-skip", "is-in");
        });
    }
}
