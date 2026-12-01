---
id: interview-framework
title: Παράρτημα Β · System Design Interview Framework
figno: Β
---

Ξεκίνα με την εμπειρία που πρέπει να προσφέρει το σύστημα και με τις εγγυήσεις που οφείλει να κρατά. Για 45 λεπτά, μια αφετηρία είναι 7′ για απαιτήσεις, 5′ για εκτιμήσεις, 8′ για API και δεδομένα, 8′ για αρχιτεκτονική, 13′ για εμβάθυνση και 4′ για σύνοψη. Συμφώνησε με τον interviewer πού αξίζει περισσότερος χρόνος.

## Τα 15 βήματα {#interview-steps}

| Βήμα | Ερώτηση και αποτέλεσμα |
|---|---|
| 1. Requirements clarification | Ποιον εξυπηρετούμε; Ποιο είναι το βασικό use case; Συμφώνησε τα όρια και την κλίμακα. |
| 2. Functional requirements | Γράψε 2–4 ροές ως ενέργειες του χρήστη με αναμενόμενο αποτέλεσμα. |
| 3. Non-functional requirements | Δήλωσε availability SLO, στόχους latency, durability, freshness και ποιες ενέργειες απαιτούν ισχυρότερη consistency. |
| 4. Capacity estimation | Υπολόγισε μέση κίνηση, αιχμή, αποθήκευση, bandwidth και skew. Κράτησε τους αριθμούς που αλλάζουν σχεδιασμό. |
| 5. API design | Όρισε κύριες κλήσεις, payloads, σφάλματα, pagination και τη συμπεριφορά των retries. |
| 6. Data modeling | Γράψε οντότητες, κλειδιά, indexes, access patterns και invariants. Καθόρισε την πηγή αλήθειας. |
| 7. High-level architecture | Σχεδίασε κάθε κρίσιμη ροή από client έως αποθήκευση και πίσω. Δείξε sync και async όρια. |
| 8. Deep dive | Ακολούθησε μία δύσκολη ροή. Δείξε συναλλαγή, μηνύματα, σειρά γεγονότων και ορατές αστοχίες. |
| 9. Scaling | Κλιμάκωσε εκεί όπου υπάρχει όριο. Έλεγξε hot keys, partition skew, connections και backpressure. |
| 10. Reliability και failure handling | Δοκίμασε timeout πριν/μετά το commit, διπλή παράδοση, αστοχία κόμβου ή ζώνης και επαναφορά δεδομένων. |
| 11. Security | Όρισε ποιος προσπελαύνει ποιους πόρους, πού εφαρμόζεται authorization και πώς προστατεύονται credentials και δεδομένα. |
| 12. Observability | Μέτρησε διαθεσιμότητα, p99, saturation και lag. Διάλεξε σήματα που δείχνουν αν ο χρήστης πετυχαίνει τον στόχο του. |
| 13. Engineering trade-offs | Σύγκρινε δύο επιλογές για μια πραγματική απαίτηση. Δήλωσε το κόστος της επιλογής σου. |
| 14. Bottlenecks | Ονόμασε το πιθανότερο πρώτο όριο και το πείραμα που θα το επιβεβαιώσει. |
| 15. Τελική παρουσίαση | Ξαναπέρασε την κύρια ροή, τις εγγυήσεις, το βασικό trade-off και το επόμενο βήμα. |

## Walkthrough · Κράτηση θέσης σε εκδήλωση {#interview-walkthrough}

**Απαιτήσεις.** Ο πελάτης βλέπει θέσεις, κρατά μία θέση για 5 λεπτά και επιβεβαιώνει την κράτηση. Η πληρωμή είναι εκτός του παραδείγματος. Ο χάρτης μπορεί να υστερεί έως 5 s. Η επιβεβαίωση χρειάζεται οριστική απάντηση για τη συγκεκριμένη θέση. Εγγύηση: **το πολύ μία επιβεβαιωμένη κράτηση ανά θέση**. Συμφωνούμε p99 κάτω από 500 ms υπό το συμφωνημένο φορτίο και στόχο 99,9% για έγκυρα αιτήματα. Ένα σωστό `409 Conflict` μετρά ως λειτουργική απάντηση.

**Χωρητικότητα.** 200.000 DAU × 8 αναγνώσεις = 1,6M/ημέρα, περίπου 19/s κατά μέσο όρο. Η προπώληση μπορεί να φέρει 60.000 αναγνώσεις και 12.000 απόπειρες κράτησης σε ένα λεπτό. Σχεδίασε για ~1.000 reads/s και ~200 writes/s σε αυτό το παράθυρο, συν τις επιβεβαιώσεις. Ένα hot event συγκεντρώνει πολλά requests στο ίδιο σύνολο θέσεων. Για 100.000 επιβεβαιώσεις/ημέρα × 400 B × 30 ημέρες προκύπτουν 1,2 GB πριν από indexes, αντίγραφα και προσωρινά holds.

