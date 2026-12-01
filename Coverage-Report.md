# Coverage Report — System Design Handbook

_Ενημέρωση: 2026-12-01 · Πηγή: [https://designed-to-scale.vercel.app](https://designed-to-scale.vercel.app) (Dilum Sanjaya)_

## 1. Σύνοψη

| Μέγεθος | Τοπική καταγραφή πρωτοτύπου | Πηγαίο υλικό έκδοσης |
|---|---|---|
| Ενότητες (Μέρη) | 9 | 9 |
| Μαθήματα (Κεφάλαια) | 40 | 40 |
| Βήματα / διαγράμματα | 445 | 445 |

Η ιστορική καταγραφή του Claude περιλαμβάνει δύο τοπικά στιγμιότυπα, ένα από το DOM του μαθήματος και ένα από τα δομημένα δεδομένα των σκηνών. Η γεννήτρια συγκρίνει εκ νέου τα IDs μαθημάτων και τους διατεταγμένους τίτλους και βρίσκει συμφωνία για **445 βήματα**.

Στις 2026-12-01 ελέγχθηκαν ανεξάρτητα στο ζωντανό site **40 διαδρομές μαθημάτων** και **14 επιλεγμένες σκηνές** με Playwright. Στο δείγμα συμφώνησαν οι τίτλοι, τα μοναδικά SVG labels και τα metric chips με την ιστορική καταγραφή. Η δειγματοληψία τεκμηριώνεται στο `_build/data/site-spotcheck.json`.

Η στήλη **Διάγραμμα** δείχνει την ύπαρξη σκηνής στα πηγαία δεδομένα. Ο offline έλεγχος στα παραγόμενα αρχεία τεκμηριώνεται στο [QUALITY-AUDIT.md](QUALITY-AUDIT.md).

Η στήλη **PDF** δίνει σελίδες από τα bookmarks του Handbook.

## 2. Αντιστοίχιση ανά μάθημα και βήμα

### Ενότητα 01 · Foundations → Μέρος 1 · Θεμέλια

#### 01. How a Request Travels — ✓ πηγή και βήματα

- Πρωτότυπο: [https://designed-to-scale.vercel.app/#/request-lifecycle/1](https://designed-to-scale.vercel.app/#/request-lifecycle/1)
- Κεφάλαιο 1 «Το ταξίδι ενός request» · PDF σελ. 8 · HTML `#/chapter-request-lifecycle`
- Στοιχεία πρωτοτύπου που μεταφέρθηκαν: 10 διαγράμματα (1 ανά βήμα), 1 πάνελ, 8 callouts, 8 λίστες «τι άλλαξε», 5 στόχοι, μετρικές όλων των βημάτων.
- Συμπληρωματικό υλικό: επισκόπηση ✓, εμβάθυνση ✓ (2 νέα/συγκριτικά διαγράμματα), να θυμάσαι ✓, 4 ερωτήσεις συνέντευξης, 4 ασκήσεις, cheat card ✓.

| # | Βήμα πρωτοτύπου (EN) | Τίτλος στο βιβλίο (EL) | Είδος | PDF | Διάγραμμα |
|---|---|---|---|---|---|
| 1 | Users say the shop feels slow | Οι χρήστες λένε ότι το κατάστημα είναι «αργό» | Πρόβλημα | 9 | ✓ |
| 2 | Find the address (DNS) | Βρες τη διεύθυνση (DNS) | Τεχνική | 9 | ✓ |
| 3 | Open a connection | Άνοιξε μια σύνδεση | Τεχνική | 10 | ✓ |
| 4 | Send the request | Στείλε το request | Τεχνική | 10 | ✓ |
| 5 | The server asks the database | Ο server ρωτά τη βάση δεδομένων | Τεχνική | 11 | ✓ |
| 6 | The response comes home | Το response επιστρέφει σπίτι | Λύση | 11 | ✓ |
| 7 | One page, forty more requests | Μία σελίδα, σαράντα επιπλέον requests | Τεχνική | 12 | ✓ |
| 8 | Case: one slow query | Περίπτωση: ένα αργό query | Πρόβλημα | 12 | ✓ |
| 9 | Case: a user in Sydney | Περίπτωση: ένας χρήστης στο Σίδνεϊ | Πρόβλημα | 13 | ✓ |
| 10 | Where the time went | Πού πήγε ο χρόνος | Ανακεφαλαίωση | 13 | ✓ |

#### 02. Latency & Throughput — ✓ πηγή και βήματα

- Πρωτότυπο: [https://designed-to-scale.vercel.app/#/latency-throughput/1](https://designed-to-scale.vercel.app/#/latency-throughput/1)
- Κεφάλαιο 2 «Δύο ερωτήματα για την ταχύτητα» · PDF σελ. 19 · HTML `#/chapter-latency-throughput`
- Στοιχεία πρωτοτύπου που μεταφέρθηκαν: 10 διαγράμματα (1 ανά βήμα), 8 πάνελ, 10 callouts, 8 λίστες «τι άλλαξε», 5 στόχοι, μετρικές όλων των βημάτων.
- Συμπληρωματικό υλικό: επισκόπηση ✓, εμβάθυνση ✓ (0 νέα/συγκριτικά διαγράμματα), να θυμάσαι ✓, 4 ερωτήσεις συνέντευξης, 4 ασκήσεις, cheat card ✓.

| # | Βήμα πρωτοτύπου (EN) | Τίτλος στο βιβλίο (EL) | Είδος | PDF | Διάγραμμα |
|---|---|---|---|---|---|
| 1 | Two different questions | Δύο διαφορετικά ερωτήματα | Προετοιμασία | 20 | ✓ |
| 2 | More users, same server | Περισσότεροι χρήστες, ίδιος server | Πρόβλημα | 20 | ✓ |
| 3 | The hockey stick | Το «μπαστούνι του χόκεϊ» | Πρόβλημα | 21 | ✓ |
| 4 | Averages hide the pain | Οι μέσοι όροι κρύβουν τον πόνο | Διαπίστωση | 21 | ✓ |
| 5 | Add capacity, buy back latency | Πρόσθεσε χωρητικότητα, «αγόρασε» πίσω latency | Λύση | 22 | ✓ |
| 6 | Distance is latency too | Και η απόσταση είναι latency | Διαπίστωση | 23 | ✓ |
| 7 | Little’s Law: how much is in flight | Little's Law: πόσα βρίσκονται «εν πτήσει» | Διαπίστωση | 23 | ✓ |
| 8 | One request, many servers | Ένα request, πολλοί servers | Πρόβλημα | 24 | ✓ |
| 9 | Batching: more throughput, a bit more latency | Batching: περισσότερο throughput, λίγο περισσότερη latency | Trade-off | 25 | ✓ |
| 10 | Recap | Ανακεφαλαίωση | Ανακεφαλαίωση | 25 | ✓ |

#### 03. Napkin Math — ✓ πηγή και βήματα

- Πρωτότυπο: [https://designed-to-scale.vercel.app/#/napkin-math/1](https://designed-to-scale.vercel.app/#/napkin-math/1)
- Κεφάλαιο 3 «Υπολογισμοί «στο πόδι»» · PDF σελ. 30 · HTML `#/chapter-napkin-math`
- Στοιχεία πρωτοτύπου που μεταφέρθηκαν: 9 διαγράμματα (1 ανά βήμα), 9 πάνελ, 8 callouts, 6 λίστες «τι άλλαξε», 5 στόχοι, μετρικές όλων των βημάτων.
- Συμπληρωματικό υλικό: επισκόπηση ✓, εμβάθυνση ✓ (1 νέα/συγκριτικά διαγράμματα), να θυμάσαι ✓, 3 ερωτήσεις συνέντευξης, 4 ασκήσεις, cheat card ✓.

| # | Βήμα πρωτοτύπου (EN) | Τίτλος στο βιβλίο (EL) | Είδος | PDF | Διάγραμμα |
|---|---|---|---|---|---|
| 1 | Will one server do? | Αρκεί ένας server; | Πρόβλημα | 31 | ✓ |
| 2 | Daily users → requests per second | Από ημερήσιους χρήστες σε requests/s | Τεχνική | 31 | ✓ |
| 3 | Plan for the peak, not the average | Σχεδίασε για την αιχμή, όχι για τον μέσο όρο | Διαπίστωση | 32 | ✓ |
| 4 | How many servers? | Πόσοι servers; | Λύση | 32 | ✓ |
| 5 | How much storage? | Πόσος αποθηκευτικός χώρος; | Τεχνική | 33 | ✓ |
| 6 | How much network? | Πόσο δίκτυο; | Τεχνική | 34 | ✓ |
| 7 | Will it fit in memory? | Χωράει στη μνήμη; | Τεχνική | 35 | ✓ |
| 8 | Numbers worth memorising | Αριθμοί που αξίζει να απομνημονεύσεις | Διαπίστωση | 36 | ✓ |
| 9 | Recap | Ανακεφαλαίωση | Ανακεφαλαίωση | 37 | ✓ |

### Ενότητα 02 · Scaling → Μέρος 2 · Κλιμάκωση (Scaling)

#### 04. Vertical vs Horizontal Scaling — ✓ πηγή και βήματα

- Πρωτότυπο: [https://designed-to-scale.vercel.app/#/vertical-horizontal/1](https://designed-to-scale.vercel.app/#/vertical-horizontal/1)
- Κεφάλαιο 4 «Μεγαλύτερο μηχάνημα ή περισσότερα μηχανήματα;» · PDF σελ. 43 · HTML `#/chapter-vertical-horizontal`
- Στοιχεία πρωτοτύπου που μεταφέρθηκαν: 11 διαγράμματα (1 ανά βήμα), 0 πάνελ, 11 callouts, 9 λίστες «τι άλλαξε», 5 στόχοι, μετρικές όλων των βημάτων.
- Συμπληρωματικό υλικό: επισκόπηση ✓, εμβάθυνση ✓ (1 νέα/συγκριτικά διαγράμματα), να θυμάσαι ✓, 3 ερωτήσεις συνέντευξης, 3 ασκήσεις, cheat card ✓.

| # | Βήμα πρωτοτύπου (EN) | Τίτλος στο βιβλίο (EL) | Είδος | PDF | Διάγραμμα |
|---|---|---|---|---|---|
| 1 | It starts with one server | Όλα ξεκινούν με έναν server | Προετοιμασία | 44 | ✓ |
| 2 | Then you go viral | Και μετά γίνεσαι viral | Πρόβλημα | 44 | ✓ |
| 3 | Way 1 — scale up | Τρόπος 1 — scale up | Λύση | 45 | ✓ |
| 4 | …until you hit the ceiling | …μέχρι να χτυπήσεις το ταβάνι | Trade-off | 45 | ✓ |
| 5 | …and it’s a single point of failure | …και είναι single point of failure | Πρόβλημα | 46 | ✓ |
| 6 | Way 2 — scale out | Τρόπος 2 — scale out | Λύση | 46 | ✓ |
| 7 | Peak capacity, idle all night | Χωρητικότητα αιχμής, άεργη όλη τη νύχτα | Πρόβλημα | 47 | ✓ |
| 8 | Autoscaling: follow the demand | Autoscaling: ακολούθησε τη ζήτηση | Λύση | 47 | ✓ |
| 9 | Case: the flash sale | Περίπτωση: η flash sale | Πρόβλημα | 48 | ✓ |
| 10 | But who sends users where? | Ποιος όμως στέλνει τους χρήστες πού; | Πρόβλημα | 48 | ✓ |
| 11 | Recap: up vs out | Ανακεφαλαίωση: up ή out | Ανακεφαλαίωση | 49 | ✓ |

#### 05. Load Balancing — ✓ πηγή και βήματα

- Πρωτότυπο: [https://designed-to-scale.vercel.app/#/load-balancing/1](https://designed-to-scale.vercel.app/#/load-balancing/1)
- Κεφάλαιο 5 «Μία εξώπορτα για πολλούς servers» · PDF σελ. 54 · HTML `#/chapter-load-balancing`
- Στοιχεία πρωτοτύπου που μεταφέρθηκαν: 12 διαγράμματα (1 ανά βήμα), 0 πάνελ, 12 callouts, 10 λίστες «τι άλλαξε», 5 στόχοι, μετρικές όλων των βημάτων.
- Συμπληρωματικό υλικό: επισκόπηση ✓, εμβάθυνση ✓ (1 νέα/συγκριτικά διαγράμματα), να θυμάσαι ✓, 4 ερωτήσεις συνέντευξης, 3 ασκήσεις, cheat card ✓.

| # | Βήμα πρωτοτύπου (EN) | Τίτλος στο βιβλίο (EL) | Είδος | PDF | Διάγραμμα |
|---|---|---|---|---|---|
| 1 | Three servers, one address | Τρεις servers, μία διεύθυνση | Πρόβλημα | 55 | ✓ |
| 2 | Put a load balancer in front | Βάλε έναν load balancer μπροστά | Λύση | 55 | ✓ |
| 3 | Round robin: take turns | Round robin: με τη σειρά | Τεχνική | 56 | ✓ |
| 4 | When requests aren’t equal | Όταν τα requests δεν είναι ίσα | Πρόβλημα | 56 | ✓ |
| 5 | Least connections | Least connections | Τεχνική | 57 | ✓ |
| 6 | Health checks route around failure | Τα health checks παρακάμπτουν τις αποτυχίες | Τεχνική | 57 | ✓ |
| 7 | Who balances the balancer? | Ποιος «ζυγίζει» τον ζυγιστή; | Πρόβλημα | 58 | ✓ |
| 8 | Add a standby | Πρόσθεσε έναν standby | Λύση | 58 | ✓ |
| 9 | Failover in seconds | Failover σε δευτερόλεπτα | Λύση | 59 | ✓ |
| 10 | Route by what’s in the request | Δρομολόγηση με βάση το περιεχόμενο του request | Τεχνική | 59 | ✓ |
| 11 | Case: deploying without downtime | Περίπτωση: deploy χωρίς downtime | Τεχνική | 60 | ✓ |
| 12 | Recap | Ανακεφαλαίωση | Ανακεφαλαίωση | 60 | ✓ |

#### 06. Stateless Services — ✓ πηγή και βήματα

- Πρωτότυπο: [https://designed-to-scale.vercel.app/#/stateless/1](https://designed-to-scale.vercel.app/#/stateless/1)
- Κεφάλαιο 6 «Κάθε server πρέπει να μπορεί να εξυπηρετήσει κάθε request» · PDF σελ. 65 · HTML `#/chapter-stateless`
- Στοιχεία πρωτοτύπου που μεταφέρθηκαν: 10 διαγράμματα (1 ανά βήμα), 0 πάνελ, 10 callouts, 8 λίστες «τι άλλαξε», 5 στόχοι, μετρικές όλων των βημάτων.
- Συμπληρωματικό υλικό: επισκόπηση ✓, εμβάθυνση ✓ (1 νέα/συγκριτικά διαγράμματα), να θυμάσαι ✓, 3 ερωτήσεις συνέντευξης, 3 ασκήσεις, cheat card ✓.

| # | Βήμα πρωτοτύπου (EN) | Τίτλος στο βιβλίο (EL) | Είδος | PDF | Διάγραμμα |
|---|---|---|---|---|---|
| 1 | Alice logs in | Η Alice συνδέεται | Προετοιμασία | 66 | ✓ |
| 2 | Her next request lands elsewhere | Το επόμενο request της πάει αλλού | Πρόβλημα | 66 | ✓ |
| 3 | Fix 1: sticky sessions | Λύση 1: sticky sessions | Λύση | 67 | ✓ |
| 4 | …until Server A dies | …μέχρι να πεθάνει ο Server A | Πρόβλημα | 67 | ✓ |
| 5 | Fix 2: move the state out | Λύση 2: βγάλε την κατάσταση έξω | Λύση | 68 | ✓ |
| 6 | Now losing a server is a non-event | Τώρα η απώλεια ενός server είναι «μη γεγονός» | Διαπίστωση | 68 | ✓ |
| 7 | Or: let the request carry it | Ή: άσε το request να την κουβαλά | Τεχνική | 69 | ✓ |
| 8 | Case: files on a local disk | Περίπτωση: αρχεία σε τοπικό δίσκο | Πρόβλημα | 69 | ✓ |
| 9 | Put files in object storage | Βάλε τα αρχεία σε object storage | Λύση | 70 | ✓ |
| 10 | Recap | Ανακεφαλαίωση | Ανακεφαλαίωση | 70 | ✓ |

#### 07. Caching — ✓ πηγή και βήματα

- Πρωτότυπο: [https://designed-to-scale.vercel.app/#/caching/1](https://designed-to-scale.vercel.app/#/caching/1)
- Κεφάλαιο 7 «Κράτα τις απαντήσεις κάπου πολύ πιο γρήγορο» · PDF σελ. 74 · HTML `#/chapter-caching`
- Στοιχεία πρωτοτύπου που μεταφέρθηκαν: 13 διαγράμματα (1 ανά βήμα), 5 πάνελ, 13 callouts, 9 λίστες «τι άλλαξε», 5 στόχοι, μετρικές όλων των βημάτων.
- Συμπληρωματικό υλικό: επισκόπηση ✓, εμβάθυνση ✓ (1 νέα/συγκριτικά διαγράμματα), να θυμάσαι ✓, 4 ερωτήσεις συνέντευξης, 4 ασκήσεις, cheat card ✓.

| # | Βήμα πρωτοτύπου (EN) | Τίτλος στο βιβλίο (EL) | Είδος | PDF | Διάγραμμα |
|---|---|---|---|---|---|
| 1 | Every page hits the database | Κάθε σελίδα χτυπά τη βάση | Πρόβλημα | 75 | ✓ |
| 2 | The same few things, over and over | Τα ίδια λίγα πράγματα, ξανά και ξανά | Διαπίστωση | 75 | ✓ |
| 3 | Put a cache in front | Βάλε μια cache μπροστά | Λύση | 76 | ✓ |
| 4 | Hit rate is everything | Το hit rate είναι το παν | Τεχνική | 76 | ✓ |
| 5 | The price changed. The cache didn’t. | Η τιμή άλλαξε. Η cache όχι. | Πρόβλημα | 77 | ✓ |
| 6 | Invalidate on write, expire with a TTL | Invalidate στην εγγραφή, λήξη με TTL | Λύση | 78 | ✓ |
| 7 | Memory runs out | Η μνήμη τελειώνει | Trade-off | 79 | ✓ |
| 8 | Case: the cache stampede | Περίπτωση: το cache stampede | Πρόβλημα | 80 | ✓ |
| 9 | Let one request refill it | Άσε ένα request να το ξαναγεμίσει | Λύση | 80 | ✓ |
| 10 | Case: asking for what isn’t there | Περίπτωση: ερωτήσεις για ό,τι δεν υπάρχει | Πρόβλημα | 81 | ✓ |
| 11 | Remember the “no” as well | Θυμήσου και το «όχι» | Λύση | 82 | ✓ |
| 12 | Caches everywhere | Caches παντού | Διαπίστωση | 83 | ✓ |
| 13 | Recap | Ανακεφαλαίωση | Ανακεφαλαίωση | 83 | ✓ |

#### 08. Content Delivery — ✓ πηγή και βήματα

- Πρωτότυπο: [https://designed-to-scale.vercel.app/#/cdn/1](https://designed-to-scale.vercel.app/#/cdn/1)
- Κεφάλαιο 8 «Αντίγραφα κοντά στους χρήστες σου» · PDF σελ. 89 · HTML `#/chapter-cdn`
- Στοιχεία πρωτοτύπου που μεταφέρθηκαν: 10 διαγράμματα (1 ανά βήμα), 1 πάνελ, 10 callouts, 7 λίστες «τι άλλαξε», 5 στόχοι, μετρικές όλων των βημάτων.
- Συμπληρωματικό υλικό: επισκόπηση ✓, εμβάθυνση ✓ (1 νέα/συγκριτικά διαγράμματα), να θυμάσαι ✓, 3 ερωτήσεις συνέντευξης, 3 ασκήσεις, cheat card ✓.

| # | Βήμα πρωτοτύπου (EN) | Τίτλος στο βιβλίο (EL) | Είδος | PDF | Διάγραμμα |
|---|---|---|---|---|---|
| 1 | Your users are far away | Οι χρήστες σου είναι μακριά | Πρόβλημα | 90 | ✓ |
| 2 | Most bytes are the same for everyone | Τα περισσότερα bytes είναι ίδια για όλους | Διαπίστωση | 90 | ✓ |
| 3 | Put copies at the edge | Βάλε αντίγραφα στο edge | Λύση | 91 | ✓ |
| 4 | First requests are misses | Τα πρώτα requests είναι misses | Τεχνική | 92 | ✓ |
| 5 | You ship a new logo. Nobody sees it. | Ανεβάζεις νέο logo. Δεν το βλέπει κανείς. | Πρόβλημα | 93 | ✓ |
| 6 | Give every version a new name | Δώσε σε κάθε έκδοση νέο όνομα | Λύση | 94 | ✓ |
| 7 | Spikes hit the edge, not you | Οι αιχμές χτυπούν το edge, όχι εσένα | Διαπίστωση | 95 | ✓ |
| 8 | Case: never cache someone’s cart | Περίπτωση: μην κάνεις ποτέ cache το καλάθι κάποιου | Πρόβλημα | 96 | ✓ |
| 9 | Origin shield: one more layer | Origin shield: ένα ακόμη επίπεδο | Τεχνική | 97 | ✓ |
| 10 | Recap | Ανακεφαλαίωση | Ανακεφαλαίωση | 98 | ✓ |

### Ενότητα 03 · Data & Storage → Μέρος 3 · Δεδομένα & Αποθήκευση

#### 09. SQL vs NoSQL — ✓ πηγή και βήματα

- Πρωτότυπο: [https://designed-to-scale.vercel.app/#/sql-nosql/1](https://designed-to-scale.vercel.app/#/sql-nosql/1)
- Κεφάλαιο 9 «Πίνακες, έγγραφα ή απλά κλειδιά» · PDF σελ. 103 · HTML `#/chapter-sql-nosql`
- Στοιχεία πρωτοτύπου που μεταφέρθηκαν: 10 διαγράμματα (1 ανά βήμα), 5 πάνελ, 10 callouts, 6 λίστες «τι άλλαξε», 5 στόχοι, μετρικές όλων των βημάτων.
- Συμπληρωματικό υλικό: επισκόπηση ✓, εμβάθυνση ✓ (1 νέα/συγκριτικά διαγράμματα), να θυμάσαι ✓, 3 ερωτήσεις συνέντευξης, 3 ασκήσεις, cheat card ✓.

| # | Βήμα πρωτοτύπου (EN) | Τίτλος στο βιβλίο (EL) | Είδος | PDF | Διάγραμμα |
|---|---|---|---|---|---|
| 1 | Data in tables | Δεδομένα σε πίνακες | Προετοιμασία | 104 | ✓ |
| 2 | All or nothing: transactions | Όλα ή τίποτα: transactions | Τεχνική | 104 | ✓ |
| 3 | Growing pains | Πόνοι ανάπτυξης | Πρόβλημα | 105 | ✓ |
| 4 | Documents: each record its own shape | Έγγραφα: κάθε εγγραφή με το δικό της σχήμα | Λύση | 105 | ✓ |
| 5 | Key–value: just look it up | Key-value: απλώς ψάξ' το | Τεχνική | 106 | ✓ |
| 6 | What NoSQL gives up | Τι θυσιάζει το NoSQL | Trade-off | 107 | ✓ |
| 7 | Use each where it fits | Χρησιμοποίησε το καθένα εκεί που ταιριάζει | Λύση | 108 | ✓ |
| 8 | Case: “red running shoes” | Περίπτωση: «κόκκινα παπούτσια τρεξίματος» | Πρόβλημα | 109 | ✓ |
| 9 | More specialised stores | Ακόμα πιο εξειδικευμένες βάσεις | Διαπίστωση | 110 | ✓ |
| 10 | Recap | Ανακεφαλαίωση | Ανακεφαλαίωση | 111 | ✓ |

#### 10. Indexes — ✓ πηγή και βήματα

- Πρωτότυπο: [https://designed-to-scale.vercel.app/#/indexes/1](https://designed-to-scale.vercel.app/#/indexes/1)
- Κεφάλαιο 10 «Το ευρετήριο που κάνει τα δευτερόλεπτα milliseconds» · PDF σελ. 115 · HTML `#/chapter-indexes`
- Στοιχεία πρωτοτύπου που μεταφέρθηκαν: 11 διαγράμματα (1 ανά βήμα), 7 πάνελ, 11 callouts, 7 λίστες «τι άλλαξε», 5 στόχοι, μετρικές όλων των βημάτων.
- Συμπληρωματικό υλικό: επισκόπηση ✓, εμβάθυνση ✓ (1 νέα/συγκριτικά διαγράμματα), να θυμάσαι ✓, 3 ερωτήσεις συνέντευξης, 4 ασκήσεις, cheat card ✓.

| # | Βήμα πρωτοτύπου (EN) | Τίτλος στο βιβλίο (EL) | Είδος | PDF | Διάγραμμα |
|---|---|---|---|---|---|
| 1 | Finding one user takes two seconds | Η εύρεση ενός χρήστη κοστίζει δύο δευτερόλεπτα | Πρόβλημα | 116 | ✓ |
| 2 | How a phone book does it | Πώς το κάνει ένας τηλεφωνικός κατάλογος | Διαπίστωση | 117 | ✓ |
| 3 | Add an index | Πρόσθεσε έναν index | Λύση | 118 | ✓ |
| 4 | Why B-trees stay shallow | Γιατί τα B-trees μένουν ρηχά | Τεχνική | 119 | ✓ |
| 5 | Every index makes writes slower | Κάθε index κάνει τις εγγραφές πιο αργές | Trade-off | 120 | ✓ |
| 6 | Composite indexes: order matters | Composite indexes: η σειρά μετράει | Τεχνική | 121 | ✓ |
| 7 | Case: queries the index can’t help | Περίπτωση: queries που ο index δεν μπορεί να βοηθήσει | Πρόβλημα | 122 | ✓ |
| 8 | Case: the index nobody uses | Περίπτωση: ο index που δεν χρησιμοποιεί κανείς | Πρόβλημα | 123 | ✓ |
| 9 | Ask the database: EXPLAIN | Ρώτα τη βάση: EXPLAIN | Τεχνική | 124 | ✓ |
| 10 | Covering indexes: skip the table | Covering indexes: παράκαμψε τον πίνακα | Τεχνική | 125 | ✓ |
| 11 | Recap | Ανακεφαλαίωση | Ανακεφαλαίωση | 126 | ✓ |

#### 11. Storage Engines — ✓ πηγή και βήματα

- Πρωτότυπο: [https://designed-to-scale.vercel.app/#/storage-engines/1](https://designed-to-scale.vercel.app/#/storage-engines/1)
- Κεφάλαιο 11 «Τι κάνει πραγματικά η βάση με μια εγγραφή» · PDF σελ. 131 · HTML `#/chapter-storage-engines`
- Στοιχεία πρωτοτύπου που μεταφέρθηκαν: 13 διαγράμματα (1 ανά βήμα), 1 πάνελ, 13 callouts, 10 λίστες «τι άλλαξε», 5 στόχοι, μετρικές όλων των βημάτων.
- Συμπληρωματικό υλικό: επισκόπηση ✓, εμβάθυνση ✓ (1 νέα/συγκριτικά διαγράμματα), να θυμάσαι ✓, 3 ερωτήσεις συνέντευξης, 3 ασκήσεις, cheat card ✓.

| # | Βήμα πρωτοτύπου (EN) | Τίτλος στο βιβλίο (EL) | Είδος | PDF | Διάγραμμα |
|---|---|---|---|---|---|
| 1 | Memory and disk | Μνήμη και δίσκος | Προετοιμασία | 132 | ✓ |
| 2 | Fast and wrong: memory first, disk whenever | Γρήγορο και λάθος: πρώτα μνήμη, δίσκος «κάποτε» | Πρόβλημα | 133 | ✓ |
| 3 | Write it down first: the write-ahead log | Γράψ' το πρώτα: το write-ahead log | Λύση | 134 | ✓ |
| 4 | Case: how sure is “saved”? | Περίπτωση: πόσο σίγουρο είναι το «αποθηκεύτηκε»; | Trade-off | 135 | ✓ |
| 5 | The log can’t grow for ever | Το log δεν μπορεί να μεγαλώνει για πάντα | Τεχνική | 136 | ✓ |
| 6 | The classic engine: pages and B-trees, updated in place | Ο κλασικός engine: σελίδες και B-trees, ενημέρωση στη θέση τους | Διαπίστωση | 137 | ✓ |
| 7 | Case: a firehose of writes | Περίπτωση: ένας «πυροσβεστικός κρουνός» εγγραφών | Πρόβλημα | 138 | ✓ |
| 8 | Never update in place: the LSM-tree | Ποτέ ενημέρωση στη θέση: το LSM-tree | Λύση | 139 | ✓ |
| 9 | Case: where is my key? | Περίπτωση: πού είναι το κλειδί μου; | Πρόβλημα | 140 | ✓ |
| 10 | Compaction: tidying up in the background | Compaction: τακτοποίηση στο παρασκήνιο | Τεχνική | 141 | ✓ |
| 11 | B-tree or LSM? | B-tree ή LSM; | Trade-off | 142 | ✓ |
| 12 | Case: rows or columns? | Περίπτωση: γραμμές ή στήλες; | Διαπίστωση | 143 | ✓ |
| 13 | Recap | Ανακεφαλαίωση | Ανακεφαλαίωση | 144 | ✓ |

#### 12. Replication — ✓ πηγή και βήματα

- Πρωτότυπο: [https://designed-to-scale.vercel.app/#/replication/1](https://designed-to-scale.vercel.app/#/replication/1)
- Κεφάλαιο 12 «Αντίγραφα της βάσης σε πολλά μηχανήματα» · PDF σελ. 148 · HTML `#/chapter-replication`
- Στοιχεία πρωτοτύπου που μεταφέρθηκαν: 11 διαγράμματα (1 ανά βήμα), 2 πάνελ, 11 callouts, 8 λίστες «τι άλλαξε», 5 στόχοι, μετρικές όλων των βημάτων.
- Συμπληρωματικό υλικό: επισκόπηση ✓, εμβάθυνση ✓ (1 νέα/συγκριτικά διαγράμματα), να θυμάσαι ✓, 3 ερωτήσεις συνέντευξης, 3 ασκήσεις, cheat card ✓.

| # | Βήμα πρωτοτύπου (EN) | Τίτλος στο βιβλίο (EL) | Είδος | PDF | Διάγραμμα |
|---|---|---|---|---|---|
| 1 | One database, doing everything | Μία βάση που κάνει τα πάντα | Πρόβλημα | 149 | ✓ |
| 2 | Keep copies: leader and followers | Κράτα αντίγραφα: leader και followers | Λύση | 149 | ✓ |
| 3 | Send reads to the followers | Στείλε τις αναγνώσεις στους followers | Λύση | 150 | ✓ |
| 4 | Copies lag behind | Τα αντίγραφα μένουν πίσω | Πρόβλημα | 150 | ✓ |
| 5 | Read your own writes | Διάβασε τις δικές σου εγγραφές | Τεχνική | 151 | ✓ |
| 6 | The leader dies | Ο leader πεθαίνει | Πρόβλημα | 151 | ✓ |
| 7 | Failover: promote a follower | Failover: προβίβασε έναν follower | Λύση | 152 | ✓ |
| 8 | Case: the 20-minute report | Περίπτωση: η αναφορά των 20 λεπτών | Πρόβλημα | 152 | ✓ |
| 9 | Case: the migration with no WHERE | Περίπτωση: το migration χωρίς WHERE | Πρόβλημα | 153 | ✓ |
| 10 | Three ways to replicate | Τρεις τρόποι replication | Διαπίστωση | 154 | ✓ |
| 11 | Recap | Ανακεφαλαίωση | Ανακεφαλαίωση | 154 | ✓ |

#### 13. Sharding — ✓ πηγή και βήματα

- Πρωτότυπο: [https://designed-to-scale.vercel.app/#/sharding/1](https://designed-to-scale.vercel.app/#/sharding/1)
- Κεφάλαιο 13 «Μοίρασε τα δεδομένα σε πολλά μηχανήματα» · PDF σελ. 159 · HTML `#/chapter-sharding`
- Στοιχεία πρωτοτύπου που μεταφέρθηκαν: 9 διαγράμματα (1 ανά βήμα), 4 πάνελ, 9 callouts, 7 λίστες «τι άλλαξε», 5 στόχοι, μετρικές όλων των βημάτων.
- Συμπληρωματικό υλικό: επισκόπηση ✓, εμβάθυνση ✓ (1 νέα/συγκριτικά διαγράμματα), να θυμάσαι ✓, 3 ερωτήσεις συνέντευξης, 3 ασκήσεις, cheat card ✓.

| # | Βήμα πρωτοτύπου (EN) | Τίτλος στο βιβλίο (EL) | Είδος | PDF | Διάγραμμα |
|---|---|---|---|---|---|
| 1 | Too big for one machine | Πολύ μεγάλο για ένα μηχάνημα | Πρόβλημα | 160 | ✓ |
| 2 | Split the data: sharding | Μοίρασε τα δεδομένα: sharding | Λύση | 160 | ✓ |
| 3 | Ranges create hot spots | Τα εύρη δημιουργούν hot spots | Πρόβλημα | 161 | ✓ |
| 4 | Hash the key | Κάνε hash το κλειδί | Λύση | 161 | ✓ |
| 5 | Case: the celebrity | Περίπτωση: η διασημότητα | Πρόβλημα | 162 | ✓ |
| 6 | Cache it, or split it | Κάνε το cache ή σπάσ' το | Λύση | 163 | ✓ |
| 7 | Queries that span every shard | Queries που απλώνονται σε κάθε shard | Trade-off | 163 | ✓ |
| 8 | Adding a shard moves almost everything | Η προσθήκη shard μετακινεί σχεδόν τα πάντα | Πρόβλημα | 164 | ✓ |
| 9 | Recap | Ανακεφαλαίωση | Ανακεφαλαίωση | 165 | ✓ |

#### 14. Consistent Hashing — ✓ πηγή και βήματα

- Πρωτότυπο: [https://designed-to-scale.vercel.app/#/consistent-hashing/1](https://designed-to-scale.vercel.app/#/consistent-hashing/1)
- Κεφάλαιο 14 «Πρόσθεσε servers, μετακίνησε ελάχιστα δεδομένα» · PDF σελ. 169 · HTML `#/chapter-consistent-hashing`
- Στοιχεία πρωτοτύπου που μεταφέρθηκαν: 10 διαγράμματα (1 ανά βήμα), 2 πάνελ, 10 callouts, 8 λίστες «τι άλλαξε», 5 στόχοι, μετρικές όλων των βημάτων.
- Συμπληρωματικό υλικό: επισκόπηση ✓, εμβάθυνση ✓ (1 νέα/συγκριτικά διαγράμματα), να θυμάσαι ✓, 3 ερωτήσεις συνέντευξης, 3 ασκήσεις, cheat card ✓.

| # | Βήμα πρωτοτύπου (EN) | Τίτλος στο βιβλίο (EL) | Είδος | PDF | Διάγραμμα |
|---|---|---|---|---|---|
| 1 | hash % N breaks when N changes | Το hash % N σπάει όταν αλλάζει το N | Πρόβλημα | 169 | ✓ |
| 2 | Bend the hash space into a ring | Λύγισε τον χώρο των hashes σε δακτύλιο | Τεχνική | 170 | ✓ |
| 3 | Each key goes clockwise | Κάθε κλειδί πηγαίνει δεξιόστροφα | Τεχνική | 171 | ✓ |
| 4 | Adding a server moves one arc | Η προσθήκη server μετακινεί ένα τόξο | Λύση | 171 | ✓ |
| 5 | Removing a server moves one arc too | Και η αφαίρεση server μετακινεί ένα τόξο | Τεχνική | 172 | ✓ |
| 6 | Random positions, uneven arcs | Τυχαίες θέσεις, άνισα τόξα | Πρόβλημα | 172 | ✓ |
| 7 | Virtual nodes even it out | Τα virtual nodes το εξισορροπούν | Λύση | 173 | ✓ |
| 8 | Copies on the next servers clockwise | Αντίγραφα στους επόμενους servers δεξιόστροφα | Τεχνική | 173 | ✓ |
| 9 | Case: growing a cache cluster | Περίπτωση: μεγαλώνοντας ένα cluster cache | Διαπίστωση | 174 | ✓ |
| 10 | Recap | Ανακεφαλαίωση | Ανακεφαλαίωση | 174 | ✓ |

#### 15. Unique IDs at Scale — ✓ πηγή και βήματα

- Πρωτότυπο: [https://designed-to-scale.vercel.app/#/unique-ids/1](https://designed-to-scale.vercel.app/#/unique-ids/1)
- Κεφάλαιο 15 «Ένα όνομα για κάθε γραμμή, χωρίς κοινό μετρητή» · PDF σελ. 179 · HTML `#/chapter-unique-ids`
- Στοιχεία πρωτοτύπου που μεταφέρθηκαν: 12 διαγράμματα (1 ανά βήμα), 6 πάνελ, 12 callouts, 9 λίστες «τι άλλαξε», 5 στόχοι, μετρικές όλων των βημάτων.
- Συμπληρωματικό υλικό: επισκόπηση ✓, εμβάθυνση ✓ (2 νέα/συγκριτικά διαγράμματα), να θυμάσαι ✓, 3 ερωτήσεις συνέντευξης, 3 ασκήσεις, cheat card ✓.

| # | Βήμα πρωτοτύπου (EN) | Τίτλος στο βιβλίο (EL) | Είδος | PDF | Διάγραμμα |
|---|---|---|---|---|---|
| 1 | Every row needs a name | Κάθε γραμμή χρειάζεται ένα όνομα | Προετοιμασία | 180 | ✓ |
| 2 | Two shards, two counters | Δύο shards, δύο μετρητές | Πρόβλημα | 180 | ✓ |
| 3 | Way 1 — one counter for everyone | Τρόπος 1 — ένας μετρητής για όλους | Λύση | 181 | ✓ |
| 4 | Hand out blocks, not single numbers | Δώσε μπλοκ, όχι μεμονωμένους αριθμούς | Τεχνική | 181 | ✓ |
| 5 | Way 2 — pick a number nobody else will | Τρόπος 2 — διάλεξε έναν αριθμό που κανείς άλλος δεν θα διαλέξει | Λύση | 182 | ✓ |
| 6 | Case: random ids and the index | Περίπτωση: τυχαία ids και ο index | Πρόβλημα | 182 | ✓ |
| 7 | Put the time in front | Βάλε τον χρόνο μπροστά | Λύση | 183 | ✓ |
| 8 | Way 3 — Snowflake ids | Τρόπος 3 — Snowflake ids | Λύση | 184 | ✓ |
| 9 | Case: the clock steps back | Περίπτωση: το ρολόι πηγαίνει πίσω | Πρόβλημα | 185 | ✓ |
| 10 | Case: what an id gives away | Περίπτωση: τι «μαρτυρά» ένα id | Trade-off | 185 | ✓ |
| 11 | Which id for which job | Ποιο id για ποια δουλειά | Trade-off | 186 | ✓ |
| 12 | Recap | Ανακεφαλαίωση | Ανακεφαλαίωση | 187 | ✓ |

#### 16. CAP & Consistency — ✓ πηγή και βήματα

- Πρωτότυπο: [https://designed-to-scale.vercel.app/#/cap/1](https://designed-to-scale.vercel.app/#/cap/1)
- Κεφάλαιο 16 «Σωστό ή διαθέσιμο, όταν σπάει το δίκτυο» · PDF σελ. 192 · HTML `#/chapter-cap`
- Στοιχεία πρωτοτύπου που μεταφέρθηκαν: 11 διαγράμματα (1 ανά βήμα), 5 πάνελ, 11 callouts, 7 λίστες «τι άλλαξε», 5 στόχοι, μετρικές όλων των βημάτων.
- Συμπληρωματικό υλικό: επισκόπηση ✓, εμβάθυνση ✓ (1 νέα/συγκριτικά διαγράμματα), να θυμάσαι ✓, 3 ερωτήσεις συνέντευξης, 3 ασκήσεις, cheat card ✓.

| # | Βήμα πρωτοτύπου (EN) | Τίτλος στο βιβλίο (EL) | Είδος | PDF | Διάγραμμα |
|---|---|---|---|---|---|
| 1 | Copies in two regions | Αντίγραφα σε δύο regions | Προετοιμασία | 193 | ✓ |
| 2 | The network splits | Το δίκτυο χωρίζεται | Πρόβλημα | 193 | ✓ |
| 3 | Option 1: stay consistent | Επιλογή 1: μείνε συνεπής | Τεχνική | 194 | ✓ |
| 4 | Option 2: stay available | Επιλογή 2: μείνε διαθέσιμος | Τεχνική | 194 | ✓ |
| 5 | Healing: eventual consistency | Θεραπεία: eventual consistency | Τεχνική | 195 | ✓ |
| 6 | Case: “last” by whose clock? | Περίπτωση: «τελευταία» με ποιανού το ρολόι; | Πρόβλημα | 195 | ✓ |
| 7 | What CAP actually says | Τι λέει πραγματικά το CAP | Διαπίστωση | 196 | ✓ |
| 8 | Quorums: tune the trade-off | Quorums: ρύθμισε το trade-off | Τεχνική | 197 | ✓ |
| 9 | Case: a payment and a like | Περίπτωση: μια πληρωμή και ένα like | Τεχνική | 197 | ✓ |
| 10 | Consistency is a spectrum | Η consistency είναι φάσμα | Διαπίστωση | 198 | ✓ |
| 11 | Recap | Ανακεφαλαίωση | Ανακεφαλαίωση | 199 | ✓ |

#### 17. Consensus & Leader Election — ✓ πηγή και βήματα

- Πρωτότυπο: [https://designed-to-scale.vercel.app/#/consensus/1](https://designed-to-scale.vercel.app/#/consensus/1)
- Κεφάλαιο 17 «Πώς μια ομάδα servers συμφωνεί σε μία αλήθεια» · PDF σελ. 203 · HTML `#/chapter-consensus`
- Στοιχεία πρωτοτύπου που μεταφέρθηκαν: 12 διαγράμματα (1 ανά βήμα), 5 πάνελ, 12 callouts, 10 λίστες «τι άλλαξε», 6 στόχοι, μετρικές όλων των βημάτων.
- Συμπληρωματικό υλικό: επισκόπηση ✓, εμβάθυνση ✓ (2 νέα/συγκριτικά διαγράμματα), να θυμάσαι ✓, 3 ερωτήσεις συνέντευξης, 4 ασκήσεις, cheat card ✓.

| # | Βήμα πρωτοτύπου (EN) | Τίτλος στο βιβλίο (EL) | Είδος | PDF | Διάγραμμα |
|---|---|---|---|---|---|
| 1 | One leader, two followers | Ένας leader, δύο followers | Προετοιμασία | 204 | ✓ |
| 2 | Two leaders at once | Δύο leaders ταυτόχρονα | Πρόβλημα | 205 | ✓ |
| 3 | The rule: nothing counts without a majority | Ο κανόνας: τίποτα δεν μετράει χωρίς πλειοψηφία | Λύση | 206 | ✓ |
| 4 | How a leader gets elected | Πώς εκλέγεται ένας leader | Τεχνική | 207 | ✓ |
| 5 | A write is committed by a majority | Μια εγγραφή γίνεται committed από πλειοψηφία | Τεχνική | 208 | ✓ |
| 6 | The old leader steps down | Ο παλιός leader παραιτείται | Λύση | 209 | ✓ |
| 7 | How many nodes? | Πόσοι κόμβοι; | Διαπίστωση | 210 | ✓ |
| 8 | Case: the leader that paused | Περίπτωση: ο leader που «πάγωσε» | Πρόβλημα | 211 | ✓ |
| 9 | Fencing tokens | Fencing tokens | Λύση | 212 | ✓ |
| 10 | What consensus costs | Τι κοστίζει το consensus | Trade-off | 213 | ✓ |
| 11 | You use it far more than you write it | Το χρησιμοποιείς πολύ περισσότερο απ' όσο το γράφεις | Διαπίστωση | 214 | ✓ |
| 12 | Recap | Ανακεφαλαίωση | Ανακεφαλαίωση | 215 | ✓ |

#### 18. Transactions & Isolation — ✓ πηγή και βήματα

- Πρωτότυπο: [https://designed-to-scale.vercel.app/#/transactions/1](https://designed-to-scale.vercel.app/#/transactions/1)
- Κεφάλαιο 18 «Μία βάση σωστή, όταν πολλοί την αλλάζουν μαζί» · PDF σελ. 220 · HTML `#/chapter-transactions`
- Στοιχεία πρωτοτύπου που μεταφέρθηκαν: 13 διαγράμματα (1 ανά βήμα), 8 πάνελ, 13 callouts, 10 λίστες «τι άλλαξε», 6 στόχοι, μετρικές όλων των βημάτων.
- Συμπληρωματικό υλικό: επισκόπηση ✓, εμβάθυνση ✓ (1 νέα/συγκριτικά διαγράμματα), να θυμάσαι ✓, 4 ερωτήσεις συνέντευξης, 3 ασκήσεις, cheat card ✓.

| # | Βήμα πρωτοτύπου (EN) | Τίτλος στο βιβλίο (EL) | Είδος | PDF | Διάγραμμα |
|---|---|---|---|---|---|
| 1 | One seat left | Μία θέση απέμεινε | Προετοιμασία | 221 | ✓ |
| 2 | Both of them get it | Την παίρνουν και οι δύο | Πρόβλημα | 221 | ✓ |
| 3 | A transaction alone doesn’t stop it | Ένα transaction από μόνο του δεν το σταματά | Διαπίστωση | 222 | ✓ |
| 4 | Lock the row while you decide | Κλείδωσε τη γραμμή όσο αποφασίζεις | Λύση | 223 | ✓ |
| 5 | Or do it in one statement | Ή κάν' το σε ένα statement | Τεχνική | 223 | ✓ |
| 6 | Optimistic: check a version number | Optimistic: έλεγξε έναν αριθμό έκδοσης | Τεχνική | 224 | ✓ |
| 7 | Isolation levels | Isolation levels | Διαπίστωση | 224 | ✓ |
| 8 | Case: locking a row that doesn’t exist yet | Περίπτωση: κλείδωμα γραμμής που δεν υπάρχει ακόμα | Πρόβλημα | 225 | ✓ |
| 9 | Case: the deadlock | Περίπτωση: το deadlock | Πρόβλημα | 226 | ✓ |
| 10 | Constraints: the last line of defence | Constraints: η τελευταία γραμμή άμυνας | Λύση | 226 | ✓ |
| 11 | Case: a lock held during a payment | Περίπτωση: lock κατά τη διάρκεια μιας πληρωμής | Πρόβλημα | 227 | ✓ |
| 12 | Reserve, pay, then confirm | Κράτησε, πλήρωσε, μετά επιβεβαίωσε | Λύση | 228 | ✓ |
| 13 | Recap | Ανακεφαλαίωση | Ανακεφαλαίωση | 229 | ✓ |

#### 19. Files & Media — ✓ πηγή και βήματα

- Πρωτότυπο: [https://designed-to-scale.vercel.app/#/files/1](https://designed-to-scale.vercel.app/#/files/1)
- Κεφάλαιο 19 «Πού πηγαίνουν οι φωτογραφίες και τα videos» · PDF σελ. 233 · HTML `#/chapter-files`
- Στοιχεία πρωτοτύπου που μεταφέρθηκαν: 13 διαγράμματα (1 ανά βήμα), 4 πάνελ, 13 callouts, 11 λίστες «τι άλλαξε», 5 στόχοι, μετρικές όλων των βημάτων.
- Συμπληρωματικό υλικό: επισκόπηση ✓, εμβάθυνση ✓ (1 νέα/συγκριτικά διαγράμματα), να θυμάσαι ✓, 3 ερωτήσεις συνέντευξης, 3 ασκήσεις, cheat card ✓.

| # | Βήμα πρωτοτύπου (EN) | Τίτλος στο βιβλίο (EL) | Είδος | PDF | Διάγραμμα |
|---|---|---|---|---|---|
| 1 | Photos in the database | Φωτογραφίες μέσα στη βάση | Προετοιμασία | 234 | ✓ |
| 2 | Two terabytes a day | Δύο terabytes την ημέρα | Πρόβλημα | 234 | ✓ |
| 3 | Bytes in object storage, facts in the database | Τα bytes σε object storage, τα στοιχεία στη βάση | Λύση | 235 | ✓ |
| 4 | Case: a 2 GB video over a phone connection | Περίπτωση: ένα video 2 GB από σύνδεση κινητού | Πρόβλημα | 236 | ✓ |
| 5 | Upload straight to storage | Ανέβασε απευθείας στο storage | Λύση | 237 | ✓ |
| 6 | Big files: upload in parts | Μεγάλα αρχεία: upload σε κομμάτια | Τεχνική | 238 | ✓ |
| 7 | Make the versions people actually download | Φτιάξε τις εκδόσεις που πραγματικά κατεβάζουν οι χρήστες | Τεχνική | 239 | ✓ |
| 8 | Serve them from the edge | Σέρβιρέ τα από το edge | Λύση | 240 | ✓ |
| 9 | Video: let the player choose | Video: άσε τον player να διαλέξει | Τεχνική | 241 | ✓ |
| 10 | Case: rows without files, files without rows | Περίπτωση: γραμμές χωρίς αρχεία, αρχεία χωρίς γραμμές | Πρόβλημα | 242 | ✓ |
| 11 | Old files can live somewhere cheaper | Τα παλιά αρχεία μπορούν να ζουν κάπου φθηνότερα | Trade-off | 243 | ✓ |
| 12 | Case: the bucket anyone can list | Περίπτωση: το bucket που μπορεί να απαριθμήσει οποιοσδήποτε | Πρόβλημα | 244 | ✓ |
| 13 | Recap | Ανακεφαλαίωση | Ανακεφαλαίωση | 245 | ✓ |

### Ενότητα 04 · Communication → Μέρος 4 · Επικοινωνία

#### 20. REST, RPC & GraphQL — ✓ πηγή και βήματα

- Πρωτότυπο: [https://designed-to-scale.vercel.app/#/apis/1](https://designed-to-scale.vercel.app/#/apis/1)
- Κεφάλαιο 20 «Τα συμβόλαια ανάμεσα σε προγράμματα» · PDF σελ. 251 · HTML `#/chapter-apis`
- Στοιχεία πρωτοτύπου που μεταφέρθηκαν: 10 διαγράμματα (1 ανά βήμα), 7 πάνελ, 10 callouts, 7 λίστες «τι άλλαξε», 5 στόχοι, μετρικές όλων των βημάτων.
- Συμπληρωματικό υλικό: επισκόπηση ✓, εμβάθυνση ✓ (1 νέα/συγκριτικά διαγράμματα), να θυμάσαι ✓, 3 ερωτήσεις συνέντευξης, 3 ασκήσεις, cheat card ✓.

| # | Βήμα πρωτοτύπου (EN) | Τίτλος στο βιβλίο (EL) | Είδος | PDF | Διάγραμμα |
|---|---|---|---|---|---|
| 1 | Programs need a contract | Τα προγράμματα χρειάζονται συμβόλαιο | Προετοιμασία | 252 | ✓ |
| 2 | REST: resources and verbs | REST: resources και verbs | Τεχνική | 252 | ✓ |
| 3 | Chatty and bloated on a phone | «Φλύαρο» και φουσκωμένο σε ένα κινητό | Πρόβλημα | 253 | ✓ |
| 4 | GraphQL: ask for exactly what you need | GraphQL: ζήτα ακριβώς ό,τι χρειάζεσαι | Λύση | 253 | ✓ |
| 5 | Flexible queries can be expensive | Τα ευέλικτα queries μπορεί να είναι ακριβά | Trade-off | 254 | ✓ |
| 6 | Inside the data center: RPC | Μέσα στο data center: RPC | Τεχνική | 255 | ✓ |
| 7 | Case: a list with 2 million items | Περίπτωση: μια λίστα με 2 εκατομμύρια στοιχεία | Τεχνική | 255 | ✓ |
| 8 | Case: renaming a field breaks old apps | Περίπτωση: η μετονομασία ενός πεδίου σπάει παλιές εφαρμογές | Πρόβλημα | 256 | ✓ |
| 9 | Which one, where? | Ποιο, πού; | Διαπίστωση | 257 | ✓ |
| 10 | Recap | Ανακεφαλαίωση | Ανακεφαλαίωση | 257 | ✓ |

#### 21. Message Queues — ✓ πηγή και βήματα

- Πρωτότυπο: [https://designed-to-scale.vercel.app/#/queues/1](https://designed-to-scale.vercel.app/#/queues/1)
- Κεφάλαιο 21 «Δουλειά που δεν πρέπει να κάνει κανέναν να περιμένει» · PDF σελ. 262 · HTML `#/chapter-queues`
- Στοιχεία πρωτοτύπου που μεταφέρθηκαν: 11 διαγράμματα (1 ανά βήμα), 1 πάνελ, 11 callouts, 9 λίστες «τι άλλαξε», 5 στόχοι, μετρικές όλων των βημάτων.
- Συμπληρωματικό υλικό: επισκόπηση ✓, εμβάθυνση ✓ (1 νέα/συγκριτικά διαγράμματα), να θυμάσαι ✓, 3 ερωτήσεις συνέντευξης, 3 ασκήσεις, cheat card ✓.

| # | Βήμα πρωτοτύπου (EN) | Τίτλος στο βιβλίο (EL) | Είδος | PDF | Διάγραμμα |
|---|---|---|---|---|---|
| 1 | Slow work inside the request | Αργή δουλειά μέσα στο request | Πρόβλημα | 263 | ✓ |
| 2 | Put a queue in between | Βάλε μια ουρά ανάμεσα | Λύση | 263 | ✓ |
| 3 | A spike becomes a backlog | Μια αιχμή γίνεται εκκρεμότητα | Διαπίστωση | 264 | ✓ |
| 4 | Add workers to drain it | Πρόσθεσε workers για να την αδειάσεις | Τεχνική | 264 | ✓ |
| 5 | A worker dies mid-job | Ένας worker πεθαίνει στη μέση ενός job | Πρόβλημα | 265 | ✓ |
| 6 | Acknowledge when done | Επιβεβαίωσε όταν τελειώσεις | Λύση | 266 | ✓ |
| 7 | Poison messages and the dead-letter queue | Poison messages και η dead-letter queue | Τεχνική | 267 | ✓ |
| 8 | Case: messages out of order | Περίπτωση: μηνύματα εκτός σειράς | Πρόβλημα | 268 | ✓ |
| 9 | Order per key with partitions | Σειρά ανά κλειδί με partitions | Λύση | 269 | ✓ |
| 10 | When the backlog never drains | Όταν η εκκρεμότητα δεν αδειάζει ποτέ | Τεχνική | 270 | ✓ |
| 11 | Recap | Ανακεφαλαίωση | Ανακεφαλαίωση | 271 | ✓ |

#### 22. Pub/Sub & Events — ✓ πηγή και βήματα

- Πρωτότυπο: [https://designed-to-scale.vercel.app/#/pubsub/1](https://designed-to-scale.vercel.app/#/pubsub/1)
- Κεφάλαιο 22 «Όταν ένα γεγονός πρέπει να πυροδοτεί πολλά άλλα» · PDF σελ. 276 · HTML `#/chapter-pubsub`
- Στοιχεία πρωτοτύπου που μεταφέρθηκαν: 10 διαγράμματα (1 ανά βήμα), 3 πάνελ, 10 callouts, 6 λίστες «τι άλλαξε», 5 στόχοι, μετρικές όλων των βημάτων.
- Συμπληρωματικό υλικό: επισκόπηση ✓, εμβάθυνση ✓ (2 νέα/συγκριτικά διαγράμματα), να θυμάσαι ✓, 3 ερωτήσεις συνέντευξης, 3 ασκήσεις, cheat card ✓.

| # | Βήμα πρωτοτύπου (EN) | Τίτλος στο βιβλίο (EL) | Είδος | PDF | Διάγραμμα |
|---|---|---|---|---|---|
| 1 | Checkout calls everyone | Το checkout καλεί όλους | Πρόβλημα | 277 | ✓ |
| 2 | Email is down, so nobody can buy | Το email είναι κάτω, άρα κανείς δεν μπορεί να αγοράσει | Πρόβλημα | 278 | ✓ |
| 3 | Publish an event instead | Δημοσίευσε ένα event αντί γι' αυτό | Λύση | 279 | ✓ |
| 4 | Queue or topic? | Ουρά ή topic; | Διαπίστωση | 280 | ✓ |
| 5 | New features just subscribe | Οι νέες λειτουργίες απλώς κάνουν subscribe | Λύση | 281 | ✓ |
| 6 | A subscriber is down? It catches up | Ένας subscriber είναι κάτω; Προλαβαίνει αργότερα | Διαπίστωση | 282 | ✓ |
| 7 | What events cost | Τι κοστίζουν τα events | Trade-off | 283 | ✓ |
| 8 | Case: saved, but never announced | Περίπτωση: αποθηκεύτηκε, αλλά δεν ανακοινώθηκε ποτέ | Πρόβλημα | 284 | ✓ |
| 9 | Case: replaying history | Περίπτωση: επανάληψη του ιστορικού | Διαπίστωση | 285 | ✓ |
| 10 | Recap | Ανακεφαλαίωση | Ανακεφαλαίωση | 286 | ✓ |

#### 23. Real-time Updates — ✓ πηγή και βήματα

- Πρωτότυπο: [https://designed-to-scale.vercel.app/#/realtime/1](https://designed-to-scale.vercel.app/#/realtime/1)
- Κεφάλαιο 23 «Τα events μέχρι την οθόνη του χρήστη» · PDF σελ. 291 · HTML `#/chapter-realtime`
- Στοιχεία πρωτοτύπου που μεταφέρθηκαν: 10 διαγράμματα (1 ανά βήμα), 1 πάνελ, 10 callouts, 8 λίστες «τι άλλαξε», 5 στόχοι, μετρικές όλων των βημάτων.
- Συμπληρωματικό υλικό: επισκόπηση ✓, εμβάθυνση ✓ (1 νέα/συγκριτικά διαγράμματα), να θυμάσαι ✓, 3 ερωτήσεις συνέντευξης, 3 ασκήσεις, cheat card ✓.

| # | Βήμα πρωτοτύπου (EN) | Τίτλος στο βιβλίο (EL) | Είδος | PDF | Διάγραμμα |
|---|---|---|---|---|---|
| 1 | Bob sent a message. How does Alice find out? | Ο Bob έστειλε ένα μήνυμα. Πώς το μαθαίνει η Alice; | Πρόβλημα | 291 | ✓ |
| 2 | Polling: keep asking | Polling: ρώτα συνέχεια | Τεχνική | 292 | ✓ |
| 3 | Polling a million phones | Polling από ένα εκατομμύριο κινητά | Πρόβλημα | 293 | ✓ |
| 4 | Long polling: hold the request open | Long polling: κράτα το request ανοιχτό | Λύση | 293 | ✓ |
| 5 | Server-Sent Events: one response that never ends | Server-Sent Events: ένα response που δεν τελειώνει ποτέ | Τεχνική | 294 | ✓ |
| 6 | WebSockets: talk both ways | WebSockets: μιλήστε και προς τις δύο μεριές | Τεχνική | 294 | ✓ |
| 7 | Scaling: which server has Alice? | Κλιμάκωση: ποιος server έχει την Alice; | Διαπίστωση | 295 | ✓ |
| 8 | Case: Alice’s phone is offline | Περίπτωση: το κινητό της Alice είναι offline | Πρόβλημα | 295 | ✓ |
| 9 | Presence: who’s online | Presence: ποιος είναι online | Τεχνική | 296 | ✓ |
| 10 | Recap | Ανακεφαλαίωση | Ανακεφαλαίωση | 297 | ✓ |

### Ενότητα 05 · Reliability → Μέρος 5 · Αξιοπιστία

#### 24. Redundancy & Failover — ✓ πηγή και βήματα

- Πρωτότυπο: [https://designed-to-scale.vercel.app/#/redundancy/1](https://designed-to-scale.vercel.app/#/redundancy/1)
- Κεφάλαιο 24 «Δύο από όλα — και να αποτυγχάνουν ανεξάρτητα» · PDF σελ. 302 · HTML `#/chapter-redundancy`
- Στοιχεία πρωτοτύπου που μεταφέρθηκαν: 12 διαγράμματα (1 ανά βήμα), 2 πάνελ, 12 callouts, 9 λίστες «τι άλλαξε», 5 στόχοι, μετρικές όλων των βημάτων.
- Συμπληρωματικό υλικό: επισκόπηση ✓, εμβάθυνση ✓ (2 νέα/συγκριτικά διαγράμματα), να θυμάσαι ✓, 3 ερωτήσεις συνέντευξης, 3 ασκήσεις, cheat card ✓.

| # | Βήμα πρωτοτύπου (EN) | Τίτλος στο βιβλίο (EL) | Είδος | PDF | Διάγραμμα |
|---|---|---|---|---|---|
| 1 | How available is one of everything? | Πόσο διαθέσιμο είναι «ένα από όλα»; | Προετοιμασία | 303 | ✓ |
| 2 | Every box is a single point of failure | Κάθε κουτί είναι single point of failure | Πρόβλημα | 303 | ✓ |
| 3 | Redundancy: two of everything | Redundancy: δύο από όλα | Λύση | 304 | ✓ |
| 4 | Copies that fail together | Αντίγραφα που αποτυγχάνουν μαζί | Πρόβλημα | 304 | ✓ |
| 5 | Spread across availability zones | Απλώσου σε availability zones | Λύση | 305 | ✓ |
| 6 | Zone A goes dark — failover | Η zone A σβήνει — failover | Λύση | 306 | ✓ |
| 7 | How fast, and how much lost? | Πόσο γρήγορα, και πόσα χαμένα; | Τεχνική | 307 | ✓ |
| 8 | Untested failover doesn’t work | Failover που δεν δοκιμάστηκε δεν δουλεύει | Διαπίστωση | 308 | ✓ |
| 9 | Case: the bug that’s everywhere at once | Περίπτωση: το bug που είναι παντού ταυτόχρονα | Πρόβλημα | 309 | ✓ |
| 10 | Canary releases | Canary releases | Λύση | 310 | ✓ |
| 11 | Beyond zones: multiple regions | Πέρα από τις zones: πολλαπλά regions | Τεχνική | 311 | ✓ |
| 12 | Recap | Ανακεφαλαίωση | Ανακεφαλαίωση | 312 | ✓ |

#### 25. Rate Limiting — ✓ πηγή και βήματα

- Πρωτότυπο: [https://designed-to-scale.vercel.app/#/rate-limiting/1](https://designed-to-scale.vercel.app/#/rate-limiting/1)
- Κεφάλαιο 25 «Ένας κανόνας δικαιοσύνης για κοινή χωρητικότητα» · PDF σελ. 317 · HTML `#/chapter-rate-limiting`
- Στοιχεία πρωτοτύπου που μεταφέρθηκαν: 9 διαγράμματα (1 ανά βήμα), 1 πάνελ, 9 callouts, 6 λίστες «τι άλλαξε», 5 στόχοι, μετρικές όλων των βημάτων.
- Συμπληρωματικό υλικό: επισκόπηση ✓, εμβάθυνση ✓ (1 νέα/συγκριτικά διαγράμματα), να θυμάσαι ✓, 3 ερωτήσεις συνέντευξης, 3 ασκήσεις, cheat card ✓.

| # | Βήμα πρωτοτύπου (EN) | Τίτλος στο βιβλίο (EL) | Είδος | PDF | Διάγραμμα |
|---|---|---|---|---|---|
| 1 | One script, everyone suffers | Ένα script, όλοι υποφέρουν | Πρόβλημα | 318 | ✓ |
| 2 | A rate limiter at the front door | Ένας rate limiter στην εξώπορτα | Λύση | 318 | ✓ |
| 3 | How it counts: the token bucket | Πώς μετρά: το token bucket | Τεχνική | 319 | ✓ |
| 4 | Windows vs buckets | Παράθυρα ή κουβάδες | Τεχνική | 320 | ✓ |
| 5 | Many gateways, one budget | Πολλά gateways, ένας προϋπολογισμός | Πρόβλημα | 321 | ✓ |
| 6 | Tell clients how to behave | Πες στους clients πώς να συμπεριφερθούν | Τεχνική | 321 | ✓ |
| 7 | Case: one customer’s 10,000 users | Περίπτωση: οι 10.000 χρήστες ενός πελάτη | Πρόβλημα | 322 | ✓ |
| 8 | When everyone spikes: shed load | Όταν όλοι κάνουν αιχμή: απόρριψη φορτίου | Τεχνική | 322 | ✓ |
| 9 | Recap | Ανακεφαλαίωση | Ανακεφαλαίωση | 323 | ✓ |

#### 26. Timeouts & Retries — ✓ πηγή και βήματα

- Πρωτότυπο: [https://designed-to-scale.vercel.app/#/timeouts-retries/1](https://designed-to-scale.vercel.app/#/timeouts-retries/1)
- Κεφάλαιο 26 «Όταν η υπηρεσία που καλείς έχει πρόβλημα» · PDF σελ. 327 · HTML `#/chapter-timeouts-retries`
- Στοιχεία πρωτοτύπου που μεταφέρθηκαν: 11 διαγράμματα (1 ανά βήμα), 2 πάνελ, 11 callouts, 9 λίστες «τι άλλαξε», 5 στόχοι, μετρικές όλων των βημάτων.
- Συμπληρωματικό υλικό: επισκόπηση ✓, εμβάθυνση ✓ (1 νέα/συγκριτικά διαγράμματα), να θυμάσαι ✓, 3 ερωτήσεις συνέντευξης, 3 ασκήσεις, cheat card ✓.

| # | Βήμα πρωτοτύπου (EN) | Τίτλος στο βιβλίο (EL) | Είδος | PDF | Διάγραμμα |
|---|---|---|---|---|---|
| 1 | One slow service takes down another | Μια αργή υπηρεσία ρίχνει μια άλλη | Πρόβλημα | 328 | ✓ |
| 2 | Set a timeout, have a fallback | Βάλε timeout, έχε fallback | Λύση | 328 | ✓ |
| 3 | Retry the blips | Ξαναπροσπάθησε στα «σκαμπανεβάσματα» | Τεχνική | 329 | ✓ |
| 4 | Retries become a storm | Τα retries γίνονται καταιγίδα | Πρόβλημα | 329 | ✓ |
| 5 | Back off, with jitter | Κάνε πίσω, με jitter | Λύση | 330 | ✓ |
| 6 | Circuit breaker: stop calling for a while | Circuit breaker: σταμάτα να καλείς για λίγο | Τεχνική | 330 | ✓ |
| 7 | Half-open, then closed | Half-open, μετά closed | Λύση | 330 | ✓ |
| 8 | Retries must not charge twice | Τα retries δεν πρέπει να χρεώνουν δύο φορές | Τεχνική | 331 | ✓ |
| 9 | Pass the deadline along | Μετέφερε την προθεσμία | Τεχνική | 332 | ✓ |
| 10 | Bulkheads: separate pools | Bulkheads: ξεχωριστά pools | Τεχνική | 332 | ✓ |
| 11 | Recap | Ανακεφαλαίωση | Ανακεφαλαίωση | 333 | ✓ |

#### 27. Observability — ✓ πηγή και βήματα

- Πρωτότυπο: [https://designed-to-scale.vercel.app/#/observability/1](https://designed-to-scale.vercel.app/#/observability/1)
- Κεφάλαιο 27 «Να ξέρεις τι συμβαίνει μέσα στο σύστημά σου» · PDF σελ. 337 · HTML `#/chapter-observability`
- Στοιχεία πρωτοτύπου που μεταφέρθηκαν: 9 διαγράμματα (1 ανά βήμα), 7 πάνελ, 9 callouts, 7 λίστες «τι άλλαξε», 5 στόχοι, μετρικές όλων των βημάτων.
- Συμπληρωματικό υλικό: επισκόπηση ✓, εμβάθυνση ✓ (1 νέα/συγκριτικά διαγράμματα), να θυμάσαι ✓, 3 ερωτήσεις συνέντευξης, 3 ασκήσεις, cheat card ✓.

| # | Βήμα πρωτοτύπου (EN) | Τίτλος στο βιβλίο (EL) | Είδος | PDF | Διάγραμμα |
|---|---|---|---|---|---|
| 1 | “Checkout is slow.” Where? | «Το checkout είναι αργό». Πού; | Πρόβλημα | 338 | ✓ |
| 2 | Metrics: numbers over time | Metrics: αριθμοί στον χρόνο | Τεχνική | 339 | ✓ |
| 3 | Alert on what users feel | Ειδοποίησε για ό,τι νιώθουν οι χρήστες | Τεχνική | 340 | ✓ |
| 4 | Logs: the story, line by line | Logs: η ιστορία, γραμμή-γραμμή | Τεχνική | 341 | ✓ |
| 5 | Traces: follow one request everywhere | Traces: ακολούθησε ένα request παντού | Λύση | 342 | ✓ |
| 6 | Fix it, then prove it | Διόρθωσέ το, μετά απόδειξέ το | Λύση | 343 | ✓ |
| 7 | Case: 3 a.m. — errors spike | Περίπτωση: 3 τα ξημερώματα — τα σφάλματα εκτινάσσονται | Πρόβλημα | 344 | ✓ |
| 8 | Learn from it: the post-mortem | Μάθε από αυτό: το post-mortem | Διαπίστωση | 345 | ✓ |
| 9 | Recap | Ανακεφαλαίωση | Ανακεφαλαίωση | 346 | ✓ |

### Ενότητα 06 · Architecture → Μέρος 6 · Αρχιτεκτονική

#### 28. Monolith vs Microservices — ✓ πηγή και βήματα

- Πρωτότυπο: [https://designed-to-scale.vercel.app/#/microservices/1](https://designed-to-scale.vercel.app/#/microservices/1)
- Κεφάλαιο 28 «Μία εφαρμογή ή πολλές μικρές υπηρεσίες;» · PDF σελ. 352 · HTML `#/chapter-microservices`
- Στοιχεία πρωτοτύπου που μεταφέρθηκαν: 12 διαγράμματα (1 ανά βήμα), 1 πάνελ, 12 callouts, 9 λίστες «τι άλλαξε», 6 στόχοι, μετρικές όλων των βημάτων.
- Συμπληρωματικό υλικό: επισκόπηση ✓, εμβάθυνση ✓ (2 νέα/συγκριτικά διαγράμματα), να θυμάσαι ✓, 3 ερωτήσεις συνέντευξης, 3 ασκήσεις, cheat card ✓.

| # | Βήμα πρωτοτύπου (EN) | Τίτλος στο βιβλίο (EL) | Είδος | PDF | Διάγραμμα |
|---|---|---|---|---|---|
| 1 | One app, one deploy | Μία εφαρμογή, ένα deploy | Προετοιμασία | 353 | ✓ |
| 2 | Fifty engineers, one codebase | Πενήντα μηχανικοί, ένα codebase | Πρόβλημα | 353 | ✓ |
| 3 | Split by business capability | Χώρισε ανά επιχειρησιακή δυνατότητα | Λύση | 354 | ✓ |
| 4 | Each service owns its data | Κάθε υπηρεσία κατέχει τα δεδομένα της | Τεχνική | 355 | ✓ |
| 5 | The network is in the middle now | Το δίκτυο είναι πλέον στη μέση | Πρόβλημα | 356 | ✓ |
| 6 | Case: the distributed monolith | Περίπτωση: ο distributed monolith | Πρόβλημα | 357 | ✓ |
| 7 | Case: the order-history page | Περίπτωση: η σελίδα ιστορικού παραγγελιών | Πρόβλημα | 358 | ✓ |
| 8 | Keep a local read copy | Κράτα ένα τοπικό αντίγραφο ανάγνωσης | Λύση | 359 | ✓ |
| 9 | Case: an API change breaks a neighbour | Περίπτωση: μια αλλαγή API σπάει έναν γείτονα | Τεχνική | 360 | ✓ |
| 10 | Which one should you pick? | Ποιο να διαλέξεις; | Διαπίστωση | 361 | ✓ |
| 11 | Migrating: the strangler fig | Μετάβαση: το strangler fig | Τεχνική | 362 | ✓ |
| 12 | Recap | Ανακεφαλαίωση | Ανακεφαλαίωση | 363 | ✓ |

#### 29. Service Discovery & Gateways — ✓ πηγή και βήματα

- Πρωτότυπο: [https://designed-to-scale.vercel.app/#/service-discovery/1](https://designed-to-scale.vercel.app/#/service-discovery/1)
- Κεφάλαιο 29 «Πώς βρίσκουν οι υπηρεσίες η μία την άλλη» · PDF σελ. 368 · HTML `#/chapter-service-discovery`
- Στοιχεία πρωτοτύπου που μεταφέρθηκαν: 13 διαγράμματα (1 ανά βήμα), 1 πάνελ, 13 callouts, 10 λίστες «τι άλλαξε», 6 στόχοι, μετρικές όλων των βημάτων.
- Συμπληρωματικό υλικό: επισκόπηση ✓, εμβάθυνση ✓ (1 νέα/συγκριτικά διαγράμματα), να θυμάσαι ✓, 3 ερωτήσεις συνέντευξης, 3 ασκήσεις, cheat card ✓.

| # | Βήμα πρωτοτύπου (EN) | Τίτλος στο βιβλίο (EL) | Είδος | PDF | Διάγραμμα |
|---|---|---|---|---|---|
| 1 | Orders calls Payments | Το Orders καλεί το Payments | Προετοιμασία | 369 | ✓ |
| 2 | Instances come and go | Τα instances έρχονται και φεύγουν | Πρόβλημα | 369 | ✓ |
| 3 | A service registry | Ένα service registry | Λύση | 370 | ✓ |
| 4 | Instances join and leave by themselves | Τα instances μπαίνουν και φεύγουν μόνα τους | Διαπίστωση | 370 | ✓ |
| 5 | Client-side or server-side? | Client-side ή server-side; | Τεχνική | 371 | ✓ |
| 6 | Discovery through DNS | Discovery μέσω DNS | Τεχνική | 372 | ✓ |
| 7 | Case: traffic before it’s ready | Περίπτωση: κίνηση πριν είναι έτοιμο | Πρόβλημα | 373 | ✓ |
| 8 | Readiness, slow start and draining | Readiness, slow start και draining | Λύση | 374 | ✓ |
| 9 | What if the registry goes down? | Κι αν πέσει το registry; | Διαπίστωση | 375 | ✓ |
| 10 | Every team rebuilds the same plumbing | Κάθε ομάδα ξαναχτίζει την ίδια «υδραυλική» | Πρόβλημα | 376 | ✓ |
| 11 | A service mesh: sidecars do it | Ένα service mesh: το κάνουν οι sidecars | Λύση | 377 | ✓ |
| 12 | At the edge: an API gateway | Στην άκρη: ένα API gateway | Τεχνική | 378 | ✓ |
| 13 | Recap | Ανακεφαλαίωση | Ανακεφαλαίωση | 379 | ✓ |

#### 30. Sagas & Distributed Transactions — ✓ πηγή και βήματα

- Πρωτότυπο: [https://designed-to-scale.vercel.app/#/sagas/1](https://designed-to-scale.vercel.app/#/sagas/1)
- Κεφάλαιο 30 «Συνέπεια όταν μία ενέργεια απλώνεται σε πολλές υπηρεσίες» · PDF σελ. 383 · HTML `#/chapter-sagas`
- Στοιχεία πρωτοτύπου που μεταφέρθηκαν: 11 διαγράμματα (1 ανά βήμα), 2 πάνελ, 11 callouts, 9 λίστες «τι άλλαξε», 5 στόχοι, μετρικές όλων των βημάτων.
- Συμπληρωματικό υλικό: επισκόπηση ✓, εμβάθυνση ✓ (1 νέα/συγκριτικά διαγράμματα), να θυμάσαι ✓, 3 ερωτήσεις συνέντευξης, 3 ασκήσεις, cheat card ✓.

| # | Βήμα πρωτοτύπου (EN) | Τίτλος στο βιβλίο (EL) | Είδος | PDF | Διάγραμμα |
|---|---|---|---|---|---|
| 1 | One trip, three databases | Ένα ταξίδι, τρεις βάσεις | Πρόβλημα | 384 | ✓ |
| 2 | Two-phase commit | Two-phase commit | Τεχνική | 384 | ✓ |
| 3 | When the coordinator dies | Όταν πεθαίνει ο coordinator | Πρόβλημα | 385 | ✓ |
| 4 | A saga: commit step by step, undo on failure | Μια saga: commit βήμα-βήμα, αναίρεση σε αποτυχία | Λύση | 385 | ✓ |
| 5 | Orchestration: one service runs the saga | Orchestration: μία υπηρεσία «τρέχει» τη saga | Τεχνική | 386 | ✓ |
| 6 | Choreography: services react to events | Choreography: οι υπηρεσίες αντιδρούν σε events | Τεχνική | 387 | ✓ |
| 7 | The catch: no isolation | Η παγίδα: καμία απομόνωση | Trade-off | 387 | ✓ |
| 8 | Case: crash and resume | Περίπτωση: κατάρρευση και συνέχεια | Διαπίστωση | 388 | ✓ |
| 9 | Case: the undo itself fails | Περίπτωση: αποτυγχάνει η ίδια η αναίρεση | Πρόβλημα | 389 | ✓ |
| 10 | Case: a timeout means “unknown” | Περίπτωση: ένα timeout σημαίνει «άγνωστο» | Τεχνική | 390 | ✓ |
| 11 | Recap | Ανακεφαλαίωση | Ανακεφαλαίωση | 391 | ✓ |

#### 31. Batch & Stream Processing — ✓ πηγή και βήματα

- Πρωτότυπο: [https://designed-to-scale.vercel.app/#/batch-stream/1](https://designed-to-scale.vercel.app/#/batch-stream/1)
- Κεφάλαιο 31 «Τεράστιοι όγκοι δεδομένων, τη νύχτα ή τη στιγμή που συμβαίνουν» · PDF σελ. 395 · HTML `#/chapter-batch-stream`
- Στοιχεία πρωτοτύπου που μεταφέρθηκαν: 14 διαγράμματα (1 ανά βήμα), 5 πάνελ, 14 callouts, 12 λίστες «τι άλλαξε», 6 στόχοι, μετρικές όλων των βημάτων.
- Συμπληρωματικό υλικό: επισκόπηση ✓, εμβάθυνση ✓ (1 νέα/συγκριτικά διαγράμματα), να θυμάσαι ✓, 3 ερωτήσεις συνέντευξης, 3 ασκήσεις, cheat card ✓.

| # | Βήμα πρωτοτύπου (EN) | Τίτλος στο βιβλίο (EL) | Είδος | PDF | Διάγραμμα |
|---|---|---|---|---|---|
| 1 | Analytics on the production database | Analytics πάνω στη βάση παραγωγής | Πρόβλημα | 396 | ✓ |
| 2 | Batch: collect now, compute later | Batch: μάζεψε τώρα, υπολόγισε αργότερα | Λύση | 396 | ✓ |
| 3 | Split the work: map, shuffle, reduce | Μοίρασε τη δουλειά: map, shuffle, reduce | Τεχνική | 396 | ✓ |
| 4 | Case: one video, one exhausted reducer | Περίπτωση: ένα video, ένας εξαντλημένος reducer | Πρόβλημα | 397 | ✓ |
| 5 | Combine early, split hot keys | Συνδύασε νωρίς, σπάσε τα hot keys | Λύση | 398 | ✓ |
| 6 | A day late is too late | Μία μέρα αργά είναι πολύ αργά | Πρόβλημα | 398 | ✓ |
| 7 | Stream processing: compute as events arrive | Stream processing: υπολόγισε καθώς φτάνουν τα events | Λύση | 398 | ✓ |
| 8 | Counting in windows | Μετρώντας σε windows | Τεχνική | 399 | ✓ |
| 9 | Case: late and duplicate events | Περίπτωση: καθυστερημένα και διπλά events | Πρόβλημα | 400 | ✓ |
| 10 | Case: the processor falls behind | Περίπτωση: ο processor μένει πίσω | Πρόβλημα | 400 | ✓ |
| 11 | Scale out across partitions | Κλιμάκωσε σε partitions | Λύση | 401 | ✓ |
| 12 | Case: counting unique viewers | Περίπτωση: μετρώντας μοναδικούς θεατές | Τεχνική | 402 | ✓ |
| 13 | Batch and stream, together | Batch και stream, μαζί | Διαπίστωση | 402 | ✓ |
| 14 | Recap | Ανακεφαλαίωση | Ανακεφαλαίωση | 403 | ✓ |

### Ενότητα 07 · Security → Μέρος 7 · Ασφάλεια

#### 32. Authentication — ✓ πηγή και βήματα

- Πρωτότυπο: [https://designed-to-scale.vercel.app/#/authentication/1](https://designed-to-scale.vercel.app/#/authentication/1)
- Κεφάλαιο 32 «Ποιος είσαι; — να το αποδείξεις με ασφάλεια» · PDF σελ. 408 · HTML `#/chapter-authentication`
- Στοιχεία πρωτοτύπου που μεταφέρθηκαν: 12 διαγράμματα (1 ανά βήμα), 2 πάνελ, 12 callouts, 10 λίστες «τι άλλαξε», 5 στόχοι, μετρικές όλων των βημάτων.
- Συμπληρωματικό υλικό: επισκόπηση ✓, εμβάθυνση ✓ (1 νέα/συγκριτικά διαγράμματα), να θυμάσαι ✓, 3 ερωτήσεις συνέντευξης, 3 ασκήσεις, cheat card ✓.

| # | Βήμα πρωτοτύπου (EN) | Τίτλος στο βιβλίο (EL) | Είδος | PDF | Διάγραμμα |
|---|---|---|---|---|---|
| 1 | A table full of passwords | Ένας πίνακας γεμάτος κωδικούς | Πρόβλημα | 409 | ✓ |
| 2 | Store a slow, salted hash | Αποθήκευσε ένα αργό, salted hash | Λύση | 409 | ✓ |
| 3 | After login: a session | Μετά το login: ένα session | Τεχνική | 410 | ✓ |
| 4 | Case: the forgotten-password flow | Περίπτωση: η ροή «ξέχασα τον κωδικό» | Τεχνική | 411 | ✓ |
| 5 | Credential stuffing | Credential stuffing | Πρόβλημα | 411 | ✓ |
| 6 | Make guessing expensive | Κάνε τις μαντεψιές ακριβές | Λύση | 412 | ✓ |
| 7 | A second factor | Ένας δεύτερος παράγοντας | Λύση | 412 | ✓ |
| 8 | Case: a perfect fake login page | Περίπτωση: μια τέλεια ψεύτικη σελίδα login | Πρόβλημα | 413 | ✓ |
| 9 | Passkeys: nothing to type, nothing to steal | Passkeys: τίποτα να πληκτρολογήσεις, τίποτα να κλαπεί | Λύση | 414 | ✓ |
| 10 | Or let an identity provider do it | Ή άσε έναν identity provider να το κάνει | Τεχνική | 415 | ✓ |
| 11 | Case: a stolen token | Περίπτωση: ένα κλεμμένο token | Πρόβλημα | 415 | ✓ |
| 12 | Recap | Ανακεφαλαίωση | Ανακεφαλαίωση | 416 | ✓ |

#### 33. Authorization — ✓ πηγή και βήματα

- Πρωτότυπο: [https://designed-to-scale.vercel.app/#/authorization/1](https://designed-to-scale.vercel.app/#/authorization/1)
- Κεφάλαιο 33 «Τι επιτρέπεται να κάνει κάποιος» · PDF σελ. 420 · HTML `#/chapter-authorization`
- Στοιχεία πρωτοτύπου που μεταφέρθηκαν: 13 διαγράμματα (1 ανά βήμα), 5 πάνελ, 13 callouts, 11 λίστες «τι άλλαξε», 6 στόχοι, μετρικές όλων των βημάτων.
- Συμπληρωματικό υλικό: επισκόπηση ✓, εμβάθυνση ✓ (1 νέα/συγκριτικά διαγράμματα), να θυμάσαι ✓, 3 ερωτήσεις συνέντευξης, 3 ασκήσεις, cheat card ✓.

| # | Βήμα πρωτοτύπου (EN) | Τίτλος στο βιβλίο (EL) | Είδος | PDF | Διάγραμμα |
|---|---|---|---|---|---|
| 1 | Logged in is not the same as allowed | Συνδεδεμένος δεν σημαίνει εξουσιοδοτημένος | Πρόβλημα | 421 | ✓ |
| 2 | Check ownership on every request | Έλεγχε την ιδιοκτησία σε κάθε request | Λύση | 421 | ✓ |
| 3 | Case: “role”: “admin” | Περίπτωση: «role»: «admin» | Πρόβλημα | 422 | ✓ |
| 4 | Let the database enforce tenants too | Άσε και τη βάση να επιβάλλει τους tenants | Τεχνική | 423 | ✓ |
| 5 | Roles: what each kind of user may do | Ρόλοι: τι μπορεί να κάνει κάθε είδος χρήστη | Τεχνική | 423 | ✓ |
| 6 | Relationships: sharing and teams | Σχέσεις: κοινή χρήση και ομάδες | Τεχνική | 424 | ✓ |
| 7 | Decide in one place | Αποφάσισε σε ένα σημείο | Τεχνική | 425 | ✓ |
| 8 | Case: a service with keys to everything | Περίπτωση: μια υπηρεσία με κλειδιά για τα πάντα | Πρόβλημα | 426 | ✓ |
| 9 | Least privilege | Least privilege | Λύση | 427 | ✓ |
| 10 | Case: the confused deputy | Περίπτωση: ο confused deputy | Πρόβλημα | 428 | ✓ |
| 11 | Act as the user, not as yourself | Ενήργησε ως ο χρήστης, όχι ως ο εαυτός σου | Λύση | 429 | ✓ |
| 12 | Audit logs: who saw what | Audit logs: ποιος είδε τι | Τεχνική | 430 | ✓ |
| 13 | Recap | Ανακεφαλαίωση | Ανακεφαλαίωση | 431 | ✓ |

#### 34. Encryption & Secrets — ✓ πηγή και βήματα

- Πρωτότυπο: [https://designed-to-scale.vercel.app/#/encryption/1](https://designed-to-scale.vercel.app/#/encryption/1)
- Κεφάλαιο 34 «Δεδομένα στο δίκτυο, στον δίσκο — και τα ίδια τα κλειδιά» · PDF σελ. 435 · HTML `#/chapter-encryption`
- Στοιχεία πρωτοτύπου που μεταφέρθηκαν: 12 διαγράμματα (1 ανά βήμα), 4 πάνελ, 12 callouts, 10 λίστες «τι άλλαξε», 5 στόχοι, μετρικές όλων των βημάτων.
- Συμπληρωματικό υλικό: επισκόπηση ✓, εμβάθυνση ✓ (1 νέα/συγκριτικά διαγράμματα), να θυμάσαι ✓, 3 ερωτήσεις συνέντευξης, 3 ασκήσεις, cheat card ✓.

| # | Βήμα πρωτοτύπου (EN) | Τίτλος στο βιβλίο (EL) | Είδος | PDF | Διάγραμμα |
|---|---|---|---|---|---|
| 1 | Plain HTTP on café Wi-Fi | Απλό HTTP στο Wi-Fi ενός καφέ | Πρόβλημα | 436 | ✓ |
| 2 | TLS: encrypt the wire | TLS: κρυπτογράφησε τη «γραμμή» | Λύση | 436 | ✓ |
| 3 | Case: the certificate expired at 3 a.m. | Περίπτωση: το πιστοποιητικό έληξε στις 3 τα ξημερώματα | Πρόβλημα | 437 | ✓ |
| 4 | Encrypt inside the data center too | Κρυπτογράφησε και μέσα στο data center | Τεχνική | 438 | ✓ |
| 5 | The stolen backup | Το κλεμμένο backup | Πρόβλημα | 438 | ✓ |
| 6 | Encrypt at rest, keep keys elsewhere | Κρυπτογράφησε at rest, κράτα τα κλειδιά αλλού | Λύση | 439 | ✓ |
| 7 | Rotating keys without re-encrypting everything | Περιστροφή κλειδιών χωρίς επανακρυπτογράφηση των πάντων | Τεχνική | 439 | ✓ |
| 8 | Case: a secret in the code | Περίπτωση: ένα μυστικό μέσα στον κώδικα | Πρόβλημα | 440 | ✓ |
| 9 | A secrets manager | Ένας secrets manager | Λύση | 441 | ✓ |
| 10 | Case: card numbers — tokenize them | Περίπτωση: αριθμοί καρτών — κάνε τους token | Τεχνική | 442 | ✓ |
| 11 | End-to-end: even the server can’t read it | End-to-end: ούτε ο server δεν μπορεί να τα διαβάσει | Τεχνική | 443 | ✓ |
| 12 | Recap | Ανακεφαλαίωση | Ανακεφαλαίωση | 443 | ✓ |

### Ενότητα 08 · Shipping → Μέρος 8 · Παράδοση λογισμικού

#### 35. Testing — ✓ πηγή και βήματα

- Πρωτότυπο: [https://designed-to-scale.vercel.app/#/testing/1](https://designed-to-scale.vercel.app/#/testing/1)
- Κεφάλαιο 35 «Πώς ξέρεις ότι μια αλλαγή είναι ασφαλής» · PDF σελ. 449 · HTML `#/chapter-testing`
- Στοιχεία πρωτοτύπου που μεταφέρθηκαν: 11 διαγράμματα (1 ανά βήμα), 3 πάνελ, 11 callouts, 8 λίστες «τι άλλαξε», 4 στόχοι, μετρικές όλων των βημάτων.
- Συμπληρωματικό υλικό: επισκόπηση ✓, εμβάθυνση ✓ (1 νέα/συγκριτικά διαγράμματα), να θυμάσαι ✓, 3 ερωτήσεις συνέντευξης, 3 ασκήσεις, cheat card ✓.

| # | Βήμα πρωτοτύπου (EN) | Τίτλος στο βιβλίο (EL) | Είδος | PDF | Διάγραμμα |
|---|---|---|---|---|---|
| 1 | Is this change safe? | Είναι ασφαλής αυτή η αλλαγή; | Προετοιμασία | 450 | ✓ |
| 2 | Clicking around misses things | Τα «κλικαρίσματα» χάνουν πράγματα | Πρόβλημα | 450 | ✓ |
| 3 | Unit tests: one piece, in isolation | Unit tests: ένα κομμάτι, μεμονωμένα | Λύση | 450 | ✓ |
| 4 | Test doubles stand in for the rest | Τα test doubles «παίζουν» τους υπόλοιπους | Τεχνική | 451 | ✓ |
| 5 | Integration tests: the real neighbours | Integration tests: οι πραγματικοί γείτονες | Λύση | 452 | ✓ |
| 6 | Contract tests: between teams | Contract tests: ανάμεσα σε ομάδες | Τεχνική | 452 | ✓ |
| 7 | End-to-end tests: the whole journey | End-to-end tests: ολόκληρη η διαδρομή | Λύση | 453 | ✓ |
| 8 | The test pyramid | Η πυραμίδα των tests | Διαπίστωση | 454 | ✓ |
| 9 | Case: the flaky test | Περίπτωση: το flaky test | Πρόβλημα | 455 | ✓ |
| 10 | Testing for load and for failure | Testing για φορτίο και για αποτυχίες | Τεχνική | 456 | ✓ |
| 11 | Recap | Ανακεφαλαίωση | Ανακεφαλαίωση | 456 | ✓ |

#### 36. CI/CD & Deployments — ✓ πηγή και βήματα

- Πρωτότυπο: [https://designed-to-scale.vercel.app/#/cicd/1](https://designed-to-scale.vercel.app/#/cicd/1)
- Κεφάλαιο 36 «Από το commit στην παραγωγή, με ασφάλεια» · PDF σελ. 460 · HTML `#/chapter-cicd`
- Στοιχεία πρωτοτύπου που μεταφέρθηκαν: 11 διαγράμματα (1 ανά βήμα), 2 πάνελ, 11 callouts, 8 λίστες «τι άλλαξε», 5 στόχοι, μετρικές όλων των βημάτων.
- Συμπληρωματικό υλικό: επισκόπηση ✓, εμβάθυνση ✓ (1 νέα/συγκριτικά διαγράμματα), να θυμάσαι ✓, 3 ερωτήσεις συνέντευξης, 3 ασκήσεις, cheat card ✓.

| # | Βήμα πρωτοτύπου (EN) | Τίτλος στο βιβλίο (EL) | Είδος | PDF | Διάγραμμα |
|---|---|---|---|---|---|
| 1 | Shipping by hand | Παράδοση με το χέρι | Προετοιμασία | 461 | ✓ |
| 2 | “It works on my machine” | «Στο δικό μου μηχάνημα δουλεύει» | Πρόβλημα | 461 | ✓ |
| 3 | Continuous integration | Continuous integration | Λύση | 462 | ✓ |
| 4 | Build once, promote the same artifact | Build μία φορά, «προβίβασε» το ίδιο artifact | Τεχνική | 462 | ✓ |
| 5 | Continuous delivery | Continuous delivery | Λύση | 463 | ✓ |
| 6 | Blue-green: switch, don’t replace | Blue-green: γύρνα, μην αντικαθιστάς | Τεχνική | 464 | ✓ |
| 7 | Canary: try it on a few users first | Canary: δοκίμασέ το πρώτα σε λίγους χρήστες | Τεχνική | 465 | ✓ |
| 8 | Case: the migration that breaks the old version | Περίπτωση: το migration που σπάει την παλιά έκδοση | Πρόβλημα | 466 | ✓ |
| 9 | Feature flags: deploy is not release | Feature flags: deploy δεν σημαίνει release | Τεχνική | 467 | ✓ |
| 10 | Measure the delivery itself | Μέτρα την ίδια την παράδοση | Διαπίστωση | 468 | ✓ |
| 11 | Recap | Ανακεφαλαίωση | Ανακεφαλαίωση | 468 | ✓ |

### Ενότητα 09 · Whole Systems → Μέρος 9 · Ολοκληρωμένα συστήματα

#### 37. HLD & LLD — ✓ πηγή και βήματα

- Πρωτότυπο: [https://designed-to-scale.vercel.app/#/hld-lld/1](https://designed-to-scale.vercel.app/#/hld-lld/1)
- Κεφάλαιο 37 «Ένα σύστημα, δύο επίπεδα ζουμ» · PDF σελ. 474 · HTML `#/chapter-hld-lld`
- Στοιχεία πρωτοτύπου που μεταφέρθηκαν: 8 διαγράμματα (1 ανά βήμα), 5 πάνελ, 8 callouts, 6 λίστες «τι άλλαξε», 4 στόχοι, μετρικές όλων των βημάτων.
- Συμπληρωματικό υλικό: επισκόπηση ✓, εμβάθυνση ✓ (1 νέα/συγκριτικά διαγράμματα), να θυμάσαι ✓, 3 ερωτήσεις συνέντευξης, 3 ασκήσεις, cheat card ✓.

| # | Βήμα πρωτοτύπου (EN) | Τίτλος στο βιβλίο (EL) | Είδος | PDF | Διάγραμμα |
|---|---|---|---|---|---|
| 1 | One system, two zoom levels | Ένα σύστημα, δύο επίπεδα ζουμ | Προετοιμασία | 475 | ✓ |
| 2 | High-level design: the map | High-level design: ο χάρτης | Τεχνική | 476 | ✓ |
| 3 | HLD decisions are trade-offs | Οι αποφάσεις του HLD είναι trade-offs | Trade-off | 477 | ✓ |
| 4 | Low-level design: inside one box | Low-level design: μέσα σε ένα κουτί | Λύση | 478 | ✓ |
| 5 | LLD decisions: states, schemas, edge cases | Αποφάσεις LLD: καταστάσεις, schemas, edge cases | Τεχνική | 478 | ✓ |
| 6 | Where they meet: contracts | Πού συναντώνται: τα contracts | Διαπίστωση | 479 | ✓ |
| 7 | Case: designing at the wrong level | Περίπτωση: σχεδιασμός στο λάθος επίπεδο | Trade-off | 480 | ✓ |
| 8 | Recap | Ανακεφαλαίωση | Ανακεφαλαίωση | 481 | ✓ |

#### 38. Design a URL Shortener — ✓ πηγή και βήματα

- Πρωτότυπο: [https://designed-to-scale.vercel.app/#/design-url-shortener/1](https://designed-to-scale.vercel.app/#/design-url-shortener/1)
- Κεφάλαιο 38 «Μελέτη περίπτωσης: ένας σύντομος σύνδεσμος για κάθε URL» · PDF σελ. 485 · HTML `#/chapter-design-url-shortener`
- Στοιχεία πρωτοτύπου που μεταφέρθηκαν: 12 διαγράμματα (1 ανά βήμα), 7 πάνελ, 12 callouts, 10 λίστες «τι άλλαξε», 5 στόχοι, μετρικές όλων των βημάτων.
- Συμπληρωματικό υλικό: επισκόπηση ✓, εμβάθυνση ✓ (1 νέα/συγκριτικά διαγράμματα), να θυμάσαι ✓, 3 ερωτήσεις συνέντευξης, 3 ασκήσεις, cheat card ✓.

| # | Βήμα πρωτοτύπου (EN) | Τίτλος στο βιβλίο (EL) | Είδος | PDF | Διάγραμμα |
|---|---|---|---|---|---|
| 1 | The brief: a link shortener | Η περιγραφή: ένας link shortener | Προετοιμασία | 486 | ✓ |
| 2 | Put numbers on it | Βάλε αριθμούς | Προετοιμασία | 486 | ✓ |
| 3 | The simplest thing that works | Το απλούστερο που δουλεύει | Λύση | 487 | ✓ |
| 4 | Where do codes come from? Try a hash | Από πού έρχονται οι κωδικοί; Δοκίμασε ένα hash | Πρόβλημα | 488 | ✓ |
| 5 | Count, then encode | Μέτρα, μετά κωδικοποίησε | Λύση | 489 | ✓ |
| 6 | Case: codes you can count | Περίπτωση: κωδικοί που μπορείς να μετρήσεις | Πρόβλημα | 490 | ✓ |
| 7 | Reads dominate: cache them | Οι αναγνώσεις κυριαρχούν: κάν' τες cache | Λύση | 491 | ✓ |
| 8 | Which redirect: 301 or 302? | Ποια ανακατεύθυνση: 301 ή 302; | Trade-off | 492 | ✓ |
| 9 | Three terabytes of keys: spread them out | Τρία terabytes κλειδιών: άπλωσέ τα | Λύση | 493 | ✓ |
| 10 | Counting clicks without slowing them | Μέτρηση κλικ χωρίς να τα επιβραδύνεις | Τεχνική | 494 | ✓ |
| 11 | Case: spammers love shorteners | Περίπτωση: οι spammers λατρεύουν τους shorteners | Πρόβλημα | 495 | ✓ |
| 12 | The finished design | Ο ολοκληρωμένος σχεδιασμός | Ανακεφαλαίωση | 496 | ✓ |

#### 39. Design a News Feed — ✓ πηγή και βήματα

- Πρωτότυπο: [https://designed-to-scale.vercel.app/#/design-news-feed/1](https://designed-to-scale.vercel.app/#/design-news-feed/1)
- Κεφάλαιο 39 «Μελέτη περίπτωσης: η αρχική σελίδα ενός κοινωνικού δικτύου» · PDF σελ. 501 · HTML `#/chapter-design-news-feed`
- Στοιχεία πρωτοτύπου που μεταφέρθηκαν: 12 διαγράμματα (1 ανά βήμα), 4 πάνελ, 12 callouts, 10 λίστες «τι άλλαξε», 5 στόχοι, μετρικές όλων των βημάτων.
- Συμπληρωματικό υλικό: επισκόπηση ✓, εμβάθυνση ✓ (1 νέα/συγκριτικά διαγράμματα), να θυμάσαι ✓, 3 ερωτήσεις συνέντευξης, 3 ασκήσεις, cheat card ✓.

| # | Βήμα πρωτοτύπου (EN) | Τίτλος στο βιβλίο (EL) | Είδος | PDF | Διάγραμμα |
|---|---|---|---|---|---|
| 1 | The brief: a home feed | Η περιγραφή: ένα home feed | Προετοιμασία | 502 | ✓ |
| 2 | Put numbers on it | Βάλε αριθμούς | Προετοιμασία | 502 | ✓ |
| 3 | First draft: build the feed when it’s asked for | Πρώτο προσχέδιο: χτίσε το feed όταν ζητηθεί | Λύση | 503 | ✓ |
| 4 | The work lands on the wrong side | Η δουλειά πέφτει στη λάθος πλευρά | Πρόβλημα | 503 | ✓ |
| 5 | Flip it: deliver posts when they’re written | Αντέστρεψέ το: παράδωσε τις αναρτήσεις όταν γράφονται | Λύση | 504 | ✓ |
| 6 | Store ids, not posts | Αποθήκευσε ids, όχι αναρτήσεις | Τεχνική | 505 | ✓ |
| 7 | Case: fifty million followers | Περίπτωση: πενήντα εκατομμύρια followers | Πρόβλημα | 506 | ✓ |
| 8 | Hybrid: push for most, pull for the famous | Υβριδικό: push για τους περισσότερους, pull για τους διάσημους | Λύση | 507 | ✓ |
| 9 | Case: feeds nobody reads | Περίπτωση: feeds που δεν διαβάζει κανείς | Trade-off | 508 | ✓ |
| 10 | Scrolling: cursors, not page numbers | Κύλιση: cursors, όχι αριθμοί σελίδων | Τεχνική | 509 | ✓ |
| 11 | Case: the feed cache is wiped | Περίπτωση: η cache των feeds σβήνεται | Διαπίστωση | 510 | ✓ |
| 12 | The finished design | Ο ολοκληρωμένος σχεδιασμός | Ανακεφαλαίωση | 511 | ✓ |

#### 40. Design a Chat System — ✓ πηγή και βήματα

- Πρωτότυπο: [https://designed-to-scale.vercel.app/#/design-chat/1](https://designed-to-scale.vercel.app/#/design-chat/1)
- Κεφάλαιο 40 «Μελέτη περίπτωσης: ένα chat όπου κάθε μήνυμα φτάνει, με σειρά, μία φορά» · PDF σελ. 516 · HTML `#/chapter-design-chat`
- Στοιχεία πρωτοτύπου που μεταφέρθηκαν: 12 διαγράμματα (1 ανά βήμα), 3 πάνελ, 12 callouts, 10 λίστες «τι άλλαξε», 5 στόχοι, μετρικές όλων των βημάτων.
- Συμπληρωματικό υλικό: επισκόπηση ✓, εμβάθυνση ✓ (1 νέα/συγκριτικά διαγράμματα), να θυμάσαι ✓, 3 ερωτήσεις συνέντευξης, 3 ασκήσεις, cheat card ✓.

| # | Βήμα πρωτοτύπου (EN) | Τίτλος στο βιβλίο (EL) | Είδος | PDF | Διάγραμμα |
|---|---|---|---|---|---|
| 1 | The brief: a chat app | Η περιγραφή: μια εφαρμογή chat | Προετοιμασία | 517 | ✓ |
| 2 | Put numbers on it | Βάλε αριθμούς | Προετοιμασία | 517 | ✓ |
| 3 | First draft: one server, two sockets | Πρώτο προσχέδιο: ένας server, δύο sockets | Λύση | 518 | ✓ |
| 4 | A hundred servers: where is Bob? | Εκατό servers: πού είναι ο Bob; | Πρόβλημα | 519 | ✓ |
| 5 | A registry of who is connected where | Ένα registry του ποιος είναι συνδεδεμένος πού | Λύση | 519 | ✓ |
| 6 | Write it down before you pass it on | Γράψ' το πριν το προωθήσεις | Λύση | 520 | ✓ |
| 7 | Case: Bob is in a tunnel | Περίπτωση: ο Bob είναι σε ένα τούνελ | Πρόβλημα | 521 | ✓ |
| 8 | Case: sent twice, shown once | Περίπτωση: στάλθηκε δύο φορές, εμφανίζεται μία | Πρόβλημα | 522 | ✓ |
| 9 | Group chats: store once, deliver to many | Ομαδικά chats: αποθήκευσε μία φορά, παράδωσε σε πολλούς | Τεχνική | 523 | ✓ |
| 10 | “Online” and “typing…” play by other rules | Το «online» και το «πληκτρολογεί…» παίζουν με άλλους κανόνες | Trade-off | 524 | ✓ |
| 11 | Case: a gateway dies | Περίπτωση: ένας gateway πεθαίνει | Πρόβλημα | 525 | ✓ |
| 12 | The finished design | Ο ολοκληρωμένος σχεδιασμός | Ανακεφαλαίωση | 526 | ✓ |

## 3. Συμπληρωματικά παραρτήματα

- Αριθμοί αναφοράς και Back-of-the-envelope Estimation · HTML `#/estimation-reference` · ίδιος τίτλος στις σημειώσεις.
- System Design Interview Framework · HTML `#/interview-framework` · ίδιος τίτλος στις σημειώσεις.

## 4. Στοιχεία του ιστότοπου εκτός μαθημάτων

| Στοιχείο | Κατάσταση στο site | Αντιμετώπιση |
|---|---|---|
| Πλοήγηση (μενού Course, 9 φάκελοι, 40 μαθήματα) | Λειτουργεί | Πίνακας περιεχομένων + bookmarks PDF· sidebar στην HTML |
| Αναζήτηση μαθημάτων | Λειτουργεί | Αναζήτηση πλήρους κειμένου στην HTML (χωρίς τόνους, με snippets) |
| Πρόοδος (π.χ. 3/3, 0/40) | Αποθηκεύεται στον browser | Πρόοδος ανά βήμα/κεφάλαιο σε localStorage στην HTML |
| Dark mode | Λειτουργεί | Light/Dark στην HTML (σέβεται και τη ρύθμιση συστήματος) |
| Χειριστήρια διαγράμματος (Replay, Pause, ←/→, R, Space, zoom) | Λειτουργούν | Stepper με ←/→, Space (παύση SMIL), «Όλα τα βήματα» στην HTML· αριθμημένα στιγμιότυπα στο PDF |
| 21 γλώσσες UI (μεταξύ τους Ελληνικά) | Επιλογέας γλώσσας· τα μαθήματα μένουν στα αγγλικά | Όλο το υλικό γράφτηκε απευθείας στα ελληνικά |
| Ανάγνωση φωναχτά (text-to-speech) | Υπάρχει στο bundle | Δεν μεταφέρθηκε (λειτουργία browser) |
| «Practice», «Design Lab», «Cheatsheets» | Εμφανίζουν «coming soon» — χωρίς περιεχόμενο | Δεν υπάρχει περιεχόμενο να μεταφερθεί· ασκήσεις και cheat sheet δημιουργήθηκαν ως συμπληρωματικό υλικό |

## 5. Περιορισμοί και τεχνικές επιλογές

- **Διαγράμματα:** τα πρωτότυπα είναι ισομετρικά (2.5D) με κίνηση. Εδώ σχεδιάστηκαν εκ νέου ως επίπεδα 2D (κάτοψη) από τα δεδομένα κάθε σκηνής: ίδιοι κόμβοι, ετικέτες, συνδέσεις, καταστάσεις (CPU, νεκροί/υπερφορτωμένοι κόμβοι, tags) και ροές. Η διάταξη είναι προσαρμοσμένη (όχι pixel-perfect αντιγραφή).
- **Κίνηση:** στο PDF οι ροές φαίνονται ως χρωματισμένες γραμμές με «πακέτα»· στην HTML τα πακέτα κινούνται (SVG/SMIL) κατά μήκος των συνδέσεων — προσέγγιση της ροής, όχι ακριβής αναπαραγωγή του χρονισμού του πρωτοτύπου.
- **Κείμενο:** ελληνική απόδοση/παράφραση και όχι αυτούσια αντιγραφή, γιατί το site δεν δηλώνει άδεια χρήσης. Labels διαγραμμάτων, μετρικές και «Τι άλλαξε» παραμένουν στα αγγλικά.
- **Μετρικές:** οι τιμές των chips υπολογίστηκαν με τις ίδιες συναρτήσεις μορφοποίησης της εφαρμογής.
- **Testing, βήμα 10:** στη δομημένη πηγή της έκδοσης αποκαταστάθηκε η σύνδεση Checkout ↔ Payment provider. Ο προορισμός `pay` τεκμηριώνεται από τα γειτονικά βήματα και την περιγραφή της δοκιμής. Η τιμή `fail: 0.2` του στιγμιότυπου διατηρήθηκε ως ιδιότητα της σύνδεσης. Πρόκειται για τοπική διόρθωση της σκηνής.
