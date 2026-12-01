# QUALITY-AUDIT.md · System Design Handbook

_Έλεγχος 2026-12-01._

## Εύρος και checkpoint

Το αρχικό Handbook είχε 512 σελίδες και 745 bookmarks. Το Μέρος 9 εκτεινόταν στις 449–505 και το γλωσσάρι στις 506–512. Πριν από την αλλαγή προτεραιότητας έγινε οπτικός έλεγχος των 449–512 και ένα ενδιάμεσο build. Ο χρήστης στη συνέχεια ανέβαλε την εργασία στα PDF. Η παρούσα παράδοση καλύπτει HTML, Notes και Coverage Report. Το αρχικό αντίγραφο 121 εγγραφών αποθηκεύτηκε στο `_build/checkpoints/claude-2026-12-01/baseline.tar.gz`, με SHA-256 `fe24767690229ae3a4052d84d4829c39b857dc7094c0f3e66b761cf07321de1f`.

## Ευρήματα και διορθώσεις

| Σοβαρότητα | Εύρημα | Διόρθωση και αρχεία |
|---|---|---|
| Υψηλή | Το CAP παρουσίαζε την επικάλυψη quorums ως επαρκή για την τελευταία τιμή και το Raft παρέλειπε τον κανόνα για entries προηγούμενων terms. | Έγιναν ρητές οι παραδοχές overlap, οι εγγυήσεις ανά operation και το commit τρέχοντος term κατά πλειοψηφία, με έμμεσο commit του prefix. `16-cap.md`, `17-consensus.md`. |
| Υψηλή | Η σύγχρονη αντιγραφή παρουσιάστηκε ως απουσία lag και εγγύηση μηδενικής απώλειας. | Περιγράφηκαν receive / flush / apply, έγκυρος νέος leader, fencing και το μοντέλο αστοχίας των ACKed writes. `12-replication.md`, `24-redundancy.md`. |
| Υψηλή | Το παράδειγμα email άφηνε παράθυρο απώλειας μετά την εγγραφή του dedupe marker. Το chat παρουσίαζε χωριστά βήματα dedupe, sequence και write ως επαρκή. | Προστέθηκαν provider-side idempotency και επεξήγηση των δύο παραθύρων αστοχίας. Στο chat το sequence, το μήνυμα και η καταχώριση dedupe γίνονται ατομικά στο authoritative store. Το συμπληρωματικό διάγραμμα συνδέει τον LB με τους clients και τους gateways. `21-queues.md`, `40-design-chat.md`. |
| Υψηλή | Το S3 presigned URL περιγραφόταν ως άδεια μίας χρήσης. | Δηλώθηκε η επαναχρησιμοποίηση μέχρι τη λήξη. Προστέθηκαν conditional write και αμετάβλητο upload key ως επιλογές προστασίας εγγραφής. `19-files.md`. |
| Μέτρια | Cache-aside, λέξεις όπως «πάντα», και ενδεικτικά νούμερα έκρυβαν races ή προϋποθέσεις. | Το cache miss περιλαμβάνει το lookup, περιγράφεται το stale refill race, σημειώνονται οι παραδοχές M/M/1, availability σε σειρά και χωρητικότητα ανά ζώνη. Το rate limiting καλύπτει ατομικό increment/expiry. `02-latency-throughput.md`, `07-caching.md`, `22-pubsub.md`, `24-redundancy.md`, `25-rate-limiting.md`. |
| Μέτρια | Σε επτά μαθήματα ο αριθμός ή η σειρά στόχων διέφερε από το στιγμιότυπο του site. Ένας στόχος μπορούσε να δείχνει σε βήμα άλλου θέματος. | Ευθυγραμμίστηκαν οι στόχοι και τα αντίστοιχα βήματα στα Transactions, Microservices, Service Discovery, Batch & Stream, Authorization, Testing και HLD & LLD. |
| Μέτρια | Η αρχική σελίδα αντικαθιστούσε το αποθηκευμένο σημείο συνέχισης. Το βήμα «Τέλος» έμενε στο ίδιο σημείο και η προβολή όλων των βημάτων αναιρούσε την παύση. | Αποθηκεύεται τελευταίο βήμα ανά μάθημα, το «Τέλος οδηγού» πηγαίνει στην εμβάθυνση και η παύση εφαρμόζεται και στους δύο τρόπους προβολής. `_build/templates/web.js`. |
| Μέτρια | Η αναζήτηση έβλεπε μόνο τον πρώτο γειτονικό κόμβο ορισμένων headings. Σε κινητά οι τίτλοι βημάτων ξεπερνούσαν το viewport και το εικονίδιο αναζήτησης μπορούσε να μπλοκάρει tap. | Ευρετηρίαση των γειτονικών παραγράφων, λιστών και ορισμών. Προσαρμογή του step header, εστίαση σε ευρύ πεδίο σε μικρές οθόνες και διατήρηση του μετρητή προόδου ορατού. `web.js`, `web.css`, `book_web.py`. |
| Μέτρια | Στο Testing 10 η ακμή `sp` απορριπτόταν επειδή το `{"fail":0.2}` είχε καταχωριστεί ως προορισμός και τελευταίο σημείο. | Τα βήματα 9 και 11, η διαδρομή αργής ροής και η περιγραφή του βήματος 10 τεκμηριώνουν τον κόμβο `pay`. Στο `_build/data/lessons.json` αποκαταστάθηκε η σύνδεση Checkout ↔ Payment provider και το `fail: 0.2` μεταφέρθηκε στις ιδιότητές της. Το `_build/book_coverage.py` καταγράφει την τοπική διόρθωση. |
| Χαμηλή | Στα 390 px ο πίνακας μονάδων του Παραρτήματος Α έσπαγε λέξεις όπως «Μέγεθος» και «Δεκαδικές» μέσα στο κελί. | Στο `_build/templates/web.css` οι πίνακες των δύο παραρτημάτων σε μικρά πλάτη χρησιμοποιούν κανονική αναδίπλωση. |
| Μέτρια · εκκρεμεί επανέλεγχος | Στο αρχικό PDF, τίτλοι βημάτων χωρίζονταν από τα διαγράμματά τους. Η πρώτη ενδιάμεση παραγωγή είχε δύο ελλείποντα bookmarks παραρτημάτων. | Έγιναν αλλαγές σε `build.py`, `book.css` και `book_print.py` για page breaks και αντιστοίχιση μακρών headings. Η τελική εκτύπωση, το render και η επαλήθευση έχουν αναβληθεί. |