| API | Συμβόλαιο |
|---|---|
| `GET /events/{eventId}/seats` | Επιστρέφει τον χάρτη και τον χρόνο ενημέρωσής του. |
| `POST /events/{eventId}/holds` | Παίρνει `seatId` και `Idempotency-Key`. Επιστρέφει `holdId` και λήξη ή `409` αν η θέση είναι κατειλημμένη. |
| `POST /holds/{holdId}/confirmations` | Επιβεβαιώνει ενεργό hold του ίδιου χρήστη. Επιστρέφει την ίδια κράτηση σε επανάληψη του ίδιου αιτήματος. |

**Μοντέλο.** Στο PostgreSQL κράτησε μία γραμμή `seat(event_id, seat_id)`, με κατάσταση, κάτοχο, `hold_id` και `expires_at`. Πρόσθεσε unique constraint στο `reservation(event_id, seat_id)` και κράτα το αποτέλεσμα του idempotency key ανά χρήστη και operation με hash του payload. Η πρωτεύουσα βάση αποφασίζει την κράτηση.

```dg Η ανάγνωση χρησιμοποιεί Redis. Η κράτηση οριστικοποιείται στο PostgreSQL.
n user device -15,-7 "Client"
n api block:blue:server -5,-7 "Booking API"
n cache block:yellow:zap 7,-7 "Redis" sub="seat map"
n db db:purple -5,5 "PostgreSQL" sub="seats + outbox"
n wk block:green:cpu 7,5 "Worker" sub="outbox relay"
l user api heads=both
l api cache heads=both label="GET"
l api db kind=write label="hold / confirm"
l wk db label="poll"
l wk cache kind=msg label="invalidate"
```

**Deep dive.** Στο Spring Boot άνοιξε ένα `@Transactional` service method. Σειριοποίησε το ίδιο idempotency key με μοναδικό κλειδί. Κλείδωσε τη γραμμή της θέσης με `SELECT … FOR UPDATE` και έλεγξε κατάσταση, ιδιοκτήτη και λήξη αφού αποκτήσεις το lock, με κοινό ρολόι της βάσης που διαβάζεται τη στιγμή του ελέγχου. Ενημέρωσε θέση, αποθήκευσε αποτέλεσμα και πρόσθεσε outbox event στο ίδιο commit. Μια ληγμένη θέση μπορεί να επαναχρησιμοποιηθεί στην επόμενη απόπειρα, ακόμα και αν καθυστερεί ο worker καθαρισμού. Επιβεβαιώσεις για το προηγούμενο `hold_id` απορρίπτονται.

**Αστοχίες και κλίμακα.** Αν χαθεί η απάντηση μετά το commit, το retry με το ίδιο κλειδί παίρνει την καταγεγραμμένη απάντηση. Ο worker μπορεί να παραδώσει ξανά το outbox event. Η διαγραφή cache key είναι idempotent. Ένα σύντομο TTL βοηθά τη φρεσκάδα. Για όριο 5 s, έλεγξε επίσης την ηλικία του snapshot και ανανέωσε από τον primary όταν λήξει. Αν πέσει το Redis, προστάτεψε το PostgreSQL με περιορισμό concurrency. Σε απώλεια primary η επιβεβαίωση περιμένει ώσπου να αποκατασταθεί ένας μοναδικός write leader. Για προστασία επιβεβαιωμένων κρατήσεων σε failover, όρισε durability policy, synchronous replication όπου απαιτείται και fencing του παλιού primary.

**Security και observability.** Κάνε authorization για το συγκεκριμένο hold σε κάθε επιβεβαίωση. Χρησιμοποίησε rate limits ανά χρήστη και event, TLS και logs χωρίς προσωπικά δεδομένα ή διαπιστευτήρια. Μέτρησε p99, έγκυρα `409` χωριστά από υποδομικές αστοχίες, χρόνο αναμονής locks, καθυστέρηση outbox και απόκλιση του cache map.

**Trade-off και κλείσιμο.** Επιτρέπουμε προσωρινά παλιό χάρτη θέσεων για γρήγορες αναγνώσεις. Η ενημέρωση μιας θέσης γίνεται σειριακά στο PostgreSQL για να αποτρέπεται η διπλή κράτηση. Πρώτος ύποπτος σε προπώληση είναι το lock contention στις δημοφιλείς θέσεις. Το ελέγχουμε με ταυτόχρονες κρατήσεις της ίδιας θέσης, timeout μετά το commit και failover υπό φορτίο. Αν τα διαφορετικά events ξεπεράσουν τη χωρητικότητα μιας βάσης, επανεξετάζουμε partitioning ανά event. Οι ανταγωνιστικές εγγραφές στην ίδια θέση εξακολουθούν να περνούν από το ίδιο lock.

Δες [PostgreSQL, Explicit Locking](https://www.postgresql.org/docs/17/explicit-locking.html) και [Spring Framework, Declarative Transaction Management](https://docs.spring.io/spring-framework/reference/data-access/transaction/declarative.html).
