# Aggiornare il sito a partire dal CV

Il CV (`.docx`) è la fonte; il sito ne riporta in inglese le parti pubbliche.

## Dove stanno i contenuti

| Contenuto | File |
| --- | --- |
| Pubblicazioni | `content/publication/journals.bib`, `conferences.bib` |
| News | `data/cv/news.yaml` |
| Posizioni | `data/cv/experience.yaml` |
| Premi e ruoli | `data/cv/awards.yaml` |
| Talk su invito e divulgazione | una cartella per evento in `content/event/` |
| Workshop e chair | una cartella per evento in `content/conferences/` |
| Progetti | blocco `projects` in `content/_index.md` |
| Biografia e formazione | `content/authors/admin/_index.md` |
| Profilo GitHub | `README.md` |

Le pagine delle pubblicazioni sono generate: si modificano i `.bib`, mai i
singoli `index.md`. Il numero totale in homepage si calcola da solo.

## Procedura

Servono `pandoc`, `pdftotext`, Hugo extended 0.119.0, Go e
`pip install "bibtexparser<2"`. La prima volta, scrivere il percorso del CV in
`.cv-state/cv_path.txt` (cartella esclusa da git).

1. `git pull --ff-only` su `main`. Se ci sono modifiche locali non committate,
   fermarsi e segnalarle.
2. `python scripts/cv_sync.py check`. Codice di uscita 0: nessuna novità, fine.
   Codice 10: mostra le righe cambiate e le pubblicazioni assenti dai `.bib`.
3. Riportare solo le novità nei file della tabella. Per le pubblicazioni,
   cercare DOI, volume e pagine su Crossref e non inventare dati mancanti.
4. `python content/publication/bib_parsers.py`: non devono comparire `ORPHAN`.
5. `hugo --minify --cleanDestinationDir`, poi
   `python scripts/cv_sync.py private public`: entrambi devono riuscire.
6. Commit dei soli file modificati e `git push origin main`. Il push avvia la
   pubblicazione con GitHub Actions; controllare poi il sito pubblico.
7. `python scripts/cv_sync.py mark`, solo dopo il push riuscito.

## Cosa non pubblicare

- Il `.docx` e `.cv-state/`: contengono codice fiscale, indirizzo, telefono.
- I nomi dei laureandi.
- I lavori in revisione o accettati con riserva, e gli incarichi non ancora
  iniziati. Vanno segnalati a Lorenzo, che decide.
- Ciò che Lorenzo ha tolto dal sito (per esempio il seminario VARLAB 2025).
- Nelle news, gli articoli GeoAI (*Journal of Geography in Higher Education*),
  *Beyond screen time* e RSplitZero: Lorenzo li ha tolti da lì, ma restano tra
  le pubblicazioni.
- Nelle news, il workshop HUARL 2025: resta in `content/conferences/`.

`static/uploads/cv.pdf` è un CV inglese separato, composto in LaTeX: questa
procedura non lo rigenera.
