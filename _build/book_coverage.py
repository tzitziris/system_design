"""Coverage report: every module / lesson / step / diagram of the source site -> deliverables."""
import datetime
import json
import os
from pathlib import Path

import content_lib as C

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
SITE = 'https://designed-to-scale.vercel.app'


def step_pages():
    """read level-4 bookmarks of the final PDF -> {(lid, n): page}"""
    import fitz
    p = os.path.join(ROOT, 'System-Design-Handbook.pdf')
    if not os.path.exists(p):
        return {}, {}
    doc = fitz.open(p)
    toc = doc.get_toc()
    chap = {}
    steps = {}
    titles = {f'{no}. {C.LESSONS[lid]["title"]}': lid for no, lid in enumerate([l['id'] for m in C.MODULES for l in m['lessons']], 1)}
    cur = None
    for lvl, title, page in toc:
        if lvl == 2 and title in titles:
            cur = titles[title]
            chap[cur] = page
        elif lvl == 4 and cur:
            n = int(title.split('.', 1)[0])
            steps[(cur, n)] = page
        elif lvl <= 2:
            cur = None if lvl == 1 else cur
    return chap, steps


def make(chs, include_pdf=True):
    chap, steps = step_pages() if include_pdf else ({}, {})
    data = Path(HERE, 'data')
    dom = json.loads((data / 'dom_scrape.json').read_text(encoding='utf-8'))
    recorded = {l['id']: [s['title'] for s in l['steps']] for l in dom}
    structured = {lid: [s['title'] for s in l['steps']] for lid, l in C.LESSONS.items()}
    if len(recorded) != len(dom) or recorded != structured:
        raise ValueError('Lesson IDs or step titles differ between the two historical snapshots')
    live = json.loads((data / 'site-spotcheck.json').read_text(encoding='utf-8'))
    total = sum(len(l['steps']) for l in C.LESSONS.values())
    done_steps = sum(len(set(ch['steps']) & set(range(1, len(C.LESSONS[lid]['steps']) + 1))) for lid, ch in chs.items())
    today = datetime.date.today().isoformat()
    L = [f'# Coverage Report — System Design Handbook', '',
         f'_Ενημέρωση: {today} · Πηγή: [{SITE}]({SITE}) (Dilum Sanjaya)_', '',
         '## 1. Σύνοψη', '',
         '| Μέγεθος | Τοπική καταγραφή πρωτοτύπου | Πηγαίο υλικό έκδοσης |', '|---|---|---|',
         f'| Ενότητες (Μέρη) | 9 | {len({m["id"] for m in C.MODULES if any(l["id"] in chs for l in m["lessons"])})} |',
         f'| Μαθήματα (Κεφάλαια) | 40 | {len(chs)} |',
         f'| Βήματα / διαγράμματα | {total} | {done_steps} |',
         '', f'Η ιστορική καταγραφή του Claude περιλαμβάνει δύο τοπικά στιγμιότυπα, ένα από το DOM του μαθήματος και ένα από τα δομημένα δεδομένα των σκηνών. Η γεννήτρια συγκρίνει εκ νέου τα IDs μαθημάτων και τους διατεταγμένους τίτλους και βρίσκει συμφωνία για **{total} βήματα**.', '',
         f'Στις {live["date"]} ελέγχθηκαν ανεξάρτητα στο ζωντανό site **{live["lessons"]} διαδρομές μαθημάτων** και **{len(live["sample"])} επιλεγμένες σκηνές** με Playwright. Στο δείγμα συμφώνησαν οι τίτλοι, τα μοναδικά SVG labels και τα metric chips με την ιστορική καταγραφή. Η δειγματοληψία τεκμηριώνεται στο `_build/data/site-spotcheck.json`.', '',
         'Η στήλη **Διάγραμμα** δείχνει την ύπαρξη σκηνής στα πηγαία δεδομένα. Ο offline έλεγχος στα παραγόμενα αρχεία τεκμηριώνεται στο [QUALITY-AUDIT.md](QUALITY-AUDIT.md).', '',
         ('Η στήλη **PDF** δίνει σελίδες από τα bookmarks του Handbook.' if include_pdf else
          'Η σελιδοποίηση των PDF παραμένει σε αναμονή. Ο πίνακας χρησιμοποιεί εσωτερικές διευθύνσεις HTML.'), '',
         '## 2. Αντιστοίχιση ανά μάθημα και βήμα', '']
    no = 0
    for m in C.MODULES:
        L += [f'### Ενότητα {m["num"]} · {m["title"]} → Μέρος {int(m["num"])} · {C.MODULE_EL[m["id"]][0]}', '']
        for l in m['lessons']:
            no += 1
            lid = l['id']
            les = C.LESSONS[lid]
            ch = chs.get(lid)
            missing = set(range(1, len(les['steps']) + 1)) - (set(ch['steps']) if ch else set())
            status = '✓ πηγή και βήματα' if not missing else 'εκκρεμούν βήματα'
            L.append(f'#### {no:02d}. {les["title"]} — {status}')
            L.append('')
            if not ch:
                L += [f'- Πρωτότυπο: [{SITE}/#/{lid}/1]({SITE}/#/{lid}/1) · {len(les["steps"])} βήματα · δεν έχει ακόμα γραφτεί.', '']
                continue
            nd = sum(bool(s.get('scene', {}).get('entities')) for s in les['steps'])
            npan = sum(1 for s in les['steps'] for e in s['scene']['entities'].values() if e['type'] == 'panel')
            ncall = sum(1 for s in les['steps'] if s.get('callout'))
            nchg = sum(1 for s in les['steps'] if s.get('changes'))
            extra = {k: len(ch.get(k, [])) for k in ('overview', 'deep', 'remember', 'interview', 'exercises', 'cheat')}
            nqa = len(C.parse_qa(ch['interview'][0]['text'])) if ch.get('interview') else 0
            nex = len(C.parse_qa(ch['exercises'][0]['text'])) if ch.get('exercises') else 0
            nfig = sum(blk['text'].count('```dg') + blk['text'].count('{{compare:') for blk in ch.get('deep', []) + ch.get('overview', []))
            pdf_chapter = f' · PDF σελ. {chap.get(lid, "—")}' if include_pdf else ''
            destination = 'PDF' if include_pdf else 'HTML'
            L += [f'- Πρωτότυπο: [{SITE}/#/{lid}/1]({SITE}/#/{lid}/1)',
                  f'- Κεφάλαιο {no} «{ch["meta"].get("el", "")}»{pdf_chapter} · HTML `#/chapter-{lid}`',
                  f'- Στοιχεία πρωτοτύπου που μεταφέρθηκαν: {nd} διαγράμματα (1 ανά βήμα), {npan} πάνελ, {ncall} callouts, {nchg} λίστες «τι άλλαξε», {len(les["goals"])} στόχοι, μετρικές όλων των βημάτων.',
                  f'- Συμπληρωματικό υλικό: επισκόπηση {"✓" if extra["overview"] else "✗"}, εμβάθυνση {"✓" if extra["deep"] else "✗"} ({nfig} νέα/συγκριτικά διαγράμματα), να θυμάσαι {"✓" if extra["remember"] else "✗"}, {nqa} ερωτήσεις συνέντευξης, {nex} ασκήσεις, cheat card {"✓" if extra["cheat"] else "✗"}.',
                  '', f'| # | Βήμα πρωτοτύπου (EN) | Τίτλος στο βιβλίο (EL) | Είδος | {destination} | Διάγραμμα |', '|---|---|---|---|---|---|']
            for i, s in enumerate(les['steps'], 1):
                st = ch['steps'].get(i)
                el = st['title'] if st else '⚠ λείπει'
                page = steps.get((lid, i), '—') if include_pdf else f'`#/chapter-{lid}/{lid}-s{i}`'
                scene = '✓' if s.get('scene', {}).get('entities') else '—'
                cells = [i, s['title'], el, C.CHAPTER_EL.get(s['chapter'], s['chapter']), page, scene]
                L.append('| ' + ' | '.join(str(cell).replace('|', '\\|') for cell in cells) + ' |')
            if missing:
                L.append(f'\n⚠ Βήματα χωρίς ελληνικό κείμενο: {sorted(missing)}')
            L.append('')
    L += ['## 3. Συμπληρωματικά παραρτήματα', '',
          '- Αριθμοί αναφοράς και Back-of-the-envelope Estimation · HTML `#/estimation-reference` · ίδιος τίτλος στις σημειώσεις.',
          '- System Design Interview Framework · HTML `#/interview-framework` · ίδιος τίτλος στις σημειώσεις.', '',
          '## 4. Στοιχεία του ιστότοπου εκτός μαθημάτων', '',
          '| Στοιχείο | Κατάσταση στο site | Αντιμετώπιση |', '|---|---|---|',
          '| Πλοήγηση (μενού Course, 9 φάκελοι, 40 μαθήματα) | Λειτουργεί | Πίνακας περιεχομένων + bookmarks PDF· sidebar στην HTML |',
          '| Αναζήτηση μαθημάτων | Λειτουργεί | Αναζήτηση πλήρους κειμένου στην HTML (χωρίς τόνους, με snippets) |',
          '| Πρόοδος (π.χ. 3/3, 0/40) | Αποθηκεύεται στον browser | Πρόοδος ανά βήμα/κεφάλαιο σε localStorage στην HTML |',
          '| Dark mode | Λειτουργεί | Light/Dark στην HTML (σέβεται και τη ρύθμιση συστήματος) |',
          '| Χειριστήρια διαγράμματος (Replay, Pause, ←/→, R, Space, zoom) | Λειτουργούν | Stepper με ←/→, Space (παύση SMIL), «Όλα τα βήματα» στην HTML· αριθμημένα στιγμιότυπα στο PDF |',
          '| 21 γλώσσες UI (μεταξύ τους Ελληνικά) | Επιλογέας γλώσσας· τα μαθήματα μένουν στα αγγλικά | Όλο το υλικό γράφτηκε απευθείας στα ελληνικά |',
          '| Ανάγνωση φωναχτά (text-to-speech) | Υπάρχει στο bundle | Δεν μεταφέρθηκε (λειτουργία browser) |',
          '| «Practice», «Design Lab», «Cheatsheets» | Εμφανίζουν «coming soon» — χωρίς περιεχόμενο | Δεν υπάρχει περιεχόμενο να μεταφερθεί· ασκήσεις και cheat sheet δημιουργήθηκαν ως συμπληρωματικό υλικό |',
          '', '## 5. Περιορισμοί και τεχνικές επιλογές', '',
          '- **Διαγράμματα:** τα πρωτότυπα είναι ισομετρικά (2.5D) με κίνηση. Εδώ σχεδιάστηκαν εκ νέου ως επίπεδα 2D (κάτοψη) από τα δεδομένα κάθε σκηνής: ίδιοι κόμβοι, ετικέτες, συνδέσεις, καταστάσεις (CPU, νεκροί/υπερφορτωμένοι κόμβοι, tags) και ροές. Η διάταξη είναι προσαρμοσμένη (όχι pixel-perfect αντιγραφή).',
          '- **Κίνηση:** στο PDF οι ροές φαίνονται ως χρωματισμένες γραμμές με «πακέτα»· στην HTML τα πακέτα κινούνται (SVG/SMIL) κατά μήκος των συνδέσεων — προσέγγιση της ροής, όχι ακριβής αναπαραγωγή του χρονισμού του πρωτοτύπου.',
          '- **Κείμενο:** ελληνική απόδοση/παράφραση και όχι αυτούσια αντιγραφή, γιατί το site δεν δηλώνει άδεια χρήσης. Labels διαγραμμάτων, μετρικές και «Τι άλλαξε» παραμένουν στα αγγλικά.',
          '- **Μετρικές:** οι τιμές των chips υπολογίστηκαν με τις ίδιες συναρτήσεις μορφοποίησης της εφαρμογής.',
          '- **Testing, βήμα 10:** στη δομημένη πηγή της έκδοσης αποκαταστάθηκε η σύνδεση Checkout ↔ Payment provider. Ο προορισμός `pay` τεκμηριώνεται από τα γειτονικά βήματα και την περιγραφή της δοκιμής. Η τιμή `fail: 0.2` του στιγμιότυπου διατηρήθηκε ως ιδιότητα της σύνδεσης. Πρόκειται για τοπική διόρθωση της σκηνής.',
          '']
    out = os.path.join(ROOT, 'Coverage-Report.md')
    open(out, 'w', encoding='utf-8').write('\n'.join(L))
    print('saved', out)
