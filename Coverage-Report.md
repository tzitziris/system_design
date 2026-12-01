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

Η σελιδοποίηση των PDF παραμένει σε αναμονή. Ο πίνακας χρησιμοποιεί εσωτερικές διευθύνσεις HTML.

## 2. Αντιστοίχιση ανά μάθημα και βήμα

### Ενότητα 01 · Foundations → Μέρος 1 · Θεμέλια

#### 01. How a Request Travels — ✓ πηγή και βήματα

- Πρωτότυπο: [https://designed-to-scale.vercel.app/#/request-lifecycle/1](https://designed-to-scale.vercel.app/#/request-lifecycle/1)
- Κεφάλαιο 1 «Το ταξίδι ενός request» · HTML `#/chapter-request-lifecycle`
- Στοιχεία πρωτοτύπου που μεταφέρθηκαν: 10 διαγράμματα (1 ανά βήμα), 1 πάνελ, 8 callouts, 8 λίστες «τι άλλαξε», 5 στόχοι, μετρικές όλων των βημάτων.
- Συμπληρωματικό υλικό: επισκόπηση ✓, εμβάθυνση ✓ (2 νέα/συγκριτικά διαγράμματα), να θυμάσαι ✓, 4 ερωτήσεις συνέντευξης, 4 ασκήσεις, cheat card ✓.

| # | Βήμα πρωτοτύπου (EN) | Τίτλος στο βιβλίο (EL) | Είδος | HTML | Διάγραμμα |
|---|---|---|---|---|---|
| 1 | Users say the shop feels slow | Οι χρήστες λένε ότι το κατάστημα είναι «αργό» | Πρόβλημα | `#/chapter-request-lifecycle/request-lifecycle-s1` | ✓ |
| 2 | Find the address (DNS) | Βρες τη διεύθυνση (DNS) | Τεχνική | `#/chapter-request-lifecycle/request-lifecycle-s2` | ✓ |
| 3 | Open a connection | Άνοιξε μια σύνδεση | Τεχνική | `#/chapter-request-lifecycle/request-lifecycle-s3` | ✓ |
| 4 | Send the request | Στείλε το request | Τεχνική | `#/chapter-request-lifecycle/request-lifecycle-s4` | ✓ |
| 5 | The server asks the database | Ο server ρωτά τη βάση δεδομένων | Τεχνική | `#/chapter-request-lifecycle/request-lifecycle-s5` | ✓ |
| 6 | The response comes home | Το response επιστρέφει σπίτι | Λύση | `#/chapter-request-lifecycle/request-lifecycle-s6` | ✓ |
| 7 | One page, forty more requests | Μία σελίδα, σαράντα επιπλέον requests | Τεχνική | `#/chapter-request-lifecycle/request-lifecycle-s7` | ✓ |
| 8 | Case: one slow query | Περίπτωση: ένα αργό query | Πρόβλημα | `#/chapter-request-lifecycle/request-lifecycle-s8` | ✓ |
| 9 | Case: a user in Sydney | Περίπτωση: ένας χρήστης στο Σίδνεϊ | Πρόβλημα | `#/chapter-request-lifecycle/request-lifecycle-s9` | ✓ |
| 10 | Where the time went | Πού πήγε ο χρόνος | Ανακεφαλαίωση | `#/chapter-request-lifecycle/request-lifecycle-s10` | ✓ |

#### 02. Latency & Throughput — ✓ πηγή και βήματα

- Πρωτότυπο: [https://designed-to-scale.vercel.app/#/latency-throughput/1](https://designed-to-scale.vercel.app/#/latency-throughput/1)
- Κεφάλαιο 2 «Δύο ερωτήματα για την ταχύτητα» · HTML `#/chapter-latency-throughput`
- Στοιχεία πρωτοτύπου που μεταφέρθηκαν: 10 διαγράμματα (1 ανά βήμα), 8 πάνελ, 10 callouts, 8 λίστες «τι άλλαξε», 5 στόχοι, μετρικές όλων των βημάτων.
- Συμπληρωματικό υλικό: επισκόπηση ✓, εμβάθυνση ✓ (0 νέα/συγκριτικά διαγράμματα), να θυμάσαι ✓, 4 ερωτήσεις συνέντευξης, 4 ασκήσεις, cheat card ✓.

| # | Βήμα πρωτοτύπου (EN) | Τίτλος στο βιβλίο (EL) | Είδος | HTML | Διάγραμμα |
|---|---|---|---|---|---|
| 1 | Two different questions | Δύο διαφορετικά ερωτήματα | Προετοιμασία | `#/chapter-latency-throughput/latency-throughput-s1` | ✓ |
| 2 | More users, same server | Περισσότεροι χρήστες, ίδιος server | Πρόβλημα | `#/chapter-latency-throughput/latency-throughput-s2` | ✓ |
| 3 | The hockey stick | Το «μπαστούνι του χόκεϊ» | Πρόβλημα | `#/chapter-latency-throughput/latency-throughput-s3` | ✓ |
| 4 | Averages hide the pain | Οι μέσοι όροι κρύβουν τον πόνο | Διαπίστωση | `#/chapter-latency-throughput/latency-throughput-s4` | ✓ |
| 5 | Add capacity, buy back latency | Πρόσθεσε χωρητικότητα, «αγόρασε» πίσω latency | Λύση | `#/chapter-latency-throughput/latency-throughput-s5` | ✓ |
| 6 | Distance is latency too | Και η απόσταση είναι latency | Διαπίστωση | `#/chapter-latency-throughput/latency-throughput-s6` | ✓ |
| 7 | Little’s Law: how much is in flight | Little's Law: πόσα βρίσκονται «εν πτήσει» | Διαπίστωση | `#/chapter-latency-throughput/latency-throughput-s7` | ✓ |
| 8 | One request, many servers | Ένα request, πολλοί servers | Πρόβλημα | `#/chapter-latency-throughput/latency-throughput-s8` | ✓ |
| 9 | Batching: more throughput, a bit more latency | Batching: περισσότερο throughput, λίγο περισσότερη latency | Trade-off | `#/chapter-latency-throughput/latency-throughput-s9` | ✓ |
| 10 | Recap | Ανακεφαλαίωση | Ανακεφαλαίωση | `#/chapter-latency-throughput/latency-throughput-s10` | ✓ |

#### 03. Napkin Math — ✓ πηγή και βήματα

- Πρωτότυπο: [https://designed-to-scale.vercel.app/#/napkin-math/1](https://designed-to-scale.vercel.app/#/napkin-math/1)
- Κεφάλαιο 3 «Υπολογισμοί «στο πόδι»» · HTML `#/chapter-napkin-math`
- Στοιχεία πρωτοτύπου που μεταφέρθηκαν: 9 διαγράμματα (1 ανά βήμα), 9 πάνελ, 8 callouts, 6 λίστες «τι άλλαξε», 5 στόχοι, μετρικές όλων των βημάτων.
- Συμπληρωματικό υλικό: επισκόπηση ✓, εμβάθυνση ✓ (1 νέα/συγκριτικά διαγράμματα), να θυμάσαι ✓, 3 ερωτήσεις συνέντευξης, 4 ασκήσεις, cheat card ✓.

| # | Βήμα πρωτοτύπου (EN) | Τίτλος στο βιβλίο (EL) | Είδος | HTML | Διάγραμμα |
|---|---|---|---|---|---|
| 1 | Will one server do? | Αρκεί ένας server; | Πρόβλημα | `#/chapter-napkin-math/napkin-math-s1` | ✓ |
| 2 | Daily users → requests per second | Από ημερήσιους χρήστες σε requests/s | Τεχνική | `#/chapter-napkin-math/napkin-math-s2` | ✓ |
| 3 | Plan for the peak, not the average | Σχεδίασε για την αιχμή, όχι για τον μέσο όρο | Διαπίστωση | `#/chapter-napkin-math/napkin-math-s3` | ✓ |
| 4 | How many servers? | Πόσοι servers; | Λύση | `#/chapter-napkin-math/napkin-math-s4` | ✓ |
| 5 | How much storage? | Πόσος αποθηκευτικός χώρος; | Τεχνική | `#/chapter-napkin-math/napkin-math-s5` | ✓ |
| 6 | How much network? | Πόσο δίκτυο; | Τεχνική | `#/chapter-napkin-math/napkin-math-s6` | ✓ |
| 7 | Will it fit in memory? | Χωράει στη μνήμη; | Τεχνική | `#/chapter-napkin-math/napkin-math-s7` | ✓ |
| 8 | Numbers worth memorising | Αριθμοί που αξίζει να απομνημονεύσεις | Διαπίστωση | `#/chapter-napkin-math/napkin-math-s8` | ✓ |
| 9 | Recap | Ανακεφαλαίωση | Ανακεφαλαίωση | `#/chapter-napkin-math/napkin-math-s9` | ✓ |

### Ενότητα 02 · Scaling → Μέρος 2 · Κλιμάκωση (Scaling)

#### 04. Vertical vs Horizontal Scaling — ✓ πηγή και βήματα

- Πρωτότυπο: [https://designed-to-scale.vercel.app/#/vertical-horizontal/1](https://designed-to-scale.vercel.app/#/vertical-horizontal/1)
- Κεφάλαιο 4 «Μεγαλύτερο μηχάνημα ή περισσότερα μηχανήματα;» · HTML `#/chapter-vertical-horizontal`
- Στοιχεία πρωτοτύπου που μεταφέρθηκαν: 11 διαγράμματα (1 ανά βήμα), 0 πάνελ, 11 callouts, 9 λίστες «τι άλλαξε», 5 στόχοι, μετρικές όλων των βημάτων.
- Συμπληρωματικό υλικό: επισκόπηση ✓, εμβάθυνση ✓ (1 νέα/συγκριτικά διαγράμματα), να θυμάσαι ✓, 3 ερωτήσεις συνέντευξης, 3 ασκήσεις, cheat card ✓.

| # | Βήμα πρωτοτύπου (EN) | Τίτλος στο βιβλίο (EL) | Είδος | HTML | Διάγραμμα |
|---|---|---|---|---|---|
| 1 | It starts with one server | Όλα ξεκινούν με έναν server | Προετοιμασία | `#/chapter-vertical-horizontal/vertical-horizontal-s1` | ✓ |
| 2 | Then you go viral | Και μετά γίνεσαι viral | Πρόβλημα | `#/chapter-vertical-horizontal/vertical-horizontal-s2` | ✓ |
| 3 | Way 1 — scale up | Τρόπος 1 — scale up | Λύση | `#/chapter-vertical-horizontal/vertical-horizontal-s3` | ✓ |
| 4 | …until you hit the ceiling | …μέχρι να χτυπήσεις το ταβάνι | Trade-off | `#/chapter-vertical-horizontal/vertical-horizontal-s4` | ✓ |
| 5 | …and it’s a single point of failure | …και είναι single point of failure | Πρόβλημα | `#/chapter-vertical-horizontal/vertical-horizontal-s5` | ✓ |
| 6 | Way 2 — scale out | Τρόπος 2 — scale out | Λύση | `#/chapter-vertical-horizontal/vertical-horizontal-s6` | ✓ |
| 7 | Peak capacity, idle all night | Χωρητικότητα αιχμής, άεργη όλη τη νύχτα | Πρόβλημα | `#/chapter-vertical-horizontal/vertical-horizontal-s7` | ✓ |
| 8 | Autoscaling: follow the demand | Autoscaling: ακολούθησε τη ζήτηση | Λύση | `#/chapter-vertical-horizontal/vertical-horizontal-s8` | ✓ |
| 9 | Case: the flash sale | Περίπτωση: η flash sale | Πρόβλημα | `#/chapter-vertical-horizontal/vertical-horizontal-s9` | ✓ |
| 10 | But who sends users where? | Ποιος όμως στέλνει τους χρήστες πού; | Πρόβλημα | `#/chapter-vertical-horizontal/vertical-horizontal-s10` | ✓ |
| 11 | Recap: up vs out | Ανακεφαλαίωση: up ή out | Ανακεφαλαίωση | `#/chapter-vertical-horizontal/vertical-horizontal-s11` | ✓ |

#### 05. Load Balancing — ✓ πηγή και βήματα

- Πρωτότυπο: [https://designed-to-scale.vercel.app/#/load-balancing/1](https://designed-to-scale.vercel.app/#/load-balancing/1)
- Κεφάλαιο 5 «Μία εξώπορτα για πολλούς servers» · HTML `#/chapter-load-balancing`
- Στοιχεία πρωτοτύπου που μεταφέρθηκαν: 12 διαγράμματα (1 ανά βήμα), 0 πάνελ, 12 callouts, 10 λίστες «τι άλλαξε», 5 στόχοι, μετρικές όλων των βημάτων.
- Συμπληρωματικό υλικό: επισκόπηση ✓, εμβάθυνση ✓ (1 νέα/συγκριτικά διαγράμματα), να θυμάσαι ✓, 4 ερωτήσεις συνέντευξης, 3 ασκήσεις, cheat card ✓.

| # | Βήμα πρωτοτύπου (EN) | Τίτλος στο βιβλίο (EL) | Είδος | HTML | Διάγραμμα |
|---|---|---|---|---|---|
| 1 | Three servers, one address | Τρεις servers, μία διεύθυνση | Πρόβλημα | `#/chapter-load-balancing/load-balancing-s1` | ✓ |
| 2 | Put a load balancer in front | Βάλε έναν load balancer μπροστά | Λύση | `#/chapter-load-balancing/load-balancing-s2` | ✓ |
| 3 | Round robin: take turns | Round robin: με τη σειρά | Τεχνική | `#/chapter-load-balancing/load-balancing-s3` | ✓ |
| 4 | When requests aren’t equal | Όταν τα requests δεν είναι ίσα | Πρόβλημα | `#/chapter-load-balancing/load-balancing-s4` | ✓ |
| 5 | Least connections | Least connections | Τεχνική | `#/chapter-load-balancing/load-balancing-s5` | ✓ |
| 6 | Health checks route around failure | Τα health checks παρακάμπτουν τις αποτυχίες | Τεχνική | `#/chapter-load-balancing/load-balancing-s6` | ✓ |
| 7 | Who balances the balancer? | Ποιος «ζυγίζει» τον ζυγιστή; | Πρόβλημα | `#/chapter-load-balancing/load-balancing-s7` | ✓ |
| 8 | Add a standby | Πρόσθεσε έναν standby | Λύση | `#/chapter-load-balancing/load-balancing-s8` | ✓ |
| 9 | Failover in seconds | Failover σε δευτερόλεπτα | Λύση | `#/chapter-load-balancing/load-balancing-s9` | ✓ |
| 10 | Route by what’s in the request | Δρομολόγηση με βάση το περιεχόμενο του request | Τεχνική | `#/chapter-load-balancing/load-balancing-s10` | ✓ |
| 11 | Case: deploying without downtime | Περίπτωση: deploy χωρίς downtime | Τεχνική | `#/chapter-load-balancing/load-balancing-s11` | ✓ |
| 12 | Recap | Ανακεφαλαίωση | Ανακεφαλαίωση | `#/chapter-load-balancing/load-balancing-s12` | ✓ |

#### 06. Stateless Services — ✓ πηγή και βήματα

- Πρωτότυπο: [https://designed-to-scale.vercel.app/#/stateless/1](https://designed-to-scale.vercel.app/#/stateless/1)
- Κεφάλαιο 6 «Κάθε server πρέπει να μπορεί να εξυπηρετήσει κάθε request» · HTML `#/chapter-stateless`
- Στοιχεία πρωτοτύπου που μεταφέρθηκαν: 10 διαγράμματα (1 ανά βήμα), 0 πάνελ, 10 callouts, 8 λίστες «τι άλλαξε», 5 στόχοι, μετρικές όλων των βημάτων.
- Συμπληρωματικό υλικό: επισκόπηση ✓, εμβάθυνση ✓ (1 νέα/συγκριτικά διαγράμματα), να θυμάσαι ✓, 3 ερωτήσεις συνέντευξης, 3 ασκήσεις, cheat card ✓.

| # | Βήμα πρωτοτύπου (EN) | Τίτλος στο βιβλίο (EL) | Είδος | HTML | Διάγραμμα |
|---|---|---|---|---|---|
| 1 | Alice logs in | Η Alice συνδέεται | Προετοιμασία | `#/chapter-stateless/stateless-s1` | ✓ |
| 2 | Her next request lands elsewhere | Το επόμενο request της πάει αλλού | Πρόβλημα | `#/chapter-stateless/stateless-s2` | ✓ |
| 3 | Fix 1: sticky sessions | Λύση 1: sticky sessions | Λύση | `#/chapter-stateless/stateless-s3` | ✓ |
| 4 | …until Server A dies | …μέχρι να πεθάνει ο Server A | Πρόβλημα | `#/chapter-stateless/stateless-s4` | ✓ |
| 5 | Fix 2: move the state out | Λύση 2: βγάλε την κατάσταση έξω | Λύση | `#/chapter-stateless/stateless-s5` | ✓ |
| 6 | Now losing a server is a non-event | Τώρα η απώλεια ενός server είναι «μη γεγονός» | Διαπίστωση | `#/chapter-stateless/stateless-s6` | ✓ |
| 7 | Or: let the request carry it | Ή: άσε το request να την κουβαλά | Τεχνική | `#/chapter-stateless/stateless-s7` | ✓ |
| 8 | Case: files on a local disk | Περίπτωση: αρχεία σε τοπικό δίσκο | Πρόβλημα | `#/chapter-stateless/stateless-s8` | ✓ |
| 9 | Put files in object storage | Βάλε τα αρχεία σε object storage | Λύση | `#/chapter-stateless/stateless-s9` | ✓ |
| 10 | Recap | Ανακεφαλαίωση | Ανακεφαλαίωση | `#/chapter-stateless/stateless-s10` | ✓ |

#### 07. Caching — ✓ πηγή και βήματα

- Πρωτότυπο: [https://designed-to-scale.vercel.app/#/caching/1](https://designed-to-scale.vercel.app/#/caching/1)
- Κεφάλαιο 7 «Κράτα τις απαντήσεις κάπου πολύ πιο γρήγορο» · HTML `#/chapter-caching`
- Στοιχεία πρωτοτύπου που μεταφέρθηκαν: 13 διαγράμματα (1 ανά βήμα), 5 πάνελ, 13 callouts, 9 λίστες «τι άλλαξε», 5 στόχοι, μετρικές όλων των βημάτων.
- Συμπληρωματικό υλικό: επισκόπηση ✓, εμβάθυνση ✓ (1 νέα/συγκριτικά διαγράμματα), να θυμάσαι ✓, 4 ερωτήσεις συνέντευξης, 4 ασκήσεις, cheat card ✓.

| # | Βήμα πρωτοτύπου (EN) | Τίτλος στο βιβλίο (EL) | Είδος | HTML | Διάγραμμα |
|---|---|---|---|---|---|
| 1 | Every page hits the database | Κάθε σελίδα χτυπά τη βάση | Πρόβλημα | `#/chapter-caching/caching-s1` | ✓ |
| 2 | The same few things, over and over | Τα ίδια λίγα πράγματα, ξανά και ξανά | Διαπίστωση | `#/chapter-caching/caching-s2` | ✓ |
| 3 | Put a cache in front | Βάλε μια cache μπροστά | Λύση | `#/chapter-caching/caching-s3` | ✓ |
| 4 | Hit rate is everything | Το hit rate είναι το παν | Τεχνική | `#/chapter-caching/caching-s4` | ✓ |
| 5 | The price changed. The cache didn’t. | Η τιμή άλλαξε. Η cache όχι. | Πρόβλημα | `#/chapter-caching/caching-s5` | ✓ |
| 6 | Invalidate on write, expire with a TTL | Invalidate στην εγγραφή, λήξη με TTL | Λύση | `#/chapter-caching/caching-s6` | ✓ |
| 7 | Memory runs out | Η μνήμη τελειώνει | Trade-off | `#/chapter-caching/caching-s7` | ✓ |
| 8 | Case: the cache stampede | Περίπτωση: το cache stampede | Πρόβλημα | `#/chapter-caching/caching-s8` | ✓ |
| 9 | Let one request refill it | Άσε ένα request να το ξαναγεμίσει | Λύση | `#/chapter-caching/caching-s9` | ✓ |
| 10 | Case: asking for what isn’t there | Περίπτωση: ερωτήσεις για ό,τι δεν υπάρχει | Πρόβλημα | `#/chapter-caching/caching-s10` | ✓ |
| 11 | Remember the “no” as well | Θυμήσου και το «όχι» | Λύση | `#/chapter-caching/caching-s11` | ✓ |
| 12 | Caches everywhere | Caches παντού | Διαπίστωση | `#/chapter-caching/caching-s12` | ✓ |
| 13 | Recap | Ανακεφαλαίωση | Ανακεφαλαίωση | `#/chapter-caching/caching-s13` | ✓ |

#### 08. Content Delivery — ✓ πηγή και βήματα

- Πρωτότυπο: [https://designed-to-scale.vercel.app/#/cdn/1](https://designed-to-scale.vercel.app/#/cdn/1)
- Κεφάλαιο 8 «Αντίγραφα κοντά στους χρήστες σου» · HTML `#/chapter-cdn`
- Στοιχεία πρωτοτύπου που μεταφέρθηκαν: 10 διαγράμματα (1 ανά βήμα), 1 πάνελ, 10 callouts, 7 λίστες «τι άλλαξε», 5 στόχοι, μετρικές όλων των βημάτων.
- Συμπληρωματικό υλικό: επισκόπηση ✓, εμβάθυνση ✓ (1 νέα/συγκριτικά διαγράμματα), να θυμάσαι ✓, 3 ερωτήσεις συνέντευξης, 3 ασκήσεις, cheat card ✓.

| # | Βήμα πρωτοτύπου (EN) | Τίτλος στο βιβλίο (EL) | Είδος | HTML | Διάγραμμα |
|---|---|---|---|---|---|
| 1 | Your users are far away | Οι χρήστες σου είναι μακριά | Πρόβλημα | `#/chapter-cdn/cdn-s1` | ✓ |
| 2 | Most bytes are the same for everyone | Τα περισσότερα bytes είναι ίδια για όλους | Διαπίστωση | `#/chapter-cdn/cdn-s2` | ✓ |
| 3 | Put copies at the edge | Βάλε αντίγραφα στο edge | Λύση | `#/chapter-cdn/cdn-s3` | ✓ |
| 4 | First requests are misses | Τα πρώτα requests είναι misses | Τεχνική | `#/chapter-cdn/cdn-s4` | ✓ |
| 5 | You ship a new logo. Nobody sees it. | Ανεβάζεις νέο logo. Δεν το βλέπει κανείς. | Πρόβλημα | `#/chapter-cdn/cdn-s5` | ✓ |
| 6 | Give every version a new name | Δώσε σε κάθε έκδοση νέο όνομα | Λύση | `#/chapter-cdn/cdn-s6` | ✓ |
| 7 | Spikes hit the edge, not you | Οι αιχμές χτυπούν το edge, όχι εσένα | Διαπίστωση | `#/chapter-cdn/cdn-s7` | ✓ |
| 8 | Case: never cache someone’s cart | Περίπτωση: μην κάνεις ποτέ cache το καλάθι κάποιου | Πρόβλημα | `#/chapter-cdn/cdn-s8` | ✓ |
| 9 | Origin shield: one more layer | Origin shield: ένα ακόμη επίπεδο | Τεχνική | `#/chapter-cdn/cdn-s9` | ✓ |
| 10 | Recap | Ανακεφαλαίωση | Ανακεφαλαίωση | `#/chapter-cdn/cdn-s10` | ✓ |

### Ενότητα 03 · Data & Storage → Μέρος 3 · Δεδομένα & Αποθήκευση

#### 09. SQL vs NoSQL — ✓ πηγή και βήματα

- Πρωτότυπο: [https://designed-to-scale.vercel.app/#/sql-nosql/1](https://designed-to-scale.vercel.app/#/sql-nosql/1)
- Κεφάλαιο 9 «Πίνακες, έγγραφα ή απλά κλειδιά» · HTML `#/chapter-sql-nosql`
- Στοιχεία πρωτοτύπου που μεταφέρθηκαν: 10 διαγράμματα (1 ανά βήμα), 5 πάνελ, 10 callouts, 6 λίστες «τι άλλαξε», 5 στόχοι, μετρικές όλων των βημάτων.
- Συμπληρωματικό υλικό: επισκόπηση ✓, εμβάθυνση ✓ (1 νέα/συγκριτικά διαγράμματα), να θυμάσαι ✓, 3 ερωτήσεις συνέντευξης, 3 ασκήσεις, cheat card ✓.

| # | Βήμα πρωτοτύπου (EN) | Τίτλος στο βιβλίο (EL) | Είδος | HTML | Διάγραμμα |
|---|---|---|---|---|---|
| 1 | Data in tables | Δεδομένα σε πίνακες | Προετοιμασία | `#/chapter-sql-nosql/sql-nosql-s1` | ✓ |
| 2 | All or nothing: transactions | Όλα ή τίποτα: transactions | Τεχνική | `#/chapter-sql-nosql/sql-nosql-s2` | ✓ |
| 3 | Growing pains | Πόνοι ανάπτυξης | Πρόβλημα | `#/chapter-sql-nosql/sql-nosql-s3` | ✓ |
| 4 | Documents: each record its own shape | Έγγραφα: κάθε εγγραφή με το δικό της σχήμα | Λύση | `#/chapter-sql-nosql/sql-nosql-s4` | ✓ |
| 5 | Key–value: just look it up | Key-value: απλώς ψάξ' το | Τεχνική | `#/chapter-sql-nosql/sql-nosql-s5` | ✓ |
| 6 | What NoSQL gives up | Τι θυσιάζει το NoSQL | Trade-off | `#/chapter-sql-nosql/sql-nosql-s6` | ✓ |
| 7 | Use each where it fits | Χρησιμοποίησε το καθένα εκεί που ταιριάζει | Λύση | `#/chapter-sql-nosql/sql-nosql-s7` | ✓ |
| 8 | Case: “red running shoes” | Περίπτωση: «κόκκινα παπούτσια τρεξίματος» | Πρόβλημα | `#/chapter-sql-nosql/sql-nosql-s8` | ✓ |
| 9 | More specialised stores | Ακόμα πιο εξειδικευμένες βάσεις | Διαπίστωση | `#/chapter-sql-nosql/sql-nosql-s9` | ✓ |
| 10 | Recap | Ανακεφαλαίωση | Ανακεφαλαίωση | `#/chapter-sql-nosql/sql-nosql-s10` | ✓ |

#### 10. Indexes — ✓ πηγή και βήματα

- Πρωτότυπο: [https://designed-to-scale.vercel.app/#/indexes/1](https://designed-to-scale.vercel.app/#/indexes/1)
- Κεφάλαιο 10 «Το ευρετήριο που κάνει τα δευτερόλεπτα milliseconds» · HTML `#/chapter-indexes`
- Στοιχεία πρωτοτύπου που μεταφέρθηκαν: 11 διαγράμματα (1 ανά βήμα), 7 πάνελ, 11 callouts, 7 λίστες «τι άλλαξε», 5 στόχοι, μετρικές όλων των βημάτων.
- Συμπληρωματικό υλικό: επισκόπηση ✓, εμβάθυνση ✓ (1 νέα/συγκριτικά διαγράμματα), να θυμάσαι ✓, 3 ερωτήσεις συνέντευξης, 4 ασκήσεις, cheat card ✓.

| # | Βήμα πρωτοτύπου (EN) | Τίτλος στο βιβλίο (EL) | Είδος | HTML | Διάγραμμα |
|---|---|---|---|---|---|
| 1 | Finding one user takes two seconds | Η εύρεση ενός χρήστη κοστίζει δύο δευτερόλεπτα | Πρόβλημα | `#/chapter-indexes/indexes-s1` | ✓ |
| 2 | How a phone book does it | Πώς το κάνει ένας τηλεφωνικός κατάλογος | Διαπίστωση | `#/chapter-indexes/indexes-s2` | ✓ |
| 3 | Add an index | Πρόσθεσε έναν index | Λύση | `#/chapter-indexes/indexes-s3` | ✓ |
| 4 | Why B-trees stay shallow | Γιατί τα B-trees μένουν ρηχά | Τεχνική | `#/chapter-indexes/indexes-s4` | ✓ |
| 5 | Every index makes writes slower | Κάθε index κάνει τις εγγραφές πιο αργές | Trade-off | `#/chapter-indexes/indexes-s5` | ✓ |
| 6 | Composite indexes: order matters | Composite indexes: η σειρά μετράει | Τεχνική | `#/chapter-indexes/indexes-s6` | ✓ |
| 7 | Case: queries the index can’t help | Περίπτωση: queries που ο index δεν μπορεί να βοηθήσει | Πρόβλημα | `#/chapter-indexes/indexes-s7` | ✓ |
| 8 | Case: the index nobody uses | Περίπτωση: ο index που δεν χρησιμοποιεί κανείς | Πρόβλημα | `#/chapter-indexes/indexes-s8` | ✓ |
| 9 | Ask the database: EXPLAIN | Ρώτα τη βάση: EXPLAIN | Τεχνική | `#/chapter-indexes/indexes-s9` | ✓ |
| 10 | Covering indexes: skip the table | Covering indexes: παράκαμψε τον πίνακα | Τεχνική | `#/chapter-indexes/indexes-s10` | ✓ |
| 11 | Recap | Ανακεφαλαίωση | Ανακεφαλαίωση | `#/chapter-indexes/indexes-s11` | ✓ |

#### 11. Storage Engines — ✓ πηγή και βήματα

- Πρωτότυπο: [https://designed-to-scale.vercel.app/#/storage-engines/1](https://designed-to-scale.vercel.app/#/storage-engines/1)
- Κεφάλαιο 11 «Τι κάνει πραγματικά η βάση με μια εγγραφή» · HTML `#/chapter-storage-engines`
- Στοιχεία πρωτοτύπου που μεταφέρθηκαν: 13 διαγράμματα (1 ανά βήμα), 1 πάνελ, 13 callouts, 10 λίστες «τι άλλαξε», 5 στόχοι, μετρικές όλων των βημάτων.
- Συμπληρωματικό υλικό: επισκόπηση ✓, εμβάθυνση ✓ (1 νέα/συγκριτικά διαγράμματα), να θυμάσαι ✓, 3 ερωτήσεις συνέντευξης, 3 ασκήσεις, cheat card ✓.

| # | Βήμα πρωτοτύπου (EN) | Τίτλος στο βιβλίο (EL) | Είδος | HTML | Διάγραμμα |
|---|---|---|---|---|---|
| 1 | Memory and disk | Μνήμη και δίσκος | Προετοιμασία | `#/chapter-storage-engines/storage-engines-s1` | ✓ |
| 2 | Fast and wrong: memory first, disk whenever | Γρήγορο και λάθος: πρώτα μνήμη, δίσκος «κάποτε» | Πρόβλημα | `#/chapter-storage-engines/storage-engines-s2` | ✓ |
| 3 | Write it down first: the write-ahead log | Γράψ' το πρώτα: το write-ahead log | Λύση | `#/chapter-storage-engines/storage-engines-s3` | ✓ |
| 4 | Case: how sure is “saved”? | Περίπτωση: πόσο σίγουρο είναι το «αποθηκεύτηκε»; | Trade-off | `#/chapter-storage-engines/storage-engines-s4` | ✓ |
| 5 | The log can’t grow for ever | Το log δεν μπορεί να μεγαλώνει για πάντα | Τεχνική | `#/chapter-storage-engines/storage-engines-s5` | ✓ |
| 6 | The classic engine: pages and B-trees, updated in place | Ο κλασικός engine: σελίδες και B-trees, ενημέρωση στη θέση τους | Διαπίστωση | `#/chapter-storage-engines/storage-engines-s6` | ✓ |
| 7 | Case: a firehose of writes | Περίπτωση: ένας «πυροσβεστικός κρουνός» εγγραφών | Πρόβλημα | `#/chapter-storage-engines/storage-engines-s7` | ✓ |
| 8 | Never update in place: the LSM-tree | Ποτέ ενημέρωση στη θέση: το LSM-tree | Λύση | `#/chapter-storage-engines/storage-engines-s8` | ✓ |
| 9 | Case: where is my key? | Περίπτωση: πού είναι το κλειδί μου; | Πρόβλημα | `#/chapter-storage-engines/storage-engines-s9` | ✓ |
| 10 | Compaction: tidying up in the background | Compaction: τακτοποίηση στο παρασκήνιο | Τεχνική | `#/chapter-storage-engines/storage-engines-s10` | ✓ |
| 11 | B-tree or LSM? | B-tree ή LSM; | Trade-off | `#/chapter-storage-engines/storage-engines-s11` | ✓ |
| 12 | Case: rows or columns? | Περίπτωση: γραμμές ή στήλες; | Διαπίστωση | `#/chapter-storage-engines/storage-engines-s12` | ✓ |
| 13 | Recap | Ανακεφαλαίωση | Ανακεφαλαίωση | `#/chapter-storage-engines/storage-engines-s13` | ✓ |

#### 12. Replication — ✓ πηγή και βήματα

- Πρωτότυπο: [https://designed-to-scale.vercel.app/#/replication/1](https://designed-to-scale.vercel.app/#/replication/1)
- Κεφάλαιο 12 «Αντίγραφα της βάσης σε πολλά μηχανήματα» · HTML `#/chapter-replication`
- Στοιχεία πρωτοτύπου που μεταφέρθηκαν: 11 διαγράμματα (1 ανά βήμα), 2 πάνελ, 11 callouts, 8 λίστες «τι άλλαξε», 5 στόχοι, μετρικές όλων των βημάτων.
- Συμπληρωματικό υλικό: επισκόπηση ✓, εμβάθυνση ✓ (1 νέα/συγκριτικά διαγράμματα), να θυμάσαι ✓, 3 ερωτήσεις συνέντευξης, 3 ασκήσεις, cheat card ✓.

| # | Βήμα πρωτοτύπου (EN) | Τίτλος στο βιβλίο (EL) | Είδος | HTML | Διάγραμμα |
|---|---|---|---|---|---|
| 1 | One database, doing everything | Μία βάση που κάνει τα πάντα | Πρόβλημα | `#/chapter-replication/replication-s1` | ✓ |
| 2 | Keep copies: leader and followers | Κράτα αντίγραφα: leader και followers | Λύση | `#/chapter-replication/replication-s2` | ✓ |
| 3 | Send reads to the followers | Στείλε τις αναγνώσεις στους followers | Λύση | `#/chapter-replication/replication-s3` | ✓ |
| 4 | Copies lag behind | Τα αντίγραφα μένουν πίσω | Πρόβλημα | `#/chapter-replication/replication-s4` | ✓ |
| 5 | Read your own writes | Διάβασε τις δικές σου εγγραφές | Τεχνική | `#/chapter-replication/replication-s5` | ✓ |
| 6 | The leader dies | Ο leader πεθαίνει | Πρόβλημα | `#/chapter-replication/replication-s6` | ✓ |
| 7 | Failover: promote a follower | Failover: προβίβασε έναν follower | Λύση | `#/chapter-replication/replication-s7` | ✓ |
| 8 | Case: the 20-minute report | Περίπτωση: η αναφορά των 20 λεπτών | Πρόβλημα | `#/chapter-replication/replication-s8` | ✓ |
| 9 | Case: the migration with no WHERE | Περίπτωση: το migration χωρίς WHERE | Πρόβλημα | `#/chapter-replication/replication-s9` | ✓ |
| 10 | Three ways to replicate | Τρεις τρόποι replication | Διαπίστωση | `#/chapter-replication/replication-s10` | ✓ |
| 11 | Recap | Ανακεφαλαίωση | Ανακεφαλαίωση | `#/chapter-replication/replication-s11` | ✓ |

#### 13. Sharding — ✓ πηγή και βήματα

- Πρωτότυπο: [https://designed-to-scale.vercel.app/#/sharding/1](https://designed-to-scale.vercel.app/#/sharding/1)
- Κεφάλαιο 13 «Μοίρασε τα δεδομένα σε πολλά μηχανήματα» · HTML `#/chapter-sharding`
- Στοιχεία πρωτοτύπου που μεταφέρθηκαν: 9 διαγράμματα (1 ανά βήμα), 4 πάνελ, 9 callouts, 7 λίστες «τι άλλαξε», 5 στόχοι, μετρικές όλων των βημάτων.
- Συμπληρωματικό υλικό: επισκόπηση ✓, εμβάθυνση ✓ (1 νέα/συγκριτικά διαγράμματα), να θυμάσαι ✓, 3 ερωτήσεις συνέντευξης, 3 ασκήσεις, cheat card ✓.

| # | Βήμα πρωτοτύπου (EN) | Τίτλος στο βιβλίο (EL) | Είδος | HTML | Διάγραμμα |
|---|---|---|---|---|---|
| 1 | Too big for one machine | Πολύ μεγάλο για ένα μηχάνημα | Πρόβλημα | `#/chapter-sharding/sharding-s1` | ✓ |
| 2 | Split the data: sharding | Μοίρασε τα δεδομένα: sharding | Λύση | `#/chapter-sharding/sharding-s2` | ✓ |
| 3 | Ranges create hot spots | Τα εύρη δημιουργούν hot spots | Πρόβλημα | `#/chapter-sharding/sharding-s3` | ✓ |
| 4 | Hash the key | Κάνε hash το κλειδί | Λύση | `#/chapter-sharding/sharding-s4` | ✓ |
| 5 | Case: the celebrity | Περίπτωση: η διασημότητα | Πρόβλημα | `#/chapter-sharding/sharding-s5` | ✓ |
| 6 | Cache it, or split it | Κάνε το cache ή σπάσ' το | Λύση | `#/chapter-sharding/sharding-s6` | ✓ |
| 7 | Queries that span every shard | Queries που απλώνονται σε κάθε shard | Trade-off | `#/chapter-sharding/sharding-s7` | ✓ |
| 8 | Adding a shard moves almost everything | Η προσθήκη shard μετακινεί σχεδόν τα πάντα | Πρόβλημα | `#/chapter-sharding/sharding-s8` | ✓ |
| 9 | Recap | Ανακεφαλαίωση | Ανακεφαλαίωση | `#/chapter-sharding/sharding-s9` | ✓ |

#### 14. Consistent Hashing — ✓ πηγή και βήματα

- Πρωτότυπο: [https://designed-to-scale.vercel.app/#/consistent-hashing/1](https://designed-to-scale.vercel.app/#/consistent-hashing/1)
- Κεφάλαιο 14 «Πρόσθεσε servers, μετακίνησε ελάχιστα δεδομένα» · HTML `#/chapter-consistent-hashing`
- Στοιχεία πρωτοτύπου που μεταφέρθηκαν: 10 διαγράμματα (1 ανά βήμα), 2 πάνελ, 10 callouts, 8 λίστες «τι άλλαξε», 5 στόχοι, μετρικές όλων των βημάτων.
- Συμπληρωματικό υλικό: επισκόπηση ✓, εμβάθυνση ✓ (1 νέα/συγκριτικά διαγράμματα), να θυμάσαι ✓, 3 ερωτήσεις συνέντευξης, 3 ασκήσεις, cheat card ✓.

| # | Βήμα πρωτοτύπου (EN) | Τίτλος στο βιβλίο (EL) | Είδος | HTML | Διάγραμμα |
|---|---|---|---|---|---|
| 1 | hash % N breaks when N changes | Το hash % N σπάει όταν αλλάζει το N | Πρόβλημα | `#/chapter-consistent-hashing/consistent-hashing-s1` | ✓ |
| 2 | Bend the hash space into a ring | Λύγισε τον χώρο των hashes σε δακτύλιο | Τεχνική | `#/chapter-consistent-hashing/consistent-hashing-s2` | ✓ |
| 3 | Each key goes clockwise | Κάθε κλειδί πηγαίνει δεξιόστροφα | Τεχνική | `#/chapter-consistent-hashing/consistent-hashing-s3` | ✓ |
| 4 | Adding a server moves one arc | Η προσθήκη server μετακινεί ένα τόξο | Λύση | `#/chapter-consistent-hashing/consistent-hashing-s4` | ✓ |
| 5 | Removing a server moves one arc too | Και η αφαίρεση server μετακινεί ένα τόξο | Τεχνική | `#/chapter-consistent-hashing/consistent-hashing-s5` | ✓ |
| 6 | Random positions, uneven arcs | Τυχαίες θέσεις, άνισα τόξα | Πρόβλημα | `#/chapter-consistent-hashing/consistent-hashing-s6` | ✓ |
| 7 | Virtual nodes even it out | Τα virtual nodes το εξισορροπούν | Λύση | `#/chapter-consistent-hashing/consistent-hashing-s7` | ✓ |
| 8 | Copies on the next servers clockwise | Αντίγραφα στους επόμενους servers δεξιόστροφα | Τεχνική | `#/chapter-consistent-hashing/consistent-hashing-s8` | ✓ |
| 9 | Case: growing a cache cluster | Περίπτωση: μεγαλώνοντας ένα cluster cache | Διαπίστωση | `#/chapter-consistent-hashing/consistent-hashing-s9` | ✓ |
| 10 | Recap | Ανακεφαλαίωση | Ανακεφαλαίωση | `#/chapter-consistent-hashing/consistent-hashing-s10` | ✓ |

#### 15. Unique IDs at Scale — ✓ πηγή και βήματα

- Πρωτότυπο: [https://designed-to-scale.vercel.app/#/unique-ids/1](https://designed-to-scale.vercel.app/#/unique-ids/1)
- Κεφάλαιο 15 «Ένα όνομα για κάθε γραμμή, χωρίς κοινό μετρητή» · HTML `#/chapter-unique-ids`
- Στοιχεία πρωτοτύπου που μεταφέρθηκαν: 12 διαγράμματα (1 ανά βήμα), 6 πάνελ, 12 callouts, 9 λίστες «τι άλλαξε», 5 στόχοι, μετρικές όλων των βημάτων.
- Συμπληρωματικό υλικό: επισκόπηση ✓, εμβάθυνση ✓ (2 νέα/συγκριτικά διαγράμματα), να θυμάσαι ✓, 3 ερωτήσεις συνέντευξης, 3 ασκήσεις, cheat card ✓.

| # | Βήμα πρωτοτύπου (EN) | Τίτλος στο βιβλίο (EL) | Είδος | HTML | Διάγραμμα |
|---|---|---|---|---|---|
| 1 | Every row needs a name | Κάθε γραμμή χρειάζεται ένα όνομα | Προετοιμασία | `#/chapter-unique-ids/unique-ids-s1` | ✓ |
| 2 | Two shards, two counters | Δύο shards, δύο μετρητές | Πρόβλημα | `#/chapter-unique-ids/unique-ids-s2` | ✓ |
| 3 | Way 1 — one counter for everyone | Τρόπος 1 — ένας μετρητής για όλους | Λύση | `#/chapter-unique-ids/unique-ids-s3` | ✓ |
| 4 | Hand out blocks, not single numbers | Δώσε μπλοκ, όχι μεμονωμένους αριθμούς | Τεχνική | `#/chapter-unique-ids/unique-ids-s4` | ✓ |
| 5 | Way 2 — pick a number nobody else will | Τρόπος 2 — διάλεξε έναν αριθμό που κανείς άλλος δεν θα διαλέξει | Λύση | `#/chapter-unique-ids/unique-ids-s5` | ✓ |
| 6 | Case: random ids and the index | Περίπτωση: τυχαία ids και ο index | Πρόβλημα | `#/chapter-unique-ids/unique-ids-s6` | ✓ |
| 7 | Put the time in front | Βάλε τον χρόνο μπροστά | Λύση | `#/chapter-unique-ids/unique-ids-s7` | ✓ |
| 8 | Way 3 — Snowflake ids | Τρόπος 3 — Snowflake ids | Λύση | `#/chapter-unique-ids/unique-ids-s8` | ✓ |
| 9 | Case: the clock steps back | Περίπτωση: το ρολόι πηγαίνει πίσω | Πρόβλημα | `#/chapter-unique-ids/unique-ids-s9` | ✓ |
| 10 | Case: what an id gives away | Περίπτωση: τι «μαρτυρά» ένα id | Trade-off | `#/chapter-unique-ids/unique-ids-s10` | ✓ |
| 11 | Which id for which job | Ποιο id για ποια δουλειά | Trade-off | `#/chapter-unique-ids/unique-ids-s11` | ✓ |
| 12 | Recap | Ανακεφαλαίωση | Ανακεφαλαίωση | `#/chapter-unique-ids/unique-ids-s12` | ✓ |

#### 16. CAP & Consistency — ✓ πηγή και βήματα

- Πρωτότυπο: [https://designed-to-scale.vercel.app/#/cap/1](https://designed-to-scale.vercel.app/#/cap/1)
- Κεφάλαιο 16 «Σωστό ή διαθέσιμο, όταν σπάει το δίκτυο» · HTML `#/chapter-cap`
- Στοιχεία πρωτοτύπου που μεταφέρθηκαν: 11 διαγράμματα (1 ανά βήμα), 5 πάνελ, 11 callouts, 7 λίστες «τι άλλαξε», 5 στόχοι, μετρικές όλων των βημάτων.
- Συμπληρωματικό υλικό: επισκόπηση ✓, εμβάθυνση ✓ (1 νέα/συγκριτικά διαγράμματα), να θυμάσαι ✓, 3 ερωτήσεις συνέντευξης, 3 ασκήσεις, cheat card ✓.

| # | Βήμα πρωτοτύπου (EN) | Τίτλος στο βιβλίο (EL) | Είδος | HTML | Διάγραμμα |
|---|---|---|---|---|---|
| 1 | Copies in two regions | Αντίγραφα σε δύο regions | Προετοιμασία | `#/chapter-cap/cap-s1` | ✓ |
| 2 | The network splits | Το δίκτυο χωρίζεται | Πρόβλημα | `#/chapter-cap/cap-s2` | ✓ |
| 3 | Option 1: stay consistent | Επιλογή 1: μείνε συνεπής | Τεχνική | `#/chapter-cap/cap-s3` | ✓ |
| 4 | Option 2: stay available | Επιλογή 2: μείνε διαθέσιμος | Τεχνική | `#/chapter-cap/cap-s4` | ✓ |
| 5 | Healing: eventual consistency | Θεραπεία: eventual consistency | Τεχνική | `#/chapter-cap/cap-s5` | ✓ |
| 6 | Case: “last” by whose clock? | Περίπτωση: «τελευταία» με ποιανού το ρολόι; | Πρόβλημα | `#/chapter-cap/cap-s6` | ✓ |
| 7 | What CAP actually says | Τι λέει πραγματικά το CAP | Διαπίστωση | `#/chapter-cap/cap-s7` | ✓ |
| 8 | Quorums: tune the trade-off | Quorums: ρύθμισε το trade-off | Τεχνική | `#/chapter-cap/cap-s8` | ✓ |
| 9 | Case: a payment and a like | Περίπτωση: μια πληρωμή και ένα like | Τεχνική | `#/chapter-cap/cap-s9` | ✓ |
| 10 | Consistency is a spectrum | Η consistency είναι φάσμα | Διαπίστωση | `#/chapter-cap/cap-s10` | ✓ |
| 11 | Recap | Ανακεφαλαίωση | Ανακεφαλαίωση | `#/chapter-cap/cap-s11` | ✓ |

#### 17. Consensus & Leader Election — ✓ πηγή και βήματα

- Πρωτότυπο: [https://designed-to-scale.vercel.app/#/consensus/1](https://designed-to-scale.vercel.app/#/consensus/1)
- Κεφάλαιο 17 «Πώς μια ομάδα servers συμφωνεί σε μία αλήθεια» · HTML `#/chapter-consensus`
- Στοιχεία πρωτοτύπου που μεταφέρθηκαν: 12 διαγράμματα (1 ανά βήμα), 5 πάνελ, 12 callouts, 10 λίστες «τι άλλαξε», 6 στόχοι, μετρικές όλων των βημάτων.
- Συμπληρωματικό υλικό: επισκόπηση ✓, εμβάθυνση ✓ (2 νέα/συγκριτικά διαγράμματα), να θυμάσαι ✓, 3 ερωτήσεις συνέντευξης, 4 ασκήσεις, cheat card ✓.

| # | Βήμα πρωτοτύπου (EN) | Τίτλος στο βιβλίο (EL) | Είδος | HTML | Διάγραμμα |
|---|---|---|---|---|---|
| 1 | One leader, two followers | Ένας leader, δύο followers | Προετοιμασία | `#/chapter-consensus/consensus-s1` | ✓ |
| 2 | Two leaders at once | Δύο leaders ταυτόχρονα | Πρόβλημα | `#/chapter-consensus/consensus-s2` | ✓ |
| 3 | The rule: nothing counts without a majority | Ο κανόνας: τίποτα δεν μετράει χωρίς πλειοψηφία | Λύση | `#/chapter-consensus/consensus-s3` | ✓ |
| 4 | How a leader gets elected | Πώς εκλέγεται ένας leader | Τεχνική | `#/chapter-consensus/consensus-s4` | ✓ |
| 5 | A write is committed by a majority | Μια εγγραφή γίνεται committed από πλειοψηφία | Τεχνική | `#/chapter-consensus/consensus-s5` | ✓ |
| 6 | The old leader steps down | Ο παλιός leader παραιτείται | Λύση | `#/chapter-consensus/consensus-s6` | ✓ |
| 7 | How many nodes? | Πόσοι κόμβοι; | Διαπίστωση | `#/chapter-consensus/consensus-s7` | ✓ |
| 8 | Case: the leader that paused | Περίπτωση: ο leader που «πάγωσε» | Πρόβλημα | `#/chapter-consensus/consensus-s8` | ✓ |
| 9 | Fencing tokens | Fencing tokens | Λύση | `#/chapter-consensus/consensus-s9` | ✓ |
| 10 | What consensus costs | Τι κοστίζει το consensus | Trade-off | `#/chapter-consensus/consensus-s10` | ✓ |
| 11 | You use it far more than you write it | Το χρησιμοποιείς πολύ περισσότερο απ' όσο το γράφεις | Διαπίστωση | `#/chapter-consensus/consensus-s11` | ✓ |
| 12 | Recap | Ανακεφαλαίωση | Ανακεφαλαίωση | `#/chapter-consensus/consensus-s12` | ✓ |

#### 18. Transactions & Isolation — ✓ πηγή και βήματα

- Πρωτότυπο: [https://designed-to-scale.vercel.app/#/transactions/1](https://designed-to-scale.vercel.app/#/transactions/1)
- Κεφάλαιο 18 «Μία βάση σωστή, όταν πολλοί την αλλάζουν μαζί» · HTML `#/chapter-transactions`
- Στοιχεία πρωτοτύπου που μεταφέρθηκαν: 13 διαγράμματα (1 ανά βήμα), 8 πάνελ, 13 callouts, 10 λίστες «τι άλλαξε», 6 στόχοι, μετρικές όλων των βημάτων.
- Συμπληρωματικό υλικό: επισκόπηση ✓, εμβάθυνση ✓ (1 νέα/συγκριτικά διαγράμματα), να θυμάσαι ✓, 4 ερωτήσεις συνέντευξης, 3 ασκήσεις, cheat card ✓.

| # | Βήμα πρωτοτύπου (EN) | Τίτλος στο βιβλίο (EL) | Είδος | HTML | Διάγραμμα |
|---|---|---|---|---|---|
| 1 | One seat left | Μία θέση απέμεινε | Προετοιμασία | `#/chapter-transactions/transactions-s1` | ✓ |
| 2 | Both of them get it | Την παίρνουν και οι δύο | Πρόβλημα | `#/chapter-transactions/transactions-s2` | ✓ |
| 3 | A transaction alone doesn’t stop it | Ένα transaction από μόνο του δεν το σταματά | Διαπίστωση | `#/chapter-transactions/transactions-s3` | ✓ |
| 4 | Lock the row while you decide | Κλείδωσε τη γραμμή όσο αποφασίζεις | Λύση | `#/chapter-transactions/transactions-s4` | ✓ |
| 5 | Or do it in one statement | Ή κάν' το σε ένα statement | Τεχνική | `#/chapter-transactions/transactions-s5` | ✓ |
| 6 | Optimistic: check a version number | Optimistic: έλεγξε έναν αριθμό έκδοσης | Τεχνική | `#/chapter-transactions/transactions-s6` | ✓ |
| 7 | Isolation levels | Isolation levels | Διαπίστωση | `#/chapter-transactions/transactions-s7` | ✓ |
| 8 | Case: locking a row that doesn’t exist yet | Περίπτωση: κλείδωμα γραμμής που δεν υπάρχει ακόμα | Πρόβλημα | `#/chapter-transactions/transactions-s8` | ✓ |
| 9 | Case: the deadlock | Περίπτωση: το deadlock | Πρόβλημα | `#/chapter-transactions/transactions-s9` | ✓ |
| 10 | Constraints: the last line of defence | Constraints: η τελευταία γραμμή άμυνας | Λύση | `#/chapter-transactions/transactions-s10` | ✓ |
| 11 | Case: a lock held during a payment | Περίπτωση: lock κατά τη διάρκεια μιας πληρωμής | Πρόβλημα | `#/chapter-transactions/transactions-s11` | ✓ |
| 12 | Reserve, pay, then confirm | Κράτησε, πλήρωσε, μετά επιβεβαίωσε | Λύση | `#/chapter-transactions/transactions-s12` | ✓ |
| 13 | Recap | Ανακεφαλαίωση | Ανακεφαλαίωση | `#/chapter-transactions/transactions-s13` | ✓ |

#### 19. Files & Media — ✓ πηγή και βήματα

- Πρωτότυπο: [https://designed-to-scale.vercel.app/#/files/1](https://designed-to-scale.vercel.app/#/files/1)
- Κεφάλαιο 19 «Πού πηγαίνουν οι φωτογραφίες και τα videos» · HTML `#/chapter-files`
- Στοιχεία πρωτοτύπου που μεταφέρθηκαν: 13 διαγράμματα (1 ανά βήμα), 4 πάνελ, 13 callouts, 11 λίστες «τι άλλαξε», 5 στόχοι, μετρικές όλων των βημάτων.
- Συμπληρωματικό υλικό: επισκόπηση ✓, εμβάθυνση ✓ (1 νέα/συγκριτικά διαγράμματα), να θυμάσαι ✓, 3 ερωτήσεις συνέντευξης, 3 ασκήσεις, cheat card ✓.

| # | Βήμα πρωτοτύπου (EN) | Τίτλος στο βιβλίο (EL) | Είδος | HTML | Διάγραμμα |
|---|---|---|---|---|---|
| 1 | Photos in the database | Φωτογραφίες μέσα στη βάση | Προετοιμασία | `#/chapter-files/files-s1` | ✓ |
| 2 | Two terabytes a day | Δύο terabytes την ημέρα | Πρόβλημα | `#/chapter-files/files-s2` | ✓ |
| 3 | Bytes in object storage, facts in the database | Τα bytes σε object storage, τα στοιχεία στη βάση | Λύση | `#/chapter-files/files-s3` | ✓ |
| 4 | Case: a 2 GB video over a phone connection | Περίπτωση: ένα video 2 GB από σύνδεση κινητού | Πρόβλημα | `#/chapter-files/files-s4` | ✓ |
| 5 | Upload straight to storage | Ανέβασε απευθείας στο storage | Λύση | `#/chapter-files/files-s5` | ✓ |
| 6 | Big files: upload in parts | Μεγάλα αρχεία: upload σε κομμάτια | Τεχνική | `#/chapter-files/files-s6` | ✓ |
| 7 | Make the versions people actually download | Φτιάξε τις εκδόσεις που πραγματικά κατεβάζουν οι χρήστες | Τεχνική | `#/chapter-files/files-s7` | ✓ |
| 8 | Serve them from the edge | Σέρβιρέ τα από το edge | Λύση | `#/chapter-files/files-s8` | ✓ |
| 9 | Video: let the player choose | Video: άσε τον player να διαλέξει | Τεχνική | `#/chapter-files/files-s9` | ✓ |
| 10 | Case: rows without files, files without rows | Περίπτωση: γραμμές χωρίς αρχεία, αρχεία χωρίς γραμμές | Πρόβλημα | `#/chapter-files/files-s10` | ✓ |
| 11 | Old files can live somewhere cheaper | Τα παλιά αρχεία μπορούν να ζουν κάπου φθηνότερα | Trade-off | `#/chapter-files/files-s11` | ✓ |
| 12 | Case: the bucket anyone can list | Περίπτωση: το bucket που μπορεί να απαριθμήσει οποιοσδήποτε | Πρόβλημα | `#/chapter-files/files-s12` | ✓ |
| 13 | Recap | Ανακεφαλαίωση | Ανακεφαλαίωση | `#/chapter-files/files-s13` | ✓ |

### Ενότητα 04 · Communication → Μέρος 4 · Επικοινωνία

#### 20. REST, RPC & GraphQL — ✓ πηγή και βήματα

- Πρωτότυπο: [https://designed-to-scale.vercel.app/#/apis/1](https://designed-to-scale.vercel.app/#/apis/1)
- Κεφάλαιο 20 «Τα συμβόλαια ανάμεσα σε προγράμματα» · HTML `#/chapter-apis`
- Στοιχεία πρωτοτύπου που μεταφέρθηκαν: 10 διαγράμματα (1 ανά βήμα), 7 πάνελ, 10 callouts, 7 λίστες «τι άλλαξε», 5 στόχοι, μετρικές όλων των βημάτων.
- Συμπληρωματικό υλικό: επισκόπηση ✓, εμβάθυνση ✓ (1 νέα/συγκριτικά διαγράμματα), να θυμάσαι ✓, 3 ερωτήσεις συνέντευξης, 3 ασκήσεις, cheat card ✓.

| # | Βήμα πρωτοτύπου (EN) | Τίτλος στο βιβλίο (EL) | Είδος | HTML | Διάγραμμα |
|---|---|---|---|---|---|
| 1 | Programs need a contract | Τα προγράμματα χρειάζονται συμβόλαιο | Προετοιμασία | `#/chapter-apis/apis-s1` | ✓ |
| 2 | REST: resources and verbs | REST: resources και verbs | Τεχνική | `#/chapter-apis/apis-s2` | ✓ |
| 3 | Chatty and bloated on a phone | «Φλύαρο» και φουσκωμένο σε ένα κινητό | Πρόβλημα | `#/chapter-apis/apis-s3` | ✓ |
| 4 | GraphQL: ask for exactly what you need | GraphQL: ζήτα ακριβώς ό,τι χρειάζεσαι | Λύση | `#/chapter-apis/apis-s4` | ✓ |
| 5 | Flexible queries can be expensive | Τα ευέλικτα queries μπορεί να είναι ακριβά | Trade-off | `#/chapter-apis/apis-s5` | ✓ |
| 6 | Inside the data center: RPC | Μέσα στο data center: RPC | Τεχνική | `#/chapter-apis/apis-s6` | ✓ |
| 7 | Case: a list with 2 million items | Περίπτωση: μια λίστα με 2 εκατομμύρια στοιχεία | Τεχνική | `#/chapter-apis/apis-s7` | ✓ |
| 8 | Case: renaming a field breaks old apps | Περίπτωση: η μετονομασία ενός πεδίου σπάει παλιές εφαρμογές | Πρόβλημα | `#/chapter-apis/apis-s8` | ✓ |
| 9 | Which one, where? | Ποιο, πού; | Διαπίστωση | `#/chapter-apis/apis-s9` | ✓ |
| 10 | Recap | Ανακεφαλαίωση | Ανακεφαλαίωση | `#/chapter-apis/apis-s10` | ✓ |

#### 21. Message Queues — ✓ πηγή και βήματα

- Πρωτότυπο: [https://designed-to-scale.vercel.app/#/queues/1](https://designed-to-scale.vercel.app/#/queues/1)
- Κεφάλαιο 21 «Δουλειά που δεν πρέπει να κάνει κανέναν να περιμένει» · HTML `#/chapter-queues`
- Στοιχεία πρωτοτύπου που μεταφέρθηκαν: 11 διαγράμματα (1 ανά βήμα), 1 πάνελ, 11 callouts, 9 λίστες «τι άλλαξε», 5 στόχοι, μετρικές όλων των βημάτων.
- Συμπληρωματικό υλικό: επισκόπηση ✓, εμβάθυνση ✓ (1 νέα/συγκριτικά διαγράμματα), να θυμάσαι ✓, 3 ερωτήσεις συνέντευξης, 3 ασκήσεις, cheat card ✓.

| # | Βήμα πρωτοτύπου (EN) | Τίτλος στο βιβλίο (EL) | Είδος | HTML | Διάγραμμα |
|---|---|---|---|---|---|
| 1 | Slow work inside the request | Αργή δουλειά μέσα στο request | Πρόβλημα | `#/chapter-queues/queues-s1` | ✓ |
| 2 | Put a queue in between | Βάλε μια ουρά ανάμεσα | Λύση | `#/chapter-queues/queues-s2` | ✓ |
| 3 | A spike becomes a backlog | Μια αιχμή γίνεται εκκρεμότητα | Διαπίστωση | `#/chapter-queues/queues-s3` | ✓ |
| 4 | Add workers to drain it | Πρόσθεσε workers για να την αδειάσεις | Τεχνική | `#/chapter-queues/queues-s4` | ✓ |
| 5 | A worker dies mid-job | Ένας worker πεθαίνει στη μέση ενός job | Πρόβλημα | `#/chapter-queues/queues-s5` | ✓ |
| 6 | Acknowledge when done | Επιβεβαίωσε όταν τελειώσεις | Λύση | `#/chapter-queues/queues-s6` | ✓ |
| 7 | Poison messages and the dead-letter queue | Poison messages και η dead-letter queue | Τεχνική | `#/chapter-queues/queues-s7` | ✓ |
| 8 | Case: messages out of order | Περίπτωση: μηνύματα εκτός σειράς | Πρόβλημα | `#/chapter-queues/queues-s8` | ✓ |
| 9 | Order per key with partitions | Σειρά ανά κλειδί με partitions | Λύση | `#/chapter-queues/queues-s9` | ✓ |
| 10 | When the backlog never drains | Όταν η εκκρεμότητα δεν αδειάζει ποτέ | Τεχνική | `#/chapter-queues/queues-s10` | ✓ |
| 11 | Recap | Ανακεφαλαίωση | Ανακεφαλαίωση | `#/chapter-queues/queues-s11` | ✓ |

#### 22. Pub/Sub & Events — ✓ πηγή και βήματα

- Πρωτότυπο: [https://designed-to-scale.vercel.app/#/pubsub/1](https://designed-to-scale.vercel.app/#/pubsub/1)
- Κεφάλαιο 22 «Όταν ένα γεγονός πρέπει να πυροδοτεί πολλά άλλα» · HTML `#/chapter-pubsub`
- Στοιχεία πρωτοτύπου που μεταφέρθηκαν: 10 διαγράμματα (1 ανά βήμα), 3 πάνελ, 10 callouts, 6 λίστες «τι άλλαξε», 5 στόχοι, μετρικές όλων των βημάτων.
- Συμπληρωματικό υλικό: επισκόπηση ✓, εμβάθυνση ✓ (2 νέα/συγκριτικά διαγράμματα), να θυμάσαι ✓, 3 ερωτήσεις συνέντευξης, 3 ασκήσεις, cheat card ✓.

| # | Βήμα πρωτοτύπου (EN) | Τίτλος στο βιβλίο (EL) | Είδος | HTML | Διάγραμμα |
|---|---|---|---|---|---|
| 1 | Checkout calls everyone | Το checkout καλεί όλους | Πρόβλημα | `#/chapter-pubsub/pubsub-s1` | ✓ |
| 2 | Email is down, so nobody can buy | Το email είναι κάτω, άρα κανείς δεν μπορεί να αγοράσει | Πρόβλημα | `#/chapter-pubsub/pubsub-s2` | ✓ |
| 3 | Publish an event instead | Δημοσίευσε ένα event αντί γι' αυτό | Λύση | `#/chapter-pubsub/pubsub-s3` | ✓ |
| 4 | Queue or topic? | Ουρά ή topic; | Διαπίστωση | `#/chapter-pubsub/pubsub-s4` | ✓ |
| 5 | New features just subscribe | Οι νέες λειτουργίες απλώς κάνουν subscribe | Λύση | `#/chapter-pubsub/pubsub-s5` | ✓ |
| 6 | A subscriber is down? It catches up | Ένας subscriber είναι κάτω; Προλαβαίνει αργότερα | Διαπίστωση | `#/chapter-pubsub/pubsub-s6` | ✓ |
| 7 | What events cost | Τι κοστίζουν τα events | Trade-off | `#/chapter-pubsub/pubsub-s7` | ✓ |
| 8 | Case: saved, but never announced | Περίπτωση: αποθηκεύτηκε, αλλά δεν ανακοινώθηκε ποτέ | Πρόβλημα | `#/chapter-pubsub/pubsub-s8` | ✓ |
| 9 | Case: replaying history | Περίπτωση: επανάληψη του ιστορικού | Διαπίστωση | `#/chapter-pubsub/pubsub-s9` | ✓ |
| 10 | Recap | Ανακεφαλαίωση | Ανακεφαλαίωση | `#/chapter-pubsub/pubsub-s10` | ✓ |

#### 23. Real-time Updates — ✓ πηγή και βήματα

- Πρωτότυπο: [https://designed-to-scale.vercel.app/#/realtime/1](https://designed-to-scale.vercel.app/#/realtime/1)
- Κεφάλαιο 23 «Τα events μέχρι την οθόνη του χρήστη» · HTML `#/chapter-realtime`
- Στοιχεία πρωτοτύπου που μεταφέρθηκαν: 10 διαγράμματα (1 ανά βήμα), 1 πάνελ, 10 callouts, 8 λίστες «τι άλλαξε», 5 στόχοι, μετρικές όλων των βημάτων.
- Συμπληρωματικό υλικό: επισκόπηση ✓, εμβάθυνση ✓ (1 νέα/συγκριτικά διαγράμματα), να θυμάσαι ✓, 3 ερωτήσεις συνέντευξης, 3 ασκήσεις, cheat card ✓.

| # | Βήμα πρωτοτύπου (EN) | Τίτλος στο βιβλίο (EL) | Είδος | HTML | Διάγραμμα |
|---|---|---|---|---|---|
| 1 | Bob sent a message. How does Alice find out? | Ο Bob έστειλε ένα μήνυμα. Πώς το μαθαίνει η Alice; | Πρόβλημα | `#/chapter-realtime/realtime-s1` | ✓ |
| 2 | Polling: keep asking | Polling: ρώτα συνέχεια | Τεχνική | `#/chapter-realtime/realtime-s2` | ✓ |
| 3 | Polling a million phones | Polling από ένα εκατομμύριο κινητά | Πρόβλημα | `#/chapter-realtime/realtime-s3` | ✓ |
| 4 | Long polling: hold the request open | Long polling: κράτα το request ανοιχτό | Λύση | `#/chapter-realtime/realtime-s4` | ✓ |
| 5 | Server-Sent Events: one response that never ends | Server-Sent Events: ένα response που δεν τελειώνει ποτέ | Τεχνική | `#/chapter-realtime/realtime-s5` | ✓ |
| 6 | WebSockets: talk both ways | WebSockets: μιλήστε και προς τις δύο μεριές | Τεχνική | `#/chapter-realtime/realtime-s6` | ✓ |
| 7 | Scaling: which server has Alice? | Κλιμάκωση: ποιος server έχει την Alice; | Διαπίστωση | `#/chapter-realtime/realtime-s7` | ✓ |
| 8 | Case: Alice’s phone is offline | Περίπτωση: το κινητό της Alice είναι offline | Πρόβλημα | `#/chapter-realtime/realtime-s8` | ✓ |
| 9 | Presence: who’s online | Presence: ποιος είναι online | Τεχνική | `#/chapter-realtime/realtime-s9` | ✓ |
| 10 | Recap | Ανακεφαλαίωση | Ανακεφαλαίωση | `#/chapter-realtime/realtime-s10` | ✓ |

### Ενότητα 05 · Reliability → Μέρος 5 · Αξιοπιστία

#### 24. Redundancy & Failover — ✓ πηγή και βήματα

- Πρωτότυπο: [https://designed-to-scale.vercel.app/#/redundancy/1](https://designed-to-scale.vercel.app/#/redundancy/1)
- Κεφάλαιο 24 «Δύο από όλα — και να αποτυγχάνουν ανεξάρτητα» · HTML `#/chapter-redundancy`
- Στοιχεία πρωτοτύπου που μεταφέρθηκαν: 12 διαγράμματα (1 ανά βήμα), 2 πάνελ, 12 callouts, 9 λίστες «τι άλλαξε», 5 στόχοι, μετρικές όλων των βημάτων.
- Συμπληρωματικό υλικό: επισκόπηση ✓, εμβάθυνση ✓ (2 νέα/συγκριτικά διαγράμματα), να θυμάσαι ✓, 3 ερωτήσεις συνέντευξης, 3 ασκήσεις, cheat card ✓.

| # | Βήμα πρωτοτύπου (EN) | Τίτλος στο βιβλίο (EL) | Είδος | HTML | Διάγραμμα |
|---|---|---|---|---|---|
| 1 | How available is one of everything? | Πόσο διαθέσιμο είναι «ένα από όλα»; | Προετοιμασία | `#/chapter-redundancy/redundancy-s1` | ✓ |
| 2 | Every box is a single point of failure | Κάθε κουτί είναι single point of failure | Πρόβλημα | `#/chapter-redundancy/redundancy-s2` | ✓ |
| 3 | Redundancy: two of everything | Redundancy: δύο από όλα | Λύση | `#/chapter-redundancy/redundancy-s3` | ✓ |
| 4 | Copies that fail together | Αντίγραφα που αποτυγχάνουν μαζί | Πρόβλημα | `#/chapter-redundancy/redundancy-s4` | ✓ |
| 5 | Spread across availability zones | Απλώσου σε availability zones | Λύση | `#/chapter-redundancy/redundancy-s5` | ✓ |
| 6 | Zone A goes dark — failover | Η zone A σβήνει — failover | Λύση | `#/chapter-redundancy/redundancy-s6` | ✓ |
| 7 | How fast, and how much lost? | Πόσο γρήγορα, και πόσα χαμένα; | Τεχνική | `#/chapter-redundancy/redundancy-s7` | ✓ |
| 8 | Untested failover doesn’t work | Failover που δεν δοκιμάστηκε δεν δουλεύει | Διαπίστωση | `#/chapter-redundancy/redundancy-s8` | ✓ |
| 9 | Case: the bug that’s everywhere at once | Περίπτωση: το bug που είναι παντού ταυτόχρονα | Πρόβλημα | `#/chapter-redundancy/redundancy-s9` | ✓ |
| 10 | Canary releases | Canary releases | Λύση | `#/chapter-redundancy/redundancy-s10` | ✓ |
| 11 | Beyond zones: multiple regions | Πέρα από τις zones: πολλαπλά regions | Τεχνική | `#/chapter-redundancy/redundancy-s11` | ✓ |
| 12 | Recap | Ανακεφαλαίωση | Ανακεφαλαίωση | `#/chapter-redundancy/redundancy-s12` | ✓ |

#### 25. Rate Limiting — ✓ πηγή και βήματα

- Πρωτότυπο: [https://designed-to-scale.vercel.app/#/rate-limiting/1](https://designed-to-scale.vercel.app/#/rate-limiting/1)
- Κεφάλαιο 25 «Ένας κανόνας δικαιοσύνης για κοινή χωρητικότητα» · HTML `#/chapter-rate-limiting`
- Στοιχεία πρωτοτύπου που μεταφέρθηκαν: 9 διαγράμματα (1 ανά βήμα), 1 πάνελ, 9 callouts, 6 λίστες «τι άλλαξε», 5 στόχοι, μετρικές όλων των βημάτων.
- Συμπληρωματικό υλικό: επισκόπηση ✓, εμβάθυνση ✓ (1 νέα/συγκριτικά διαγράμματα), να θυμάσαι ✓, 3 ερωτήσεις συνέντευξης, 3 ασκήσεις, cheat card ✓.

| # | Βήμα πρωτοτύπου (EN) | Τίτλος στο βιβλίο (EL) | Είδος | HTML | Διάγραμμα |
|---|---|---|---|---|---|
| 1 | One script, everyone suffers | Ένα script, όλοι υποφέρουν | Πρόβλημα | `#/chapter-rate-limiting/rate-limiting-s1` | ✓ |
| 2 | A rate limiter at the front door | Ένας rate limiter στην εξώπορτα | Λύση | `#/chapter-rate-limiting/rate-limiting-s2` | ✓ |
| 3 | How it counts: the token bucket | Πώς μετρά: το token bucket | Τεχνική | `#/chapter-rate-limiting/rate-limiting-s3` | ✓ |
| 4 | Windows vs buckets | Παράθυρα ή κουβάδες | Τεχνική | `#/chapter-rate-limiting/rate-limiting-s4` | ✓ |
| 5 | Many gateways, one budget | Πολλά gateways, ένας προϋπολογισμός | Πρόβλημα | `#/chapter-rate-limiting/rate-limiting-s5` | ✓ |
| 6 | Tell clients how to behave | Πες στους clients πώς να συμπεριφερθούν | Τεχνική | `#/chapter-rate-limiting/rate-limiting-s6` | ✓ |
| 7 | Case: one customer’s 10,000 users | Περίπτωση: οι 10.000 χρήστες ενός πελάτη | Πρόβλημα | `#/chapter-rate-limiting/rate-limiting-s7` | ✓ |
| 8 | When everyone spikes: shed load | Όταν όλοι κάνουν αιχμή: απόρριψη φορτίου | Τεχνική | `#/chapter-rate-limiting/rate-limiting-s8` | ✓ |
| 9 | Recap | Ανακεφαλαίωση | Ανακεφαλαίωση | `#/chapter-rate-limiting/rate-limiting-s9` | ✓ |

#### 26. Timeouts & Retries — ✓ πηγή και βήματα

- Πρωτότυπο: [https://designed-to-scale.vercel.app/#/timeouts-retries/1](https://designed-to-scale.vercel.app/#/timeouts-retries/1)
- Κεφάλαιο 26 «Όταν η υπηρεσία που καλείς έχει πρόβλημα» · HTML `#/chapter-timeouts-retries`
- Στοιχεία πρωτοτύπου που μεταφέρθηκαν: 11 διαγράμματα (1 ανά βήμα), 2 πάνελ, 11 callouts, 9 λίστες «τι άλλαξε», 5 στόχοι, μετρικές όλων των βημάτων.
- Συμπληρωματικό υλικό: επισκόπηση ✓, εμβάθυνση ✓ (1 νέα/συγκριτικά διαγράμματα), να θυμάσαι ✓, 3 ερωτήσεις συνέντευξης, 3 ασκήσεις, cheat card ✓.

| # | Βήμα πρωτοτύπου (EN) | Τίτλος στο βιβλίο (EL) | Είδος | HTML | Διάγραμμα |
|---|---|---|---|---|---|
| 1 | One slow service takes down another | Μια αργή υπηρεσία ρίχνει μια άλλη | Πρόβλημα | `#/chapter-timeouts-retries/timeouts-retries-s1` | ✓ |
| 2 | Set a timeout, have a fallback | Βάλε timeout, έχε fallback | Λύση | `#/chapter-timeouts-retries/timeouts-retries-s2` | ✓ |
| 3 | Retry the blips | Ξαναπροσπάθησε στα «σκαμπανεβάσματα» | Τεχνική | `#/chapter-timeouts-retries/timeouts-retries-s3` | ✓ |
| 4 | Retries become a storm | Τα retries γίνονται καταιγίδα | Πρόβλημα | `#/chapter-timeouts-retries/timeouts-retries-s4` | ✓ |
| 5 | Back off, with jitter | Κάνε πίσω, με jitter | Λύση | `#/chapter-timeouts-retries/timeouts-retries-s5` | ✓ |
| 6 | Circuit breaker: stop calling for a while | Circuit breaker: σταμάτα να καλείς για λίγο | Τεχνική | `#/chapter-timeouts-retries/timeouts-retries-s6` | ✓ |
| 7 | Half-open, then closed | Half-open, μετά closed | Λύση | `#/chapter-timeouts-retries/timeouts-retries-s7` | ✓ |
| 8 | Retries must not charge twice | Τα retries δεν πρέπει να χρεώνουν δύο φορές | Τεχνική | `#/chapter-timeouts-retries/timeouts-retries-s8` | ✓ |
| 9 | Pass the deadline along | Μετέφερε την προθεσμία | Τεχνική | `#/chapter-timeouts-retries/timeouts-retries-s9` | ✓ |
| 10 | Bulkheads: separate pools | Bulkheads: ξεχωριστά pools | Τεχνική | `#/chapter-timeouts-retries/timeouts-retries-s10` | ✓ |
| 11 | Recap | Ανακεφαλαίωση | Ανακεφαλαίωση | `#/chapter-timeouts-retries/timeouts-retries-s11` | ✓ |

#### 27. Observability — ✓ πηγή και βήματα

- Πρωτότυπο: [https://designed-to-scale.vercel.app/#/observability/1](https://designed-to-scale.vercel.app/#/observability/1)
- Κεφάλαιο 27 «Να ξέρεις τι συμβαίνει μέσα στο σύστημά σου» · HTML `#/chapter-observability`
- Στοιχεία πρωτοτύπου που μεταφέρθηκαν: 9 διαγράμματα (1 ανά βήμα), 7 πάνελ, 9 callouts, 7 λίστες «τι άλλαξε», 5 στόχοι, μετρικές όλων των βημάτων.
- Συμπληρωματικό υλικό: επισκόπηση ✓, εμβάθυνση ✓ (1 νέα/συγκριτικά διαγράμματα), να θυμάσαι ✓, 3 ερωτήσεις συνέντευξης, 3 ασκήσεις, cheat card ✓.

| # | Βήμα πρωτοτύπου (EN) | Τίτλος στο βιβλίο (EL) | Είδος | HTML | Διάγραμμα |
|---|---|---|---|---|---|
| 1 | “Checkout is slow.” Where? | «Το checkout είναι αργό». Πού; | Πρόβλημα | `#/chapter-observability/observability-s1` | ✓ |
| 2 | Metrics: numbers over time | Metrics: αριθμοί στον χρόνο | Τεχνική | `#/chapter-observability/observability-s2` | ✓ |
| 3 | Alert on what users feel | Ειδοποίησε για ό,τι νιώθουν οι χρήστες | Τεχνική | `#/chapter-observability/observability-s3` | ✓ |
| 4 | Logs: the story, line by line | Logs: η ιστορία, γραμμή-γραμμή | Τεχνική | `#/chapter-observability/observability-s4` | ✓ |
| 5 | Traces: follow one request everywhere | Traces: ακολούθησε ένα request παντού | Λύση | `#/chapter-observability/observability-s5` | ✓ |
| 6 | Fix it, then prove it | Διόρθωσέ το, μετά απόδειξέ το | Λύση | `#/chapter-observability/observability-s6` | ✓ |
| 7 | Case: 3 a.m. — errors spike | Περίπτωση: 3 τα ξημερώματα — τα σφάλματα εκτινάσσονται | Πρόβλημα | `#/chapter-observability/observability-s7` | ✓ |
| 8 | Learn from it: the post-mortem | Μάθε από αυτό: το post-mortem | Διαπίστωση | `#/chapter-observability/observability-s8` | ✓ |
| 9 | Recap | Ανακεφαλαίωση | Ανακεφαλαίωση | `#/chapter-observability/observability-s9` | ✓ |

### Ενότητα 06 · Architecture → Μέρος 6 · Αρχιτεκτονική

#### 28. Monolith vs Microservices — ✓ πηγή και βήματα

- Πρωτότυπο: [https://designed-to-scale.vercel.app/#/microservices/1](https://designed-to-scale.vercel.app/#/microservices/1)
- Κεφάλαιο 28 «Μία εφαρμογή ή πολλές μικρές υπηρεσίες;» · HTML `#/chapter-microservices`
- Στοιχεία πρωτοτύπου που μεταφέρθηκαν: 12 διαγράμματα (1 ανά βήμα), 1 πάνελ, 12 callouts, 9 λίστες «τι άλλαξε», 6 στόχοι, μετρικές όλων των βημάτων.
- Συμπληρωματικό υλικό: επισκόπηση ✓, εμβάθυνση ✓ (2 νέα/συγκριτικά διαγράμματα), να θυμάσαι ✓, 3 ερωτήσεις συνέντευξης, 3 ασκήσεις, cheat card ✓.

| # | Βήμα πρωτοτύπου (EN) | Τίτλος στο βιβλίο (EL) | Είδος | HTML | Διάγραμμα |
|---|---|---|---|---|---|
| 1 | One app, one deploy | Μία εφαρμογή, ένα deploy | Προετοιμασία | `#/chapter-microservices/microservices-s1` | ✓ |
| 2 | Fifty engineers, one codebase | Πενήντα μηχανικοί, ένα codebase | Πρόβλημα | `#/chapter-microservices/microservices-s2` | ✓ |
| 3 | Split by business capability | Χώρισε ανά επιχειρησιακή δυνατότητα | Λύση | `#/chapter-microservices/microservices-s3` | ✓ |
| 4 | Each service owns its data | Κάθε υπηρεσία κατέχει τα δεδομένα της | Τεχνική | `#/chapter-microservices/microservices-s4` | ✓ |
| 5 | The network is in the middle now | Το δίκτυο είναι πλέον στη μέση | Πρόβλημα | `#/chapter-microservices/microservices-s5` | ✓ |
| 6 | Case: the distributed monolith | Περίπτωση: ο distributed monolith | Πρόβλημα | `#/chapter-microservices/microservices-s6` | ✓ |
| 7 | Case: the order-history page | Περίπτωση: η σελίδα ιστορικού παραγγελιών | Πρόβλημα | `#/chapter-microservices/microservices-s7` | ✓ |
| 8 | Keep a local read copy | Κράτα ένα τοπικό αντίγραφο ανάγνωσης | Λύση | `#/chapter-microservices/microservices-s8` | ✓ |
| 9 | Case: an API change breaks a neighbour | Περίπτωση: μια αλλαγή API σπάει έναν γείτονα | Τεχνική | `#/chapter-microservices/microservices-s9` | ✓ |
| 10 | Which one should you pick? | Ποιο να διαλέξεις; | Διαπίστωση | `#/chapter-microservices/microservices-s10` | ✓ |
| 11 | Migrating: the strangler fig | Μετάβαση: το strangler fig | Τεχνική | `#/chapter-microservices/microservices-s11` | ✓ |
| 12 | Recap | Ανακεφαλαίωση | Ανακεφαλαίωση | `#/chapter-microservices/microservices-s12` | ✓ |

#### 29. Service Discovery & Gateways — ✓ πηγή και βήματα

- Πρωτότυπο: [https://designed-to-scale.vercel.app/#/service-discovery/1](https://designed-to-scale.vercel.app/#/service-discovery/1)
- Κεφάλαιο 29 «Πώς βρίσκουν οι υπηρεσίες η μία την άλλη» · HTML `#/chapter-service-discovery`
- Στοιχεία πρωτοτύπου που μεταφέρθηκαν: 13 διαγράμματα (1 ανά βήμα), 1 πάνελ, 13 callouts, 10 λίστες «τι άλλαξε», 6 στόχοι, μετρικές όλων των βημάτων.
- Συμπληρωματικό υλικό: επισκόπηση ✓, εμβάθυνση ✓ (1 νέα/συγκριτικά διαγράμματα), να θυμάσαι ✓, 3 ερωτήσεις συνέντευξης, 3 ασκήσεις, cheat card ✓.

| # | Βήμα πρωτοτύπου (EN) | Τίτλος στο βιβλίο (EL) | Είδος | HTML | Διάγραμμα |
|---|---|---|---|---|---|
| 1 | Orders calls Payments | Το Orders καλεί το Payments | Προετοιμασία | `#/chapter-service-discovery/service-discovery-s1` | ✓ |
| 2 | Instances come and go | Τα instances έρχονται και φεύγουν | Πρόβλημα | `#/chapter-service-discovery/service-discovery-s2` | ✓ |
| 3 | A service registry | Ένα service registry | Λύση | `#/chapter-service-discovery/service-discovery-s3` | ✓ |
| 4 | Instances join and leave by themselves | Τα instances μπαίνουν και φεύγουν μόνα τους | Διαπίστωση | `#/chapter-service-discovery/service-discovery-s4` | ✓ |
| 5 | Client-side or server-side? | Client-side ή server-side; | Τεχνική | `#/chapter-service-discovery/service-discovery-s5` | ✓ |
| 6 | Discovery through DNS | Discovery μέσω DNS | Τεχνική | `#/chapter-service-discovery/service-discovery-s6` | ✓ |
| 7 | Case: traffic before it’s ready | Περίπτωση: κίνηση πριν είναι έτοιμο | Πρόβλημα | `#/chapter-service-discovery/service-discovery-s7` | ✓ |
| 8 | Readiness, slow start and draining | Readiness, slow start και draining | Λύση | `#/chapter-service-discovery/service-discovery-s8` | ✓ |
| 9 | What if the registry goes down? | Κι αν πέσει το registry; | Διαπίστωση | `#/chapter-service-discovery/service-discovery-s9` | ✓ |
| 10 | Every team rebuilds the same plumbing | Κάθε ομάδα ξαναχτίζει την ίδια «υδραυλική» | Πρόβλημα | `#/chapter-service-discovery/service-discovery-s10` | ✓ |
| 11 | A service mesh: sidecars do it | Ένα service mesh: το κάνουν οι sidecars | Λύση | `#/chapter-service-discovery/service-discovery-s11` | ✓ |
| 12 | At the edge: an API gateway | Στην άκρη: ένα API gateway | Τεχνική | `#/chapter-service-discovery/service-discovery-s12` | ✓ |
| 13 | Recap | Ανακεφαλαίωση | Ανακεφαλαίωση | `#/chapter-service-discovery/service-discovery-s13` | ✓ |

#### 30. Sagas & Distributed Transactions — ✓ πηγή και βήματα

- Πρωτότυπο: [https://designed-to-scale.vercel.app/#/sagas/1](https://designed-to-scale.vercel.app/#/sagas/1)
- Κεφάλαιο 30 «Συνέπεια όταν μία ενέργεια απλώνεται σε πολλές υπηρεσίες» · HTML `#/chapter-sagas`
- Στοιχεία πρωτοτύπου που μεταφέρθηκαν: 11 διαγράμματα (1 ανά βήμα), 2 πάνελ, 11 callouts, 9 λίστες «τι άλλαξε», 5 στόχοι, μετρικές όλων των βημάτων.
- Συμπληρωματικό υλικό: επισκόπηση ✓, εμβάθυνση ✓ (1 νέα/συγκριτικά διαγράμματα), να θυμάσαι ✓, 3 ερωτήσεις συνέντευξης, 3 ασκήσεις, cheat card ✓.

| # | Βήμα πρωτοτύπου (EN) | Τίτλος στο βιβλίο (EL) | Είδος | HTML | Διάγραμμα |
|---|---|---|---|---|---|
| 1 | One trip, three databases | Ένα ταξίδι, τρεις βάσεις | Πρόβλημα | `#/chapter-sagas/sagas-s1` | ✓ |
| 2 | Two-phase commit | Two-phase commit | Τεχνική | `#/chapter-sagas/sagas-s2` | ✓ |
| 3 | When the coordinator dies | Όταν πεθαίνει ο coordinator | Πρόβλημα | `#/chapter-sagas/sagas-s3` | ✓ |
| 4 | A saga: commit step by step, undo on failure | Μια saga: commit βήμα-βήμα, αναίρεση σε αποτυχία | Λύση | `#/chapter-sagas/sagas-s4` | ✓ |
| 5 | Orchestration: one service runs the saga | Orchestration: μία υπηρεσία «τρέχει» τη saga | Τεχνική | `#/chapter-sagas/sagas-s5` | ✓ |
| 6 | Choreography: services react to events | Choreography: οι υπηρεσίες αντιδρούν σε events | Τεχνική | `#/chapter-sagas/sagas-s6` | ✓ |
| 7 | The catch: no isolation | Η παγίδα: καμία απομόνωση | Trade-off | `#/chapter-sagas/sagas-s7` | ✓ |
| 8 | Case: crash and resume | Περίπτωση: κατάρρευση και συνέχεια | Διαπίστωση | `#/chapter-sagas/sagas-s8` | ✓ |
| 9 | Case: the undo itself fails | Περίπτωση: αποτυγχάνει η ίδια η αναίρεση | Πρόβλημα | `#/chapter-sagas/sagas-s9` | ✓ |
| 10 | Case: a timeout means “unknown” | Περίπτωση: ένα timeout σημαίνει «άγνωστο» | Τεχνική | `#/chapter-sagas/sagas-s10` | ✓ |
| 11 | Recap | Ανακεφαλαίωση | Ανακεφαλαίωση | `#/chapter-sagas/sagas-s11` | ✓ |

#### 31. Batch & Stream Processing — ✓ πηγή και βήματα

- Πρωτότυπο: [https://designed-to-scale.vercel.app/#/batch-stream/1](https://designed-to-scale.vercel.app/#/batch-stream/1)
- Κεφάλαιο 31 «Τεράστιοι όγκοι δεδομένων, τη νύχτα ή τη στιγμή που συμβαίνουν» · HTML `#/chapter-batch-stream`
- Στοιχεία πρωτοτύπου που μεταφέρθηκαν: 14 διαγράμματα (1 ανά βήμα), 5 πάνελ, 14 callouts, 12 λίστες «τι άλλαξε», 6 στόχοι, μετρικές όλων των βημάτων.
- Συμπληρωματικό υλικό: επισκόπηση ✓, εμβάθυνση ✓ (1 νέα/συγκριτικά διαγράμματα), να θυμάσαι ✓, 3 ερωτήσεις συνέντευξης, 3 ασκήσεις, cheat card ✓.

| # | Βήμα πρωτοτύπου (EN) | Τίτλος στο βιβλίο (EL) | Είδος | HTML | Διάγραμμα |
|---|---|---|---|---|---|
| 1 | Analytics on the production database | Analytics πάνω στη βάση παραγωγής | Πρόβλημα | `#/chapter-batch-stream/batch-stream-s1` | ✓ |
| 2 | Batch: collect now, compute later | Batch: μάζεψε τώρα, υπολόγισε αργότερα | Λύση | `#/chapter-batch-stream/batch-stream-s2` | ✓ |
| 3 | Split the work: map, shuffle, reduce | Μοίρασε τη δουλειά: map, shuffle, reduce | Τεχνική | `#/chapter-batch-stream/batch-stream-s3` | ✓ |
| 4 | Case: one video, one exhausted reducer | Περίπτωση: ένα video, ένας εξαντλημένος reducer | Πρόβλημα | `#/chapter-batch-stream/batch-stream-s4` | ✓ |
| 5 | Combine early, split hot keys | Συνδύασε νωρίς, σπάσε τα hot keys | Λύση | `#/chapter-batch-stream/batch-stream-s5` | ✓ |
| 6 | A day late is too late | Μία μέρα αργά είναι πολύ αργά | Πρόβλημα | `#/chapter-batch-stream/batch-stream-s6` | ✓ |
| 7 | Stream processing: compute as events arrive | Stream processing: υπολόγισε καθώς φτάνουν τα events | Λύση | `#/chapter-batch-stream/batch-stream-s7` | ✓ |
| 8 | Counting in windows | Μετρώντας σε windows | Τεχνική | `#/chapter-batch-stream/batch-stream-s8` | ✓ |
| 9 | Case: late and duplicate events | Περίπτωση: καθυστερημένα και διπλά events | Πρόβλημα | `#/chapter-batch-stream/batch-stream-s9` | ✓ |
| 10 | Case: the processor falls behind | Περίπτωση: ο processor μένει πίσω | Πρόβλημα | `#/chapter-batch-stream/batch-stream-s10` | ✓ |
| 11 | Scale out across partitions | Κλιμάκωσε σε partitions | Λύση | `#/chapter-batch-stream/batch-stream-s11` | ✓ |
| 12 | Case: counting unique viewers | Περίπτωση: μετρώντας μοναδικούς θεατές | Τεχνική | `#/chapter-batch-stream/batch-stream-s12` | ✓ |
| 13 | Batch and stream, together | Batch και stream, μαζί | Διαπίστωση | `#/chapter-batch-stream/batch-stream-s13` | ✓ |
| 14 | Recap | Ανακεφαλαίωση | Ανακεφαλαίωση | `#/chapter-batch-stream/batch-stream-s14` | ✓ |

### Ενότητα 07 · Security → Μέρος 7 · Ασφάλεια

#### 32. Authentication — ✓ πηγή και βήματα

- Πρωτότυπο: [https://designed-to-scale.vercel.app/#/authentication/1](https://designed-to-scale.vercel.app/#/authentication/1)
- Κεφάλαιο 32 «Ποιος είσαι; — να το αποδείξεις με ασφάλεια» · HTML `#/chapter-authentication`
- Στοιχεία πρωτοτύπου που μεταφέρθηκαν: 12 διαγράμματα (1 ανά βήμα), 2 πάνελ, 12 callouts, 10 λίστες «τι άλλαξε», 5 στόχοι, μετρικές όλων των βημάτων.
- Συμπληρωματικό υλικό: επισκόπηση ✓, εμβάθυνση ✓ (1 νέα/συγκριτικά διαγράμματα), να θυμάσαι ✓, 3 ερωτήσεις συνέντευξης, 3 ασκήσεις, cheat card ✓.

| # | Βήμα πρωτοτύπου (EN) | Τίτλος στο βιβλίο (EL) | Είδος | HTML | Διάγραμμα |
|---|---|---|---|---|---|
| 1 | A table full of passwords | Ένας πίνακας γεμάτος κωδικούς | Πρόβλημα | `#/chapter-authentication/authentication-s1` | ✓ |
| 2 | Store a slow, salted hash | Αποθήκευσε ένα αργό, salted hash | Λύση | `#/chapter-authentication/authentication-s2` | ✓ |
| 3 | After login: a session | Μετά το login: ένα session | Τεχνική | `#/chapter-authentication/authentication-s3` | ✓ |
| 4 | Case: the forgotten-password flow | Περίπτωση: η ροή «ξέχασα τον κωδικό» | Τεχνική | `#/chapter-authentication/authentication-s4` | ✓ |
| 5 | Credential stuffing | Credential stuffing | Πρόβλημα | `#/chapter-authentication/authentication-s5` | ✓ |
| 6 | Make guessing expensive | Κάνε τις μαντεψιές ακριβές | Λύση | `#/chapter-authentication/authentication-s6` | ✓ |
| 7 | A second factor | Ένας δεύτερος παράγοντας | Λύση | `#/chapter-authentication/authentication-s7` | ✓ |
| 8 | Case: a perfect fake login page | Περίπτωση: μια τέλεια ψεύτικη σελίδα login | Πρόβλημα | `#/chapter-authentication/authentication-s8` | ✓ |
| 9 | Passkeys: nothing to type, nothing to steal | Passkeys: τίποτα να πληκτρολογήσεις, τίποτα να κλαπεί | Λύση | `#/chapter-authentication/authentication-s9` | ✓ |
| 10 | Or let an identity provider do it | Ή άσε έναν identity provider να το κάνει | Τεχνική | `#/chapter-authentication/authentication-s10` | ✓ |
| 11 | Case: a stolen token | Περίπτωση: ένα κλεμμένο token | Πρόβλημα | `#/chapter-authentication/authentication-s11` | ✓ |
| 12 | Recap | Ανακεφαλαίωση | Ανακεφαλαίωση | `#/chapter-authentication/authentication-s12` | ✓ |

#### 33. Authorization — ✓ πηγή και βήματα

- Πρωτότυπο: [https://designed-to-scale.vercel.app/#/authorization/1](https://designed-to-scale.vercel.app/#/authorization/1)
- Κεφάλαιο 33 «Τι επιτρέπεται να κάνει κάποιος» · HTML `#/chapter-authorization`
- Στοιχεία πρωτοτύπου που μεταφέρθηκαν: 13 διαγράμματα (1 ανά βήμα), 5 πάνελ, 13 callouts, 11 λίστες «τι άλλαξε», 6 στόχοι, μετρικές όλων των βημάτων.
- Συμπληρωματικό υλικό: επισκόπηση ✓, εμβάθυνση ✓ (1 νέα/συγκριτικά διαγράμματα), να θυμάσαι ✓, 3 ερωτήσεις συνέντευξης, 3 ασκήσεις, cheat card ✓.

| # | Βήμα πρωτοτύπου (EN) | Τίτλος στο βιβλίο (EL) | Είδος | HTML | Διάγραμμα |
|---|---|---|---|---|---|
| 1 | Logged in is not the same as allowed | Συνδεδεμένος δεν σημαίνει εξουσιοδοτημένος | Πρόβλημα | `#/chapter-authorization/authorization-s1` | ✓ |
| 2 | Check ownership on every request | Έλεγχε την ιδιοκτησία σε κάθε request | Λύση | `#/chapter-authorization/authorization-s2` | ✓ |
| 3 | Case: “role”: “admin” | Περίπτωση: «role»: «admin» | Πρόβλημα | `#/chapter-authorization/authorization-s3` | ✓ |
| 4 | Let the database enforce tenants too | Άσε και τη βάση να επιβάλλει τους tenants | Τεχνική | `#/chapter-authorization/authorization-s4` | ✓ |
| 5 | Roles: what each kind of user may do | Ρόλοι: τι μπορεί να κάνει κάθε είδος χρήστη | Τεχνική | `#/chapter-authorization/authorization-s5` | ✓ |
| 6 | Relationships: sharing and teams | Σχέσεις: κοινή χρήση και ομάδες | Τεχνική | `#/chapter-authorization/authorization-s6` | ✓ |
| 7 | Decide in one place | Αποφάσισε σε ένα σημείο | Τεχνική | `#/chapter-authorization/authorization-s7` | ✓ |
| 8 | Case: a service with keys to everything | Περίπτωση: μια υπηρεσία με κλειδιά για τα πάντα | Πρόβλημα | `#/chapter-authorization/authorization-s8` | ✓ |
| 9 | Least privilege | Least privilege | Λύση | `#/chapter-authorization/authorization-s9` | ✓ |
| 10 | Case: the confused deputy | Περίπτωση: ο confused deputy | Πρόβλημα | `#/chapter-authorization/authorization-s10` | ✓ |
| 11 | Act as the user, not as yourself | Ενήργησε ως ο χρήστης, όχι ως ο εαυτός σου | Λύση | `#/chapter-authorization/authorization-s11` | ✓ |
| 12 | Audit logs: who saw what | Audit logs: ποιος είδε τι | Τεχνική | `#/chapter-authorization/authorization-s12` | ✓ |
| 13 | Recap | Ανακεφαλαίωση | Ανακεφαλαίωση | `#/chapter-authorization/authorization-s13` | ✓ |

#### 34. Encryption & Secrets — ✓ πηγή και βήματα

- Πρωτότυπο: [https://designed-to-scale.vercel.app/#/encryption/1](https://designed-to-scale.vercel.app/#/encryption/1)
- Κεφάλαιο 34 «Δεδομένα στο δίκτυο, στον δίσκο — και τα ίδια τα κλειδιά» · HTML `#/chapter-encryption`
- Στοιχεία πρωτοτύπου που μεταφέρθηκαν: 12 διαγράμματα (1 ανά βήμα), 4 πάνελ, 12 callouts, 10 λίστες «τι άλλαξε», 5 στόχοι, μετρικές όλων των βημάτων.
- Συμπληρωματικό υλικό: επισκόπηση ✓, εμβάθυνση ✓ (1 νέα/συγκριτικά διαγράμματα), να θυμάσαι ✓, 3 ερωτήσεις συνέντευξης, 3 ασκήσεις, cheat card ✓.

| # | Βήμα πρωτοτύπου (EN) | Τίτλος στο βιβλίο (EL) | Είδος | HTML | Διάγραμμα |
|---|---|---|---|---|---|
| 1 | Plain HTTP on café Wi-Fi | Απλό HTTP στο Wi-Fi ενός καφέ | Πρόβλημα | `#/chapter-encryption/encryption-s1` | ✓ |
| 2 | TLS: encrypt the wire | TLS: κρυπτογράφησε τη «γραμμή» | Λύση | `#/chapter-encryption/encryption-s2` | ✓ |
| 3 | Case: the certificate expired at 3 a.m. | Περίπτωση: το πιστοποιητικό έληξε στις 3 τα ξημερώματα | Πρόβλημα | `#/chapter-encryption/encryption-s3` | ✓ |
| 4 | Encrypt inside the data center too | Κρυπτογράφησε και μέσα στο data center | Τεχνική | `#/chapter-encryption/encryption-s4` | ✓ |
| 5 | The stolen backup | Το κλεμμένο backup | Πρόβλημα | `#/chapter-encryption/encryption-s5` | ✓ |
| 6 | Encrypt at rest, keep keys elsewhere | Κρυπτογράφησε at rest, κράτα τα κλειδιά αλλού | Λύση | `#/chapter-encryption/encryption-s6` | ✓ |
| 7 | Rotating keys without re-encrypting everything | Περιστροφή κλειδιών χωρίς επανακρυπτογράφηση των πάντων | Τεχνική | `#/chapter-encryption/encryption-s7` | ✓ |
| 8 | Case: a secret in the code | Περίπτωση: ένα μυστικό μέσα στον κώδικα | Πρόβλημα | `#/chapter-encryption/encryption-s8` | ✓ |
| 9 | A secrets manager | Ένας secrets manager | Λύση | `#/chapter-encryption/encryption-s9` | ✓ |
| 10 | Case: card numbers — tokenize them | Περίπτωση: αριθμοί καρτών — κάνε τους token | Τεχνική | `#/chapter-encryption/encryption-s10` | ✓ |
| 11 | End-to-end: even the server can’t read it | End-to-end: ούτε ο server δεν μπορεί να τα διαβάσει | Τεχνική | `#/chapter-encryption/encryption-s11` | ✓ |
| 12 | Recap | Ανακεφαλαίωση | Ανακεφαλαίωση | `#/chapter-encryption/encryption-s12` | ✓ |

### Ενότητα 08 · Shipping → Μέρος 8 · Παράδοση λογισμικού

#### 35. Testing — ✓ πηγή και βήματα

- Πρωτότυπο: [https://designed-to-scale.vercel.app/#/testing/1](https://designed-to-scale.vercel.app/#/testing/1)
- Κεφάλαιο 35 «Πώς ξέρεις ότι μια αλλαγή είναι ασφαλής» · HTML `#/chapter-testing`
- Στοιχεία πρωτοτύπου που μεταφέρθηκαν: 11 διαγράμματα (1 ανά βήμα), 3 πάνελ, 11 callouts, 8 λίστες «τι άλλαξε», 4 στόχοι, μετρικές όλων των βημάτων.
- Συμπληρωματικό υλικό: επισκόπηση ✓, εμβάθυνση ✓ (1 νέα/συγκριτικά διαγράμματα), να θυμάσαι ✓, 3 ερωτήσεις συνέντευξης, 3 ασκήσεις, cheat card ✓.

| # | Βήμα πρωτοτύπου (EN) | Τίτλος στο βιβλίο (EL) | Είδος | HTML | Διάγραμμα |
|---|---|---|---|---|---|
| 1 | Is this change safe? | Είναι ασφαλής αυτή η αλλαγή; | Προετοιμασία | `#/chapter-testing/testing-s1` | ✓ |
| 2 | Clicking around misses things | Τα «κλικαρίσματα» χάνουν πράγματα | Πρόβλημα | `#/chapter-testing/testing-s2` | ✓ |
| 3 | Unit tests: one piece, in isolation | Unit tests: ένα κομμάτι, μεμονωμένα | Λύση | `#/chapter-testing/testing-s3` | ✓ |
| 4 | Test doubles stand in for the rest | Τα test doubles «παίζουν» τους υπόλοιπους | Τεχνική | `#/chapter-testing/testing-s4` | ✓ |
| 5 | Integration tests: the real neighbours | Integration tests: οι πραγματικοί γείτονες | Λύση | `#/chapter-testing/testing-s5` | ✓ |
| 6 | Contract tests: between teams | Contract tests: ανάμεσα σε ομάδες | Τεχνική | `#/chapter-testing/testing-s6` | ✓ |
| 7 | End-to-end tests: the whole journey | End-to-end tests: ολόκληρη η διαδρομή | Λύση | `#/chapter-testing/testing-s7` | ✓ |
| 8 | The test pyramid | Η πυραμίδα των tests | Διαπίστωση | `#/chapter-testing/testing-s8` | ✓ |
| 9 | Case: the flaky test | Περίπτωση: το flaky test | Πρόβλημα | `#/chapter-testing/testing-s9` | ✓ |
| 10 | Testing for load and for failure | Testing για φορτίο και για αποτυχίες | Τεχνική | `#/chapter-testing/testing-s10` | ✓ |
| 11 | Recap | Ανακεφαλαίωση | Ανακεφαλαίωση | `#/chapter-testing/testing-s11` | ✓ |

#### 36. CI/CD & Deployments — ✓ πηγή και βήματα

- Πρωτότυπο: [https://designed-to-scale.vercel.app/#/cicd/1](https://designed-to-scale.vercel.app/#/cicd/1)
- Κεφάλαιο 36 «Από το commit στην παραγωγή, με ασφάλεια» · HTML `#/chapter-cicd`
- Στοιχεία πρωτοτύπου που μεταφέρθηκαν: 11 διαγράμματα (1 ανά βήμα), 2 πάνελ, 11 callouts, 8 λίστες «τι άλλαξε», 5 στόχοι, μετρικές όλων των βημάτων.
- Συμπληρωματικό υλικό: επισκόπηση ✓, εμβάθυνση ✓ (1 νέα/συγκριτικά διαγράμματα), να θυμάσαι ✓, 3 ερωτήσεις συνέντευξης, 3 ασκήσεις, cheat card ✓.

| # | Βήμα πρωτοτύπου (EN) | Τίτλος στο βιβλίο (EL) | Είδος | HTML | Διάγραμμα |
|---|---|---|---|---|---|
| 1 | Shipping by hand | Παράδοση με το χέρι | Προετοιμασία | `#/chapter-cicd/cicd-s1` | ✓ |
| 2 | “It works on my machine” | «Στο δικό μου μηχάνημα δουλεύει» | Πρόβλημα | `#/chapter-cicd/cicd-s2` | ✓ |
| 3 | Continuous integration | Continuous integration | Λύση | `#/chapter-cicd/cicd-s3` | ✓ |
| 4 | Build once, promote the same artifact | Build μία φορά, «προβίβασε» το ίδιο artifact | Τεχνική | `#/chapter-cicd/cicd-s4` | ✓ |
| 5 | Continuous delivery | Continuous delivery | Λύση | `#/chapter-cicd/cicd-s5` | ✓ |
| 6 | Blue-green: switch, don’t replace | Blue-green: γύρνα, μην αντικαθιστάς | Τεχνική | `#/chapter-cicd/cicd-s6` | ✓ |
| 7 | Canary: try it on a few users first | Canary: δοκίμασέ το πρώτα σε λίγους χρήστες | Τεχνική | `#/chapter-cicd/cicd-s7` | ✓ |
| 8 | Case: the migration that breaks the old version | Περίπτωση: το migration που σπάει την παλιά έκδοση | Πρόβλημα | `#/chapter-cicd/cicd-s8` | ✓ |
| 9 | Feature flags: deploy is not release | Feature flags: deploy δεν σημαίνει release | Τεχνική | `#/chapter-cicd/cicd-s9` | ✓ |
| 10 | Measure the delivery itself | Μέτρα την ίδια την παράδοση | Διαπίστωση | `#/chapter-cicd/cicd-s10` | ✓ |
| 11 | Recap | Ανακεφαλαίωση | Ανακεφαλαίωση | `#/chapter-cicd/cicd-s11` | ✓ |

### Ενότητα 09 · Whole Systems → Μέρος 9 · Ολοκληρωμένα συστήματα

#### 37. HLD & LLD — ✓ πηγή και βήματα

- Πρωτότυπο: [https://designed-to-scale.vercel.app/#/hld-lld/1](https://designed-to-scale.vercel.app/#/hld-lld/1)
- Κεφάλαιο 37 «Ένα σύστημα, δύο επίπεδα ζουμ» · HTML `#/chapter-hld-lld`
- Στοιχεία πρωτοτύπου που μεταφέρθηκαν: 8 διαγράμματα (1 ανά βήμα), 5 πάνελ, 8 callouts, 6 λίστες «τι άλλαξε», 4 στόχοι, μετρικές όλων των βημάτων.
- Συμπληρωματικό υλικό: επισκόπηση ✓, εμβάθυνση ✓ (1 νέα/συγκριτικά διαγράμματα), να θυμάσαι ✓, 3 ερωτήσεις συνέντευξης, 3 ασκήσεις, cheat card ✓.

| # | Βήμα πρωτοτύπου (EN) | Τίτλος στο βιβλίο (EL) | Είδος | HTML | Διάγραμμα |
|---|---|---|---|---|---|
| 1 | One system, two zoom levels | Ένα σύστημα, δύο επίπεδα ζουμ | Προετοιμασία | `#/chapter-hld-lld/hld-lld-s1` | ✓ |
| 2 | High-level design: the map | High-level design: ο χάρτης | Τεχνική | `#/chapter-hld-lld/hld-lld-s2` | ✓ |
| 3 | HLD decisions are trade-offs | Οι αποφάσεις του HLD είναι trade-offs | Trade-off | `#/chapter-hld-lld/hld-lld-s3` | ✓ |
| 4 | Low-level design: inside one box | Low-level design: μέσα σε ένα κουτί | Λύση | `#/chapter-hld-lld/hld-lld-s4` | ✓ |
| 5 | LLD decisions: states, schemas, edge cases | Αποφάσεις LLD: καταστάσεις, schemas, edge cases | Τεχνική | `#/chapter-hld-lld/hld-lld-s5` | ✓ |
| 6 | Where they meet: contracts | Πού συναντώνται: τα contracts | Διαπίστωση | `#/chapter-hld-lld/hld-lld-s6` | ✓ |
| 7 | Case: designing at the wrong level | Περίπτωση: σχεδιασμός στο λάθος επίπεδο | Trade-off | `#/chapter-hld-lld/hld-lld-s7` | ✓ |
| 8 | Recap | Ανακεφαλαίωση | Ανακεφαλαίωση | `#/chapter-hld-lld/hld-lld-s8` | ✓ |

#### 38. Design a URL Shortener — ✓ πηγή και βήματα

- Πρωτότυπο: [https://designed-to-scale.vercel.app/#/design-url-shortener/1](https://designed-to-scale.vercel.app/#/design-url-shortener/1)
- Κεφάλαιο 38 «Μελέτη περίπτωσης: ένας σύντομος σύνδεσμος για κάθε URL» · HTML `#/chapter-design-url-shortener`
- Στοιχεία πρωτοτύπου που μεταφέρθηκαν: 12 διαγράμματα (1 ανά βήμα), 7 πάνελ, 12 callouts, 10 λίστες «τι άλλαξε», 5 στόχοι, μετρικές όλων των βημάτων.
- Συμπληρωματικό υλικό: επισκόπηση ✓, εμβάθυνση ✓ (1 νέα/συγκριτικά διαγράμματα), να θυμάσαι ✓, 3 ερωτήσεις συνέντευξης, 3 ασκήσεις, cheat card ✓.

| # | Βήμα πρωτοτύπου (EN) | Τίτλος στο βιβλίο (EL) | Είδος | HTML | Διάγραμμα |
|---|---|---|---|---|---|
| 1 | The brief: a link shortener | Η περιγραφή: ένας link shortener | Προετοιμασία | `#/chapter-design-url-shortener/design-url-shortener-s1` | ✓ |
| 2 | Put numbers on it | Βάλε αριθμούς | Προετοιμασία | `#/chapter-design-url-shortener/design-url-shortener-s2` | ✓ |
| 3 | The simplest thing that works | Το απλούστερο που δουλεύει | Λύση | `#/chapter-design-url-shortener/design-url-shortener-s3` | ✓ |
| 4 | Where do codes come from? Try a hash | Από πού έρχονται οι κωδικοί; Δοκίμασε ένα hash | Πρόβλημα | `#/chapter-design-url-shortener/design-url-shortener-s4` | ✓ |
| 5 | Count, then encode | Μέτρα, μετά κωδικοποίησε | Λύση | `#/chapter-design-url-shortener/design-url-shortener-s5` | ✓ |
| 6 | Case: codes you can count | Περίπτωση: κωδικοί που μπορείς να μετρήσεις | Πρόβλημα | `#/chapter-design-url-shortener/design-url-shortener-s6` | ✓ |
| 7 | Reads dominate: cache them | Οι αναγνώσεις κυριαρχούν: κάν' τες cache | Λύση | `#/chapter-design-url-shortener/design-url-shortener-s7` | ✓ |
| 8 | Which redirect: 301 or 302? | Ποια ανακατεύθυνση: 301 ή 302; | Trade-off | `#/chapter-design-url-shortener/design-url-shortener-s8` | ✓ |
| 9 | Three terabytes of keys: spread them out | Τρία terabytes κλειδιών: άπλωσέ τα | Λύση | `#/chapter-design-url-shortener/design-url-shortener-s9` | ✓ |
| 10 | Counting clicks without slowing them | Μέτρηση κλικ χωρίς να τα επιβραδύνεις | Τεχνική | `#/chapter-design-url-shortener/design-url-shortener-s10` | ✓ |
| 11 | Case: spammers love shorteners | Περίπτωση: οι spammers λατρεύουν τους shorteners | Πρόβλημα | `#/chapter-design-url-shortener/design-url-shortener-s11` | ✓ |
| 12 | The finished design | Ο ολοκληρωμένος σχεδιασμός | Ανακεφαλαίωση | `#/chapter-design-url-shortener/design-url-shortener-s12` | ✓ |

#### 39. Design a News Feed — ✓ πηγή και βήματα

- Πρωτότυπο: [https://designed-to-scale.vercel.app/#/design-news-feed/1](https://designed-to-scale.vercel.app/#/design-news-feed/1)
- Κεφάλαιο 39 «Μελέτη περίπτωσης: η αρχική σελίδα ενός κοινωνικού δικτύου» · HTML `#/chapter-design-news-feed`
- Στοιχεία πρωτοτύπου που μεταφέρθηκαν: 12 διαγράμματα (1 ανά βήμα), 4 πάνελ, 12 callouts, 10 λίστες «τι άλλαξε», 5 στόχοι, μετρικές όλων των βημάτων.
- Συμπληρωματικό υλικό: επισκόπηση ✓, εμβάθυνση ✓ (1 νέα/συγκριτικά διαγράμματα), να θυμάσαι ✓, 3 ερωτήσεις συνέντευξης, 3 ασκήσεις, cheat card ✓.

| # | Βήμα πρωτοτύπου (EN) | Τίτλος στο βιβλίο (EL) | Είδος | HTML | Διάγραμμα |
|---|---|---|---|---|---|
| 1 | The brief: a home feed | Η περιγραφή: ένα home feed | Προετοιμασία | `#/chapter-design-news-feed/design-news-feed-s1` | ✓ |
| 2 | Put numbers on it | Βάλε αριθμούς | Προετοιμασία | `#/chapter-design-news-feed/design-news-feed-s2` | ✓ |
| 3 | First draft: build the feed when it’s asked for | Πρώτο προσχέδιο: χτίσε το feed όταν ζητηθεί | Λύση | `#/chapter-design-news-feed/design-news-feed-s3` | ✓ |
| 4 | The work lands on the wrong side | Η δουλειά πέφτει στη λάθος πλευρά | Πρόβλημα | `#/chapter-design-news-feed/design-news-feed-s4` | ✓ |
| 5 | Flip it: deliver posts when they’re written | Αντέστρεψέ το: παράδωσε τις αναρτήσεις όταν γράφονται | Λύση | `#/chapter-design-news-feed/design-news-feed-s5` | ✓ |
| 6 | Store ids, not posts | Αποθήκευσε ids, όχι αναρτήσεις | Τεχνική | `#/chapter-design-news-feed/design-news-feed-s6` | ✓ |
| 7 | Case: fifty million followers | Περίπτωση: πενήντα εκατομμύρια followers | Πρόβλημα | `#/chapter-design-news-feed/design-news-feed-s7` | ✓ |
| 8 | Hybrid: push for most, pull for the famous | Υβριδικό: push για τους περισσότερους, pull για τους διάσημους | Λύση | `#/chapter-design-news-feed/design-news-feed-s8` | ✓ |
| 9 | Case: feeds nobody reads | Περίπτωση: feeds που δεν διαβάζει κανείς | Trade-off | `#/chapter-design-news-feed/design-news-feed-s9` | ✓ |
| 10 | Scrolling: cursors, not page numbers | Κύλιση: cursors, όχι αριθμοί σελίδων | Τεχνική | `#/chapter-design-news-feed/design-news-feed-s10` | ✓ |
| 11 | Case: the feed cache is wiped | Περίπτωση: η cache των feeds σβήνεται | Διαπίστωση | `#/chapter-design-news-feed/design-news-feed-s11` | ✓ |
| 12 | The finished design | Ο ολοκληρωμένος σχεδιασμός | Ανακεφαλαίωση | `#/chapter-design-news-feed/design-news-feed-s12` | ✓ |

#### 40. Design a Chat System — ✓ πηγή και βήματα

- Πρωτότυπο: [https://designed-to-scale.vercel.app/#/design-chat/1](https://designed-to-scale.vercel.app/#/design-chat/1)
- Κεφάλαιο 40 «Μελέτη περίπτωσης: ένα chat όπου κάθε μήνυμα φτάνει, με σειρά, μία φορά» · HTML `#/chapter-design-chat`
- Στοιχεία πρωτοτύπου που μεταφέρθηκαν: 12 διαγράμματα (1 ανά βήμα), 3 πάνελ, 12 callouts, 10 λίστες «τι άλλαξε», 5 στόχοι, μετρικές όλων των βημάτων.
- Συμπληρωματικό υλικό: επισκόπηση ✓, εμβάθυνση ✓ (1 νέα/συγκριτικά διαγράμματα), να θυμάσαι ✓, 3 ερωτήσεις συνέντευξης, 3 ασκήσεις, cheat card ✓.

| # | Βήμα πρωτοτύπου (EN) | Τίτλος στο βιβλίο (EL) | Είδος | HTML | Διάγραμμα |
|---|---|---|---|---|---|
| 1 | The brief: a chat app | Η περιγραφή: μια εφαρμογή chat | Προετοιμασία | `#/chapter-design-chat/design-chat-s1` | ✓ |
| 2 | Put numbers on it | Βάλε αριθμούς | Προετοιμασία | `#/chapter-design-chat/design-chat-s2` | ✓ |
| 3 | First draft: one server, two sockets | Πρώτο προσχέδιο: ένας server, δύο sockets | Λύση | `#/chapter-design-chat/design-chat-s3` | ✓ |
| 4 | A hundred servers: where is Bob? | Εκατό servers: πού είναι ο Bob; | Πρόβλημα | `#/chapter-design-chat/design-chat-s4` | ✓ |
| 5 | A registry of who is connected where | Ένα registry του ποιος είναι συνδεδεμένος πού | Λύση | `#/chapter-design-chat/design-chat-s5` | ✓ |
| 6 | Write it down before you pass it on | Γράψ' το πριν το προωθήσεις | Λύση | `#/chapter-design-chat/design-chat-s6` | ✓ |
| 7 | Case: Bob is in a tunnel | Περίπτωση: ο Bob είναι σε ένα τούνελ | Πρόβλημα | `#/chapter-design-chat/design-chat-s7` | ✓ |
| 8 | Case: sent twice, shown once | Περίπτωση: στάλθηκε δύο φορές, εμφανίζεται μία | Πρόβλημα | `#/chapter-design-chat/design-chat-s8` | ✓ |
| 9 | Group chats: store once, deliver to many | Ομαδικά chats: αποθήκευσε μία φορά, παράδωσε σε πολλούς | Τεχνική | `#/chapter-design-chat/design-chat-s9` | ✓ |
| 10 | “Online” and “typing…” play by other rules | Το «online» και το «πληκτρολογεί…» παίζουν με άλλους κανόνες | Trade-off | `#/chapter-design-chat/design-chat-s10` | ✓ |
| 11 | Case: a gateway dies | Περίπτωση: ένας gateway πεθαίνει | Πρόβλημα | `#/chapter-design-chat/design-chat-s11` | ✓ |
| 12 | The finished design | Ο ολοκληρωμένος σχεδιασμός | Ανακεφαλαίωση | `#/chapter-design-chat/design-chat-s12` | ✓ |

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
