# CLAUDE.md — Μόνιμες οδηγίες project «System Design Handbook (ελληνική έκδοση)»

## Στόχος
Μετατροπή του διαδραστικού μαθήματος https://designed-to-scale.vercel.app (Dilum Sanjaya, 40 μαθήματα / 9 ενότητες / 445 βήματα) σε premium, αυτοτελές εκπαιδευτικό υλικό στα ελληνικά, για offline χρήση.

## Παραδοτέα (στον φάκελο `/Users/sophianostzitzires/system_designs/`)
1. `System-Design-Handbook.pdf` — πλήρες βιβλίο (A4, bookmarks, αρίθμηση, clickable TOC, selectable text).
2. `System-Design-Offline.html` — ένα αυτοτελές HTML (fonts base64, SVG inline, χωρίς εξωτερικά requests): sidebar, αναζήτηση, dark/light, responsive, πρόοδος σε localStorage, interactive stepper με animated SVG (SMIL).
3. `System-Design-Notes.md` — σημειώσεις επανάληψης, συμβατές με Obsidian (callouts `> [!tip]`, `[[#links]]`, tags).
4. `System-Design-Cheat-Sheet.pdf` — πυκνός οδηγός (A4 landscape, πολλές στήλες).
5. `Coverage-Report.md` — αντιστοίχιση κάθε μαθήματος/βήματος/διαγράμματος → παραδοτέα, παραλείψεις, περιορισμοί.

## Αρχιτεκτονική build (`_build/`)
- `data/lessons.json` — πλήρη δομημένα δεδομένα του site (modules, lessons, steps, scenes, metric chips, legend, icons Lucide). Εξήχθησαν με `tools/extract.mjs` (Playwright + τοπικό Chrome, εκτέλεση του bundle του site με export των module vars).
- `data/dom_scrape.json` — ανεξάρτητη DOM εξερεύνηση όλων των 445 βημάτων (tools/scrape.mjs), ταυτίζεται 100% με το lessons.json. Screenshots: scratchpad `site/shots/` (προσωρινά).
- `diagram.py` — δικός μας renderer: scene → επίπεδο top-down SVG (x δεξιά, y κάτω· ky=0.74·kx· σκηνές με ring: ky=−kx ώστε «δεξιόστροφα» = όπως στο πρωτότυπο). Packets στατικά (PDF) ή SMIL animateMotion (HTML). `panel_html()` για τα «πάνελ» των σκηνών.
- `content_lib.py` — parser περιεχομένου, Markdown (python-markdown) + custom blocks + DSL διαγραμμάτων + compare.
- `build.py` — συναρμολόγηση κεφαλαίων (print/web). `book_print.py` — HTML→PDF με Chrome (2 περάσματα: outline → αριθμοί TOC), PyMuPDF: bookmarks (Μέρος > Κεφάλαιο > Ενότητα > Βήμα), running heads, folios, metadata. `book_web.py` + `templates/web.css` + `templates/web.js` — offline HTML. `book_cheat.py` (cheat sheet από `@cheat` + `content/cheat-00-intro.md`), `book_notes.py` (Obsidian notes), `book_coverage.py` (coverage report· διαβάζει bookmarks του τελικού PDF). Το γλωσσάρι παράγεται αυτόματα από όλα τα `:::define` (build.glossary_html). Μόνο τα γραμμένα κεφάλαια μπαίνουν στα παραδοτέα· τα υπόλοιπα εμφανίζονται ως «σύντομα».
- `templates/book.css`, `templates/diagram.css` (CSS variables, light + `[data-theme=dark]`).
- `fonts.py` + `assets/fonts/*.woff2` (Inter, Source Serif 4, JetBrains Mono — latin/latin-ext/greek, OFL). `assets/ttf/` για stamping στο PDF.
- `content/NN-<lesson-id>.md` — ελληνικό περιεχόμενο ανά κεφάλαιο. `content/front-*.md`, `content/back-*.md` — front/back matter.

