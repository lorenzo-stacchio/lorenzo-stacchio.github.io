# Verifica Google e invio della sitemap

Il sito usa il campo `marketing.verification.google` in
`config/_default/params.yaml` per generare il meta tag di verifica nel `<head>`.
Il file alternativo di verifica è `static/google382c4d2ab2282585.html`:
Hugo lo pubblica alla radice del sito, senza il suffisso ` (1)` del download.

Hugo genera automaticamente `sitemap.xml` a ogni build; `enableRobotsTXT: true`
abilita il file `robots.txt`, che contiene il riferimento alla sitemap.
Non occorre mantenere manualmente un elenco di URL.

## Procedura dopo la pubblicazione

1. Pubblicare le modifiche su `main` e attendere il completamento del workflow
   GitHub Actions **Deploy Wowchemy website to GitHub Pages**.
2. Controllare sul sito pubblico:
   - il meta tag `google-site-verification` nel sorgente della homepage;
   - https://lorenzo-stacchio.github.io/google382c4d2ab2282585.html;
   - https://lorenzo-stacchio.github.io/sitemap.xml;
   - https://lorenzo-stacchio.github.io/robots.txt.
3. Aprire https://search.google.com/search-console e selezionare o aggiungere
   la proprietà **Prefisso URL** `https://lorenzo-stacchio.github.io/`.
4. Scegliere **Tag HTML** e premere **Verifica**. In alternativa, usare il metodo
   **File HTML** con il file già pubblicato. Non rimuovere i token dopo la verifica.
5. In **Sitemap**, inserire `sitemap.xml` nel campo per una nuova sitemap e premere
   **Invia**. Se il campo non mostra il prefisso del sito, inserire l'URL completo.
6. Controllare l'esito nel rapporto Sitemap. L'invio non garantisce l'indicizzazione
   immediata delle pagine.

La configurazione del repository non esegue automaticamente la verifica della
proprietà o l'invio dall'account Google Search Console.

Documentazione ufficiale:
- https://support.google.com/webmasters/answer/9008080?hl=it
- https://support.google.com/webmasters/answer/7451001?hl=it
