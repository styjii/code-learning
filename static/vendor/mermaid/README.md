# Mermaid.js (rendu des diagrammes des cours)

Copie locale, sans CDN, de **Mermaid 12.3.0** (licence MIT, voir `LICENSE`), build ESM minifié
(`mermaid.esm.min.mjs` + `chunks/`). Les chunks de chaque type de diagramme ne sont téléchargés
que lorsqu'un diagramme de ce type apparaît dans une page.

Chargé à la demande par `language/static/language/js/mermaid/MermaidDiagrams.js`.

## Mettre à jour

```bash
npm pack mermaid@<version>
tar xzf mermaid-<version>.tgz
rm -rf static/vendor/mermaid/chunks
mkdir -p static/vendor/mermaid/chunks/mermaid.esm.min
cp package/dist/mermaid.esm.min.mjs static/vendor/mermaid/
cp package/dist/chunks/mermaid.esm.min/*.mjs static/vendor/mermaid/chunks/mermaid.esm.min/
sed -i 's#//\# sourceMappingURL=.*##' static/vendor/mermaid/mermaid.esm.min.mjs static/vendor/mermaid/chunks/mermaid.esm.min/*.mjs
```