## Μορφή αρχείου κεφαλαίου (`content/NN-id.md`)
```
---
id: <lesson-id>            (ίδιο με lessons.json)
el: <ελληνικός υπότιτλος>
summary: <ελληνική σύνοψη>
goals:
- <μεταφρασμένοι στόχοι, ίδια σειρά με το πρωτότυπο>
prereq: [id1, id2]
---
@overview      (Συμπληρωματικό: ορισμοί με :::define)
@step N Τίτλος (ΠΡΩΤΟΤΥΠΟ σε ελληνική απόδοση· γραμμές "> " = το callout του βήματος· recap ως λίστα· πίνακες ως markdown)
@deep          (Συμπληρωματικό: ## ενότητες, πίνακες, ```dg``` διαγράμματα, {{compare: id/a | id/b | Πριν | Μετά}}, :::analogy/:::example/:::mistake/:::math/:::tip/:::note/:::warn)
@remember      (λίστα)
@interview     (??? Ερώτηση \n απάντηση)
@exercises     (??? Ερώτηση \n απάντηση)
@cheat         (6–8 πυκνές γραμμές/πίνακας για το Cheat Sheet· μπαίνει και στα Notes)
```
DSL διαγράμματος (```dg Λεζάντα): `n id type[:color[:glyph]] x,y "Label|line2" sub=".." tag1="text:tone:icon" cpu=0.5 hot|dead|dim`, `crowd id x0,y0,x1,y1 count=N "label"`, `zone id x0,y0,x1,y1 "LABEL"`, `q id x,y n=4 dir=h|v color=..`, `l from to [elbow|elbowv|via=x,y;x,y] label=".." heads=end|both|none style=dashed|off|beat|cut kind=req|write|msg|slow|... bounce`, `panel "Τίτλος" icon=.. "γραμμή" ...`. Χρώματα: blue(servers) orange(LB/gateway) purple(DB) yellow(cache/DNS/CDN) green(workers/ok) slate teal.

## Εκπαιδευτικές απαιτήσεις (για κάθε κεφάλαιο)
Τι είναι · γιατί υπάρχει · τι λύνει · πώς λειτουργεί βήμα-βήμα · σύνδεση με προηγούμενα · διαγράμματα (πριν/μετά, συγκρίσεις) · πραγματικά συστήματα · αναλογία · πλεονεκτήματα/μειονεκτήματα · trade-offs · λάθη · πότε ναι/όχι · εναλλακτικές · «Να θυμάσαι» · ερωτήσεις συνέντευξης με απαντήσεις · ασκήσεις με απαντήσεις. Προοδευτική δυσκολία.

## Γλώσσα & στυλ
- Φυσικά ελληνικά· καθιερωμένοι αγγλικοί όροι μένουν αγγλικά (Load Balancer, Caching, Sharding, Replication, Message Queue, CAP…). Πρώτη εμφάνιση όρου → ορισμός στα ελληνικά (:::define). Labels διαγραμμάτων/κώδικας στα αγγλικά.
- **Χωρίς αναφορές στην πηγή στα παραδοτέα** (απόφαση χρήστη, 1/12/2026): κανένα badge «Από το πρωτότυπο»/«Συμπληρωματικό», κανένας σύνδεσμος/όνομα του αρχικού site ή δημιουργού σε HTML/PDF/Notes/Cheat Sheet. Στο κείμενο λέμε «κεφάλαιο», «Οδηγός βημάτων», «βιβλίο» — όχι «μάθημα»/«πρωτότυπο». Όχι αυτούσια αντιγραφή αγγλικού κειμένου· μόνο απόδοση/παράφραση.
- **Ορθότητα:** κάθε ισχυρισμός/αριθμός πρέπει να είναι τεχνικά σωστός· ο έλεγχος ορθότητας καταγράφεται στο `FACT-CHECK.md`.
- Σχεδίαση: minimal, φωτεινό φόντο, Source Serif 4 (σώμα) / Inter (τίτλοι) / JetBrains Mono (κώδικας, διαγράμματα). Χρώμα ανά Μέρος (PART_COLOR στο content_lib.py).

## Εντολές
```
cd _build
ONLY=id1,id2 .venv/bin/python build.py print   # δοκιμαστικό PDF με λίγα κεφάλαια
.venv/bin/python build.py all     # ΟΛΑ τα παραδοτέα (print, web, notes, cheat, coverage)
node tools/test_web.mjs <abs path html> <out dir>   # test offline HTML (0 εξωτερικά requests)
python3 tools/dump.py <lesson-id> ...   # εμφάνιση πρωτότυπου κειμένου βημάτων (για συγγραφή)
```
Python deps: markdown==3.7, pymupdf==1.25.1, pypdf, fonttools, brotli. Node: playwright-core 1.49.1 (χρησιμοποιεί το εγκατεστημένο Google Chrome· `channel:'chrome'`). Δες HANDOFF.md για αναδημιουργία περιβάλλοντος.

## ΡΟΗ ΕΡΓΑΣΙΑΣ (απαίτηση χρήστη — υποχρεωτική)
Μονάδα εργασίας = **μία ενότητα του site** (Foundations, Scaling, Data & Storage, …) — ο χρήστης τις λέει «κεφάλαια». Για κάθε ενότητα:
1. **Διάβασε την ενότητα από τη σελίδα** (browser, μάθημα-μάθημα· `tools/dump.py` μόνο ως βοήθημα για ΤΟ ΤΡΕΧΟΝ μάθημα). Ποτέ μαζική ανάγνωση πολλών ενοτήτων.
2. Γράψε τα `content/NN-id.md` των μαθημάτων της (με `@cheat`).
3. `cd _build && .venv/bin/python build.py all` → ενημερώνονται ΚΑΙ ΤΑ 5 παραδοτέα.
4. Οπτικός έλεγχος των νέων σελίδων.
5. Ενημέρωσε PROGRESS.md / PLAN.md (και HANDOFF.md αν άλλαξε κάτι δομικό).
6. Μόνο τότε επόμενη ενότητα.

## Checkpoints
Μετά από κάθε μάθημα και κάθε ενότητα: ενημέρωσε `PROGRESS.md`.
