---
id: estimation-reference
title: Παράρτημα Α · Αριθμοί αναφοράς και Back-of-the-envelope Estimation
---

Δήλωσε τις υποθέσεις, κράτα τις μονάδες σε κάθε πράξη και σύνδεσε το αποτέλεσμα με μια απόφαση σχεδιασμού. Για τις βασικές έννοιες δες τα [Latency & Throughput](#ch-latency-throughput) και [Napkin Math](#ch-napkin-math).

## Μονάδες και σχέσεις {#estimation-units}

| Μέγεθος | Σχέση | Εφαρμογή |
|---|---|---|
| Χρόνος | 1 s = 1.000 ms = 1.000.000 μs = 10⁹ ns | 1 ημέρα = 86.400 s · 30 ημέρες = 2.592.000 s |
| Δεκαδικές μονάδες | 1 kB = 1.000 B · 1 MB = 10⁶ B · 1 GB = 10⁹ B · 1 TB = 10¹² B | Συνήθεις σε bandwidth και storage |
| Δυαδικές μονάδες | 1 KiB = 1.024 B · 1 MiB = 2²⁰ B · 1 GiB = 2³⁰ B · 1 TiB = 2⁴⁰ B | 1 TiB ≈ 1,10 TB |
| Bandwidth | 1 B = 8 bits · bit/s = 8 × B/s | 125 MB/s = 1 Gbit/s πριν από overhead |
| Little’s Law | Μέσες εργασίες εντός ορίου = throughput × μέσος χρόνος εντός του ίδιου ορίου | Σταθερή ροή 2.000 req/s × 0,040 s = 80 in-flight requests κατά μέσο όρο |

Το latency μετρά τον χρόνο ανά εργασία. Το throughput μετρά εργασίες που ολοκληρώθηκαν ανά μονάδα χρόνου. Η Little’s Law χρησιμοποιεί μέσους όρους σε σταθερό σύστημα. Για tail latency, δήλωσε p95 ή p99 και μέτρησε το end-to-end μονοπάτι υπό φόρτο.

## Κίνηση, αποθήκευση και χωρητικότητα {#estimation-capacity}

| Μέγεθος | Τύπος ή υπόθεση |
|---|---|
| DAU / MAU | Διακριτοί ενεργοί χρήστες σε ημέρα / σε μήνα. Με μέσο DAU 2M και MAU 10M, DAU/MAU = 20%. Για RPS χρειάζεται και η συχνότητα ενεργειών. |
| Μέσο RPS | DAU × ενέργειες ανά ενεργό χρήστη την ημέρα × requests ανά ενέργεια / 86.400 |
| Peak RPS | Μέσο RPS × υποθετικός συντελεστής αιχμής ή πραγματικά requests στο παράθυρο αιχμής / διάρκεια παραθύρου. |
| Reads / writes | Για αναλογία r:w, read RPS = συνολικό RPS × r/(r+w) και write RPS = συνολικό RPS × w/(r+w). Με hit rate h, ο μέσος ρυθμός read misses είναι read RPS × (1−h). Έλεγξε χωριστά cold start και hot keys. |
| Αποθήκευση | Writes/s × μέσο ωφέλιμο μέγεθος εγγραφής × retention σε s. Πρόσθεσε indexes και metadata, πλήρη αντίγραφα, backups και προσωρινό χώρο. Χρησιμοποίησε μετρημένο λόγο συμπίεσης. |
| Δίκτυο | Για κάθε διαδρομή: peak RPS × μέσο payload σε B × 8. Υπολόγισε ingress, egress, replication και fan-out χωριστά. |
| Κόμβοι | Στρογγυλοποίησε προς τα πάνω το peak φορτίο / βιώσιμη χωρητικότητα ανά κόμβο υπό το SLO. Έλεγξε μνήμη, IOPS, bandwidth και το φορτίο μετά την απώλεια κόμβου ή ζώνης. |

Για time-based availability, επιτρεπόμενο downtime = περίοδος × (1−στόχος). Για request-based SLO, error budget = επιλέξιμα requests × (1−στόχος).

| Στόχος | Downtime σε 30 ημέρες | Downtime σε 365 ημέρες |
|---|---:|---:|
| 99% | 7 ώρες 12 λεπτά | 3 ημέρες 15 ώρες 36 λεπτά |
| 99,9% | 43 λεπτά 12 s | 8 ώρες 45 λεπτά 36 s |
| 99,99% | 4 λεπτά 19,2 s | 52 λεπτά 33,6 s |

## Τάξεις μεγέθους για αρχικές υποθέσεις {#estimation-orders}

Τα εύρη είναι ενδεικτικά σενάρια για συνέντευξη. Η πραγματική απόδοση εξαρτάται από hardware, workload, configuration, αρχιτεκτονική, μέγεθος εργασίας και concurrency. Σύγκρινε μετρήσεις από το ίδιο μονοπάτι και την ίδια κατανομή φόρτου.

| Εργασία | Ενδεικτική κλίμακα | Τι καθορίζει τη μέτρηση |
|---|---|---|
| Τοπική πρόσβαση DRAM | ~100 ns | Cache misses, NUMA, contention |
| Μικρό τυχαίο read σε NVMe SSD | Δεκάδες έως εκατοντάδες μs | Queue depth, I/O size, tails |
| Μικρό τυχαίο read σε HDD | Μερικά έως δεκάδες ms | Seek, περιστροφή, queueing |
| Redis μέσω κοντινού δικτύου | Κάτω από 1 έως λίγα ms ανά μικρή εντολή | RTT, TLS, pipelining, contention |
| Indexed point read σε κοντινή database | Κλάσματα ms έως λίγα ms σε ελαφρύ φόρτο | Buffer hits, query plan, pool, locks |
| Network RTT | Δέκατα ms έως λίγα ms εντός κοντινής ζώνης · δεκάδες έως πάνω από 100 ms μεταξύ μακρινών περιοχών | Απόσταση, τοπολογία, congestion |

Δίσκος με **20.000 IOPS** για reads **4 KiB** μεταφέρει περίπου **82 MB/s** με αυτό το I/O size. Ένα link **10 Gbit/s** μεταφέρει θεωρητικά **1,25 GB/s** πριν από overhead. Μέτρησε τη database σε queries/s για το δικό σου read/write mix και τη μνήμη ως bytes ανά αντικείμενο, μαζί με την επιβάρυνση του runtime.

Δες [Google SRE, Availability Table](https://sre.google/sre-book/availability-table/), [Redis, Latency](https://redis.io/docs/latest/operate/oss_and_stack/management/optimization/latency/) και [AWS EBS, I/O characteristics](https://docs.aws.amazon.com/ebs/latest/userguide/ebs-io-characteristics.html).

## Λυμένα παραδείγματα {#estimation-examples}

:::example Ροή ανάγνωσης και egress
2M DAU × 10 requests/ημέρα = 20M requests/ημέρα, περίπου 231/s. Με 5× αιχμή, προϋπολόγισε 1.160 req/s. Αναλογία reads:writes 19:1 δίνει περίπου 1.102 reads/s και 58 writes/s. Με 90% cache hits φτάνουν στη βάση περίπου 110 reads/s. Με 40 kB ανά απόκριση read, το egress προς clients είναι περίπου 44 MB/s ή 353 Mbit/s πριν από overhead. Τα cache hits μειώνουν τον φόρτο στη βάση. Το payload εξακολουθεί να ταξιδεύει ως τον client.
:::

:::example Retention και αστοχία ζώνης
Το 5% των 20M requests δίνει 1M writes/ημέρα. Με 2 kB/εγγραφή και 90 ημέρες retention, προκύπτουν 180 GB λογικών δεδομένων. Με 25% για indexes και metadata και τρία πλήρη αντίγραφα, η εκτίμηση γίνεται 675 GB. Υπολόγισε χωριστά WAL, backups και χώρο για συντήρηση. Αν κάθε app instance αντέχει 300 req/s στο p99 SLO, βάλε δύο ανά ζώνη σε τρεις ζώνες. Με μία ζώνη εκτός, 4 × 300 = 1.200 req/s, οριακά πάνω από την αιχμή των 1.160. Έλεγξε την εφεδρεία σε load test.
:::

:::example Error budget και fan-out
Για 50M επιλέξιμα requests σε 30 ημέρες και SLO 99,9%, το budget είναι 50.000 αποτυχημένα requests. Ένα δεκάλεπτο με 1.000 αποτυχίες/s καταναλώνει 600.000, δηλαδή 12× το budget. Αν κάθε request ξεκινά τέσσερα backend reads, 1.000 frontend req/s μπορούν να προκαλέσουν 4.000 backend reads/s πριν από cache ή retries.
:::