Ο τεχνικός έλεγχος χρησιμοποίησε τις επισκοπήσεις, τις ενότητες «Να θυμάσαι» και τις κάρτες, με στοχευμένη ανάγνωση των αντίστοιχων βημάτων, ασκήσεων και εμβαθύνσεων. Στα Θεμέλια ελέγχθηκαν διαδρομή request και υπολογισμοί. Στο Scaling ελέγχθηκαν οι προϋποθέσεις load balancing, stateless services, caching και CDN. Στα Δεδομένα ελέγχθηκαν access patterns, indexes, WAL, replication, partitioning, IDs, CAP, consensus, isolation και αρχεία. Στην Επικοινωνία ελέγχθηκαν API semantics, delivery, outbox και reconnect. Στην Αξιοπιστία και Αρχιτεκτονική ελέγχθηκαν availability, deadlines, observability, service discovery, compensations και streaming. Στην Ασφάλεια και Παράδοση ελέγχθηκαν οι εγγυήσεις authentication, authorization, encryption και deployment. Στα Ολοκληρωμένα Συστήματα ελέγχθηκαν οι παραδοχές capacity, τα failure modes και τα invariants των τριών μελετών.

- Consistency, quorum και commit. [Gilbert & Lynch, Perspectives on CAP](https://groups.csail.mit.edu/tds/papers/Gilbert/Brewer2.pdf), [Ongaro & Ousterhout, Raft §5.4.2](https://raft.github.io/raft.pdf)
- Replication, isolation και locking. [PostgreSQL, Synchronous Replication](https://www.postgresql.org/docs/17/warm-standby.html#SYNCHRONOUS-REPLICATION), [PostgreSQL, Transaction Isolation](https://www.postgresql.org/docs/16/transaction-iso.html), [PostgreSQL, Explicit Locking](https://www.postgresql.org/docs/17/explicit-locking.html)
- Caching, delivery και rate limiting. [Scaling Memcache at Facebook §3.2](https://www.usenix.org/system/files/conference/nsdi13/nsdi13-final170_update.pdf), [RFC 9111](https://www.rfc-editor.org/rfc/rfc9111.html), [Kafka Streams](https://kafka.apache.org/35/documentation/streams/core-concepts/), [Redis, INCR](https://redis.io/docs/latest/commands/incr/)
- Presigned URLs, transaction boundaries στη Spring και μετρικές παράδοσης. [Amazon S3, presigned URLs](https://docs.aws.amazon.com/AmazonS3/latest/userguide/using-presigned-url.html), [Spring, Declarative Transaction Management](https://docs.spring.io/spring-framework/reference/data-access/transaction/declarative.html), [DORA metrics](https://dora.dev/guides/dora-metrics/)

## Δοκιμές και πραγματικά αποτελέσματα

| Δοκιμή | Αποτέλεσμα |
|---|---|
| `_build/.venv/bin/python _build/tools/test_content.py` | Πέρασε. 9 ενότητες, 40 πηγές μαθημάτων, 445 βήματα και ισάριθμες μοναδικές διαδρομές Coverage Report, 136 wikilinks με υπαρκτό heading και δύο παραρτήματα στις σημειώσεις. |
| `QA_SCREENSHOTS=1 node _build/tools/test_web.mjs` | Πέρασε με Chrome 158 και `file://`, Chromium offline mode και μπλοκάρισμα εξωτερικών URL. 40 μαθήματα, 445 step SVGs, 54 διαδρομές σε καθένα από τα 320 και 390 px, μηδέν εξωτερικά requests, αποτυχημένα assets ή σφάλματα browser. Ελέγχθηκαν anchors, SVG references, ελληνικό κείμενο, appendices, αναζήτηση, dark/light, χειριστήρια, QA panels και επαναφορά θέματος, προόδου και τελευταίου βήματος μετά από επανεκκίνηση με το ίδιο προφίλ. |
| `node _build/tools/test_site.mjs` | Πέρασε. 40 διαδρομές ζωντανών μαθημάτων. Σε 14 σκηνές και από τις 9 ενότητες συμφώνησαν τίτλοι, μοναδικά SVG labels και metric chips με το ιστορικό DOM. Αποθηκεύτηκαν 5 στοχευμένα screenshots. |
| Αρχικός έλεγχος αναπαραγωγιμότητας με δύο διαδοχικά builds `web notes coverage-web` | Πέρασε. Τα τρία παραγόμενα αρχεία είχαν ίδιο SHA-256 στα δύο builds. |
| `npm ci` σε καθαρό υποφάκελο και `pip check` | Πέρασαν. Εγκαταστάθηκαν τα τέσσερα πακέτα από το lockfile και αντικαταστάθηκε ο παλιός symlink εξαρτήσεων με τον τοπικό φάκελο. Η Python αναφέρει συνεπείς εγκατεστημένες εξαρτήσεις. |

## Τελικός στοχευμένος έλεγχος εκτός PDF

| Έλεγχος | Αποτέλεσμα |
|---|---|
| Πηγαία αρχεία του build | Η σύγκριση με το αρχικό checkpoint εντόπισε αλλαγές και στα 40 Markdown κεφάλαια και δύο νέα `back-*.md`. Το `build('print')` παρήγαγε μόνο στη μνήμη τα αντίστοιχα HTML sections και TOC entries. Το κοινό `chapter_files()` εντόπισε 40 `@cheat` κάρτες για το Cheat Sheet. Η δοκιμή του κοινού renderer βρήκε 4 από 4 συνδέσεις στο Testing 10, με στατική ένδειξη `✕ 20%`. |
| Offline Chrome μέσω `file://`, 1360, 390 και 320 px | Πέρασε. Το Testing 10 εμφανίζει αμφίδρομο βέλος, κίνηση και την ένδειξη 20%. Το Παράρτημα Α περιλαμβάνει τέσσερις πίνακες, τρία λυμένα παραδείγματα και δύο συνδέσμους μαθημάτων. Το Β περιλαμβάνει και τα 15 βήματα, τον πίνακα API και το SVG της κράτησης με πέντε κόμβους και πέντε συνδέσεις. Δεν καταγράφηκε οριζόντια υπερχείλιση της σελίδας των παραρτημάτων ή σφάλμα JavaScript. |
| Παραρτήματα Obsidian Markdown | Οι σύνδεσμοι από τα περιεχόμενα οδηγούν στους σωστούς τίτλους. Διατηρήθηκαν όλες οι υποενότητες και οι γραμμές πινάκων, τα τρία `[!example]` callouts, τα 15 βήματα και το walkthrough. Ο έλεγχος έγινε στο Markdown. Η έκδοση σημειώσεων αποδίδει το walkthrough ως κείμενο και πίνακες. |
| Τελική αναδημιουργία HTML και Coverage Report | Η σύγκριση με την προηγούμενη έκδοση εντόπισε αλλαγές μόνο στο βήμα Testing 10, στο CSS των πινάκων των παραρτημάτων και στη σημείωση κάλυψης του βήματος. Το HTML έχει 7.613.233 bytes, το Coverage Report 910 γραμμές. Οι σημειώσεις έχουν το ίδιο SHA-256 και 3.351 γραμμές. |

Τα αποτελέσματα και τα screenshots βρίσκονται στο `_build/out/qa/final-non-pdf/`. Η παραγωγή και αξιολόγηση των δύο PDF παραμένει σε αναμονή. Τα ακριβή κριτήρια αποδοχής καταγράφονται στο [HANDOFF.md](HANDOFF.md).

Logs, screenshots και checksums βρίσκονται στο `_build/out/qa/`. Το επαληθευμένο δείγμα του site καταγράφεται στο `_build/data/site-spotcheck.json`.

## Όρια επαλήθευσης

- Η αντιστοίχιση 445 βημάτων επαληθεύτηκε με τα δύο ιστορικά τοπικά στιγμιότυπα και με την τελική offline έκδοση. Ο ζωντανός έλεγχος κάλυψε 14 σκηνές, με οπτική δειγματοληψία των σύνθετων διαγραμμάτων. Η κίνηση του online ισομετρικού renderer έχει διαφορετικό χρονισμό από τα offline SVG.
- Η αποκατάσταση της σύνδεσης στο Testing 10 είναι τοπική. Ο προορισμός συνάγεται από τις γειτονικές σκηνές και το κείμενο. Ο προηγούμενος ζωντανός έλεγχος τεκμηρίωσε τίτλο, labels και metric chips του βήματος.
- Η συμβατότητα Obsidian ελέγχθηκε δομικά για Markdown, callouts και wikilinks. Η offline εφαρμογή δοκιμάστηκε σε Google Chrome με το ίδιο browser profile και ίδιο file URL μεταξύ επανεκκινήσεων.
- Τα PDF παραμένουν στο ενδιάμεσο build πριν από την αναβολή. Εκκρεμούν η τελική εκτύπωση, ο οπτικός έλεγχος, τα bookmarks των παραρτημάτων και η επιβεβαιωμένη σελιδοποίηση.
