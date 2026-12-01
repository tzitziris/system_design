# System Design Handbook · Ελληνική έκδοση

Υλικό αυτομελέτης για 9 ενότητες και 40 μαθήματα, βασισμένο στο διαδραστικό μάθημα του Dilum Sanjaya. Οι τεχνικοί όροι διατηρούνται στα αγγλικά. [System Design, πρωτότυπο μάθημα](https://designed-to-scale.vercel.app/)

## Χρήση

| Αρχείο | Χρήση |
|---|---|
| [System-Design-Offline.html](System-Design-Offline.html) | Πλήρες διαδραστικό υλικό, με αναζήτηση, πρόοδο, animations και δύο παραρτήματα. |
| [System-Design-Notes.md](System-Design-Notes.md) | Σύνοψη και αυτοεξέταση. Πρόσθεσε το αρχείο σε Obsidian vault για να λειτουργούν τα callouts και τα wikilinks. |
| [Coverage-Report.md](Coverage-Report.md) | Αντιστοίχιση των βημάτων με εσωτερικές διευθύνσεις HTML και τεκμηρίωση της δειγματοληψίας του πρωτοτύπου. |
| System-Design-Handbook.pdf | Έκδοση για εκτύπωση. Τελική αναδημιουργία και έλεγχος σε αναμονή. |
| System-Design-Cheat-Sheet.pdf | Σύντομη έντυπη επανάληψη. Τελική αναδημιουργία και έλεγχος σε αναμονή. |

Κατέβασε το HTML και άνοιξέ το από τον δίσκο σε Chrome με διπλό κλικ ή με **File → Open File**. Στη γραμμή διευθύνσεων θα δεις `file://`. Η κανονική χρήση λειτουργεί χωρίς σύνδεση. Οι σύνδεσμοι προς το πρωτότυπο και την τεκμηρίωση ανοίγουν εξωτερικούς ιστότοπους όταν τους επιλέξεις. Η πρόοδος και το θέμα αποθηκεύονται στο προφίλ του browser για το συγκεκριμένο τοπικό αρχείο. Κράτησε την ίδια διαδρομή αρχείου αν θέλεις να τα διατηρήσεις.

## Δομή

- `_build/content/` — πηγαία Markdown για τα κεφάλαια, τον πρόλογο, τα παραρτήματα και τις συνοπτικές κάρτες.
- `_build/data/` — ιστορικά στιγμιότυπα του μαθήματος, διαγράμματα ως δομημένα δεδομένα και αποτελέσματα της ανεξάρτητης δειγματοληψίας.
- `_build/build.py` και `book_*.py` — κοινή συναρμολόγηση, παραγωγή παραδοτέων, αντιστοίχιση κάλυψης.
- `_build/diagram.py` και `_build/templates/` — renderer SVG και templates HTML, CSS, JS.
- `_build/assets/` — τοπικές γραμματοσειρές και κείμενα OFL, με αναφορά στο Lucide στον πρόλογο.
- `_build/tools/` — δοκιμές και ιστορικά εργαλεία εξαγωγής.
- `_build/out/qa/` — τοπικά logs και screenshots.
- `_build/checkpoints/` — αντίγραφα εργασίας. Δες [HANDOFF.md](HANDOFF.md) και [QUALITY-AUDIT.md](QUALITY-AUDIT.md).

## Εξαρτήσεις και build

Από τη ρίζα του project, εγκατάστησε Python 3 και Node.js με npm. Για browser tests ή εκτύπωση χρειάζεται εγκατεστημένο Google Chrome. Το offline build με ήδη εγκατεστημένες Python εξαρτήσεις διαβάζει μόνο αρχεία του project. Δοκιμάστηκε με Python 3.14.3, Node 22.23.1 και Chrome 158.

```bash
python3 -m venv _build/.venv
_build/.venv/bin/python -m pip install -r _build/requirements.txt
(cd _build && { [ ! -L node_modules ] || unlink node_modules; } && npm ci)
```

Για HTML, σημειώσεις και Coverage Report με διευθύνσεις HTML:

```bash
_build/.venv/bin/python _build/build.py web notes coverage-web
```

Για πλήρη παραγωγή, όταν επανέλθει η εργασία στα PDF. Η εντολή χρησιμοποιεί Chrome για εκτύπωση και αντικαθιστά τα πέντε παραδοτέα στη ρίζα.

```bash
_build/.venv/bin/python _build/build.py all
```

## Δοκιμές της offline έκδοσης

```bash
_build/.venv/bin/python _build/tools/test_content.py
node _build/tools/test_web.mjs
QA_SCREENSHOTS=1 node _build/tools/test_web.mjs
```

Η πρώτη εντολή περιμένει Coverage Report που δημιουργήθηκε με `coverage-web`. Το Playwright ανοίγει το HTML με `file://` και απενεργοποιημένο δίκτυο. Για επανάληψη μόνο της δειγματοληψίας του ζωντανού site χρειάζεται σύνδεση:

```bash
node _build/tools/test_site.mjs
```

Το αρχικό μάθημα πιστώνεται στον Dilum Sanjaya. Το τοπικό υλικό προορίζεται για προσωπική μελέτη. Δες την αναφορά πνευματικών δικαιωμάτων στον πρόλογο πριν από οποιαδήποτε διανομή.
