import { CodeBlockUtils } from "./codeBlockUtils/CodeBlockUtils.js";
import { MarkdownEnhancer } from "./markdownEnhancer/MarkdownEnhancer.js";
import { MermaidDiagrams } from "./mermaid/MermaidDiagrams.js";
import { Reveal } from "./motion/Reveal.js";
import { PageOutline } from "./outline/PageOutline.js";
import { RunnableBlocks } from "./runner/RunnableBlocks.js";
import { ScrollToTop } from "./scroll/ScrollToTop.js";
import { SearchDialog } from "./search/SearchDialog.js";
import { SectionNav } from "./sections/SectionNav.js";
import { MenuControls } from "./ui/MenuControls.js";

/** Initialise les modules de la page de cours une fois le DOM prêt. */
document.addEventListener("DOMContentLoaded", () => {
    MenuControls.init();
    ScrollToTop.init();
    MarkdownEnhancer.init();
    CodeBlockUtils.initCodeBlockHeaders();
    MermaidDiagrams.init();
    RunnableBlocks.init();

    const sections = new SectionNav();
    new PageOutline().init();      // écoute « section:change » : à brancher avant sections.init()
    new Reveal().init();           // idem
    new SearchDialog(sections).init();
    sections.init();
});
