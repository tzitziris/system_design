# FACT-CHECK — Έλεγχος τεχνικής ορθότητας

Στόχος: να μην υπάρχει τίποτα λάθος ή παραπλανητικό στο υλικό. Ελέγχεται **κάθε** ισχυρισμός, αριθμός, ορισμός, πίνακας, διάγραμμα (DSL), ερώτηση συνέντευξης, άσκηση και γραμμή `@cheat` — και τα βήματα του Οδηγού βημάτων.
Ροή: μία ενότητα τη φορά → διορθώσεις στα `content/NN-*.md` → `build.py all` → καταγραφή εδώ → επόμενη.

Κατηγορίες: **Λάθος** (τεχνικά εσφαλμένο) · **Ανακρίβεια** (υπεραπλούστευση που παραπλανά / ξεπερασμένο) · **Αριθμός** (υπολογισμός/τάξη μεγέθους) · **Ασάφεια** (σωστό αλλά μπορεί να διαβαστεί λάθος).

| Ενότητα | Κεφάλαια | Κατάσταση | Διορθώσεις |
|---|---|---|---|
| 01 Foundations | 01–03 | ✅ 1/12/2026 | 18 (3 λάθη, 7 αριθμοί/ασυνέπειες, 8 ανακρίβειες/ασάφειες) |
| 02 Scaling | 04–08 | ✅ 1/12/2026 | 7 (1 λάθος, 6 ανακρίβειες/υπερβολές) |
| 03 Data & Storage | 09–15 | ✅ 1/12/2026 | 7 (2 ξεπερασμένα στοιχεία, 1 λάθος, 4 ανακρίβειες) |
| 04 Distributed | 16–19 | ✅ 1/12/2026 | 5 (1 λάθος, 4 ανακρίβειες/ελλείψεις) |
| 05 Communication | 20–23 | ✅ 1/12/2026 | 1 (ακρίβεια) |
| 06 Reliability | 24–27 | ✅ 1/12/2026 | 1 (αριθμητικό λάθος) |
| 07 Architecture | 28–31 | ✅ 1/12/2026 | 5 (1 λάθος, 4 ακρίβειες/παραπομπές) |
| 08 Security & Ops | 32–36 | ✅ 1/12/2026 | 3 (1 λάθος, 1 αριθμός, 1 διατύπωση) |
| 09 Case studies | 37–40 + παραρτήματα | ✅ 1/12/2026 | 7 (2 αριθμοί/γεγονότα, 5 παραπομπές/διατυπώσεις) |

## Αναλυτικό αρχείο διορθώσεων

### Ενότητα 01 — Foundations (01–03) · ✅

**01 Request lifecycle**
- *Λάθος:* «Το TTFB περιλαμβάνει το rendering» → το TTFB σταματά στο πρώτο byte· μόνο μετρικές όπως το LCP περιλαμβάνουν rendering.
- *Ανακρίβεια:* «Google **και Cloudflare** ανέπτυξαν το QUIC» → το ανέπτυξε η Google (τυποποίηση IETF)· η Cloudflare το υιοθέτησε νωρίς.
- *Ανακρίβεια:* TLS 1.3 0-RTT — προστέθηκε ότι το 1 RTT είναι μόνο του TCP, ότι αφορά session resumption και ότι τα 0-RTT δεδομένα έχουν κίνδυνο replay (μόνο ασφαλή requests).
- *Ασάφεια:* «οι περισσότερες επισκέψεις δεν πληρώνουν DNS» → «πολλές, ιδίως οι επαναλαμβανόμενες».
- Επαληθεύτηκαν: λογαριασμός 155 ms (20+60+30+25+20), 705 ms Σίδνεϊ, ~160 ms φυσικό όριο Σίδνεϊ–Βιρτζίνια, πίνακας RTT ανά πρωτόκολλο, ασκήσεις (160/60 ms).

**02 Latency & throughput**
- *Ασάφεια (σημαντική):* ορισμός p50/p99 «ο χρόνος που ξεπερνά το 50%» διαβαζόταν ανάποδα → «το 50%/99% ολοκληρώνεται μέσα σε αυτόν τον χρόνο».
- *Λάθος:* Kafka `linger.ms`/`batch.size` αποδίδονταν και στους consumers → είναι ρυθμίσεις producer.
- *Ανακρίβεια:* «Amazon: 100 ms → πωλήσεις, **γι' αυτό** SLOs στο p99.9» (ψευδής αιτιότητα) → δύο ξεχωριστά γεγονότα, με αναφορά στο Dynamo paper (SLA στο p99.9).
- *Ανακρίβεια:* «ουρά που δεν αδειάζει ποτέ» στο 95% → «αργεί πολύ να αδειάσει» (το σύστημα είναι σταθερό για ρ<1).
- *Αριθμός:* 1−0,99⁵⁰ ≈ 40% περιγραφόταν «σχεδόν μισά» → «περίπου 4 στα 10».
- *Ακρίβεια:* «στο 95% κάθε request **περιμένει** 20×» → ο **χρόνος απόκρισης** (αναμονή + εξυπηρέτηση) είναι 20×.
- Επαληθεύτηκαν: πίνακας M/M/1, Little's Law (42/350/4/40/100/200), 1−0,99³⁰≈26%, 1−0,99¹⁰⁰≈63%, 1−0,99²⁰≈18%, NY–Λονδίνο 56 ms, Αθήνα–ΝΥ 79 ms, αριθμοί «The Tail at Scale» (1.800→74 ms, +2%).

**03 Napkin math**
- *Αριθμός/ασυνέπεια:* διάγραμμα συστήματος σχολίων έγραφε «≈ 9.000 req/s peak» ενώ ο υπολογισμός δίνει ≈ 22.000 → διορθώθηκε.
- *Αριθμός/ασυνέπεια:* ετικέτα βάσης «~1 TB/έτος» ενώ ο υπολογισμός δίνει ~3,6 TB/έτος → διορθώθηκε.
- *Αριθμός:* video 720.000 ώρες × 3 GB = 2,16 PB/ημέρα → ~800 PB/έτος (όχι ~750).
- *Ασάφεια:* άσκηση servers «4,5 → 5 + 30% + N+1 → 7» δεν έβγαινε αριθμητικά → αναλυτικός υπολογισμός (4,5 ÷ 0,7 ≈ 6,4 → 7, έλεγχος N+1).
- *Ασάφεια:* βήμα 2 — προστέθηκε ρητά ≈ 2.300 req/s (86.400 s) ώστε να ταιριάζει με την αιχμή ≈ 7.000 του βήματος 3.
- *Ασάφεια:* «2³⁰ — IDs 32-bit: ~4 δισ.» → «2³² ≈ 4,3 δισ.».
- *Σειρά:* στον πίνακα latency, η σειριακή ανάγνωση 1 MB SSD (250 µs) μπήκε πριν από το RTT data center (500 µs).
- Επαληθεύτηκαν: 200M/ημέρα, 2 TB/ημέρα → 730 TB → ~2,2 PB, 20 MB/s in, 200 TB/ημέρα → 16 Gbit/s, 21 GB hot set, πίνακας «ανθρώπινης κλίμακας», Twitter (40k/100k/4k), ασκήσεις 1.200/3.600, 27 TB, 20 GB.

### Ενότητα 02 — Scaling (04–08) · ✅

**04 Vertical vs horizontal**
- *Ανακρίβεια:* «συγχρονισμός caches ανάμεσα σε CPUs (NUMA)» — μπέρδευε δύο έννοιες → **cache coherence** (συγχρονισμός caches) και **NUMA** (πιο αργή πρόσβαση στη μνήμη άλλου socket), ξεχωριστά.
- *Υπερβολή:* «αποτυχία στο scale out: μηδενική» → «σχεδόν μηδενική· χάνονται τα requests που ήταν σε εξέλιξη, και χρειάζεται περιθώριο στους υπόλοιπους».
- Επαληθεύτηκαν: νόμος Amdahl (5% σειριακό → 20×), άσκηση 11 servers, εξοικονόμηση 144 €/60%.

**05 Load balancing** — χωρίς διορθώσεις. Επαληθεύτηκαν: Maglev (L4, consistent hashing), fail-open των cloud LBs, power of two choices, πίνακας L4/L7, άσκηση health check (~15 s).

**06 Stateless** — χωρίς διορθώσεις. Επαληθεύτηκαν: Twelve-Factor (stateless, share-nothing), JWT (υπογεγραμμένο, όχι κρυπτογραφημένο εξ ορισμού), επιλογές ανάκλησης.

**07 Caching**
- *Λάθος/αντίφαση:* «η διαγραφή στην εγγραφή είναι **πάντα** ασφαλής» — ενώ η Εμβάθυνση περιγράφει το race (reader ξαναβάζει v1) → «πολύ ασφαλέστερη, με μία σπάνια εξαίρεση».
- *Υπερβολή:* «η cache δεν ξαναγεμίζει **ποτέ**» μετά από cold start → εξηγείται ότι γεμίζει μόνο από επιτυχημένες αναγνώσεις της βάσης, που καταρρέει.
- Επαληθεύτηκαν: πίνακας hit rate (4,8/2,9/1,95/1,19 ms), 80→95% (χρόνος < μισό, φορτίο −75%), Bloom filter (~9,6 bits → 1%, ~14,4 → 0,1%), Memcache@Facebook (leases, invalidations από binlog), ασκήσεις (6,8/2,96 ms, 500/s).

**08 CDN**
- *Ανακρίβεια:* «ίδια ιδέα με το cache-aside» → το CDN edge είναι **read-through** (το ίδιο φέρνει το αρχείο), όχι cache-aside (όπου τη δουλειά την κάνει η εφαρμογή).
- Επαληθεύτηκαν: headers `Cache-Control` (private/no-store/s-maxage/immutable/stale-while-revalidate), ETag/304, Vary, anycast/GeoDNS, Open Connect, ασκήσεις (300 → 1 fetch).

### Ενότητα 03 — Data & Storage (09–15) · ✅

**09 SQL vs NoSQL** — χωρίς διορθώσεις. Επαληθεύτηκαν: ACID, Discord (MongoDB → Cassandra → ScyllaDB), Dynamo/καλάθι, LIKE με leading wildcard και B-tree.

**10 Indexes**
- *Ανακρίβεια:* «query μόνο στη 2η στήλη composite index **δεν μπορεί** να τον χρησιμοποιήσει» → «κατά κανόνα»· κάποιες βάσεις έχουν skip scan (μόνο με λίγες τιμές στην 1η στήλη). Ίδια διόρθωση στην άσκηση (γ).
- *Μη επαληθεύσιμο:* «GitHub και Shopify χρησιμοποιούν εργαλεία…» → γενική διατύπωση με πραγματικά εργαλεία (`pg_stat_user_indexes`, `pt-duplicate-key-checker`).
- Επαληθεύτηκαν: log₂(50M) ≈ 26 βήματα, 500⁴ ≥ 10⁹ (4 επίπεδα), InnoDB clustered/secondary, `INCLUDE`, `CREATE INDEX CONCURRENTLY`.

**11 Storage engines**
- *Λάθος:* «το doublewrite buffer του InnoDB γράφει πλήρεις σελίδες **στο log**» → είναι ξεχωριστή περιοχή· μόνο η PostgreSQL (full page writes) τις γράφει στο WAL.
- *Ξεπερασμένο:* «το RocksDB χρησιμοποιείται από τη CockroachDB» → η CockroachDB πέρασε στο Pebble το 2020.
- Επαληθεύτηκαν: Redis AOF everysec, `synchronous_commit=off`, `innodb_flush_log_at_trx_commit=2`, leveled vs size-tiered, MyRocks (~50% χώρος), ~50% ελεύθερος δίσκος για size-tiered.

**12 Replication** — χωρίς διορθώσεις. Επαληθεύτηκαν: incident GitHub 21/10/2018 (43 s partition, 24+ ώρες), Aurora (6 αντίγραφα/3 AZ, lag < 100 ms), Patroni, statement/row/physical replication, άσκηση 4 followers.

**13 Sharding** — χωρίς διορθώσεις. Επαληθεύτηκαν: %4→%5 μετακινεί 80% (μένει 1/(N+1)), %10→%11 → 91%, Notion (480 λογικά shards / 32 βάσεις), Instagram (χιλιάδες λογικά shards), Vitess (YouTube, Slack, GitHub).

**14 Consistent hashing** — χωρίς διορθώσεις. Επαληθεύτηκαν: 1/(N+1) στην προσθήκη, πίνακας vnodes (~1/√V), Karger 1997/Akamai, ketama, Jump/Maglev/Rendezvous.

**15 Unique IDs**
- *Ξεπερασμένο/ασαφές:* «νεότερες εκδόσεις της PostgreSQL προσθέτουν UUID v7» → «η PostgreSQL 18 (2025) πρόσθεσε `uuidv7()`».
- Επαληθεύτηκαν: UUID v4 (1 δισ./s × 86 χρόνια για 50%, n ≈ 2,7×10¹⁸), Snowflake (41/10/12 bits, 69,7 χρόνια, 4,2 δισ. ids/s), Instagram (41/13/10), Discord epoch 2015, ObjectId, Flickr ticket servers.

### Ενότητα 04 — Distributed (16–19) · ✅

**16 CAP**
- *Λάθος:* στο Cheat Sheet, «linearizable > causal > read-your-writes > monotonic > eventual» — τα read-your-writes και monotonic reads είναι ανεξάρτητες εγγυήσεις, όχι η μία ισχυρότερη από την άλλη → «{read-your-writes, monotonic reads}».
- Επαληθεύτηκαν: ορισμοί C/A του CAP, PACELC (Cassandra/DynamoDB PA/EL, Spanner/etcd PC/EC), quorums (N=3/W=2/R=2, N=5), Dynamo (ξαναεμφανιζόμενα αντικείμενα), TrueTime.

**17 Consensus** — χωρίς διορθώσεις. Επαληθεύτηκαν: πίνακας πλειοψηφιών (1–7 κόμβοι), Raft (2014, κανόνας commit τρέχοντος term, §5.4.2), Paxos (1989/98), FLP (1985), CockroachDB range ~512 MB, KRaft, Chubby.

**18 Transactions**
- *Έλλειψη/ανακρίβεια:* το σενάριο «FOR UPDATE σε γραμμή που δεν υπάρχει → διπλή κράτηση» δεν ισχύει στο repeatable read της MySQL/InnoDB (gap locks → deadlock, όχι διπλή κράτηση) → προστέθηκε πλαίσιο με τη διαφορά.
- Επαληθεύτηκαν: προεπιλεγμένα isolation levels (PG/SQL Server RC, MySQL RR), PG RR ακυρώνει lost update ενώ MySQL RR όχι, ανίχνευση deadlock (InnoDB άμεσα, PG `deadlock_timeout` 1 s), SSI, CockroachDB/Spanner serializable.

**19 Files & media**
- *Λάθος απόδοση:* «Instagram και Facebook δημοσίευσαν Haystack/f4» → τα δημοσίευσε το Facebook.
- *Ανακρίβεια:* «το presigned URL κλειδώνει μέγιστο μέγεθος» → στο S3 το presigned PUT υπογράφει ακριβές μέγεθος· εύρος (π.χ. «έως 2 GB») μόνο με presigned POST policy (`content-length-range`). Διορθώθηκε σε βήμα και Εμβάθυνση.
- Επαληθεύτηκαν: 2 TB/ημέρα → 730 TB, 11 εννιάρια S3, Block Public Access από προεπιλογή (2023), lifecycle −60% (0,25 + 0,75×0,2), ασκήσεις 62,5 TB/ημέρα και 300 MB.

### Ενότητα 05 — Communication (20–23) · ✅

**20 APIs** — χωρίς διορθώσεις. Επαληθεύτηκαν: ιδιότητες HTTP μεθόδων (safe/idempotent/cacheable), κωδικοί κατάστασης, GraphQL (Facebook 2012), Stubby → gRPC, Stripe (εκδόσεις ανά ημερομηνία, `starting_after`), άσκηση 360 → ~125 ms, cursor SQL.

**21 Message queues** — χωρίς διορθώσεις. Επαληθεύτηκαν: εγγυήσεις παράδοσης, Kafka EOS, SQS (2004/2006), ασκήσεις (60 workers, +550/λεπτό, 60 λεπτά).

**22 Pub/Sub** — χωρίς διορθώσεις. Επαληθεύτηκαν: 0,999⁴ ≈ 99,6%, 0,999⁵ ≈ 99,5% → ~3,6 ώρες/μήνα, SNS→SQS fan-out, outbox/Debezium.

**23 Real-time**
- *Ακρίβεια:* «WhatsApp: εκατομμύρια συνδέσεις ανά server» → «περίπου 2 εκατομμύρια σε έναν server (2012), Erlang/FreeBSD».
- Επαληθεύτηκαν: polling 500k req/s με 95% κενά, presence 33k/s και 200k/s, SSE `Last-Event-ID`, ~100 gateways για 10M συνδέσεις.

### Ενότητα 06 — Reliability (24–27) · ✅

**24 Redundancy**
- *Αριθμός:* άσκηση με 3 zones: «καλύτερα ≤ 50–60% → ≤ 66% ανά zone μετά την απώλεια» δεν ισχύει (60% → 90%, 50% → 75%) → «~45% κανονικά → ~67% μετά την απώλεια μίας».
- Επαληθεύτηκαν: 0,999³ ≈ 99,7% (~26 h/έτος), όλος ο πίνακας εννιαριών, άσκηση 99,79% (~18 h), ~70% outages από αλλαγές (Google SRE), CrowdStrike 2024, Chaos Monkey/Kong.

**25 Rate limiting** — χωρίς διορθώσεις. Επαληθεύτηκαν: GitHub 5.000/ώρα, Stripe (4 είδη limiters/shedders), Cloudflare sliding window, AWS API Gateway token bucket, sliding window 30 + 80×0,75 = 90, token bucket (20 περνούν, +2 s), 2× fixed window, 8×50 = 400.

**26 Timeouts & retries** — χωρίς διορθώσεις. Επαληθεύτηκαν: (r+1)^L (64, 27), Little's Law (4 s, 40 threads), full jitter, Hystrix (maintenance) → resilience4j, ποια σφάλματα επαναλαμβάνονται.

**27 Observability** — χωρίς διορθώσεις. Επαληθεύτηκαν: error budget 43,2 λεπτά, burn rate 20× → 36 ώρες, κατώφλια 14,4×/1 ώρα και 1×/3 ημέρες (SRE workbook), άσκηση 21,6 λεπτά/20×, RED/USE/four golden signals, W3C `traceparent`, Dapper.

### Ενότητα 07 — Architecture (28–31) · ✅

**28 Microservices**
- *Παραπομπή:* «κανόνες εκδόσεων από το κεφάλαιο REST» / «REST/RPC» → το κεφάλαιο λέγεται **APIs**.
- Επαληθεύτηκαν: Prime Video 2023 (−90% κόστος), Shopify modular monolith, Conway, Pact, άσκηση 99,6%/160 ms.

**29 Service discovery**
- *Ακρίβεια:* «registry με Raft ή Paxos» → Raft στο etcd/Consul, ZAB στο ZooKeeper.
- Επαληθεύτηκαν: Eureka/Zuul, Envoy (Lyft) και xDS, liveness ≠ readiness, άσκηση ~45 s, 3 vs 4 κόμβοι.

**30 Sagas**
- *Λάθος:* «το 2PC μειώνει τη διαθεσιμότητα **στο ελάχιστο** των συμμετεχόντων» → πέφτει **κάτω** από το ελάχιστο (≈ γινόμενο των διαθεσιμοτήτων).
- Επαληθεύτηκαν: Garcia-Molina & Salem (1987), Cadence → Temporal, Step Functions, authorize → capture.

**31 Batch & stream**
- *Ακρίβεια:* «Uber (Flink) επεξεργάζεται τρισεκατομμύρια events» → τα τρισεκατομμύρια αφορούν Kafka (LinkedIn/Uber)· η Uber χρησιμοποιεί Flink για μεγάλο μέρος του streaming.
- *Διατύπωση:* «το ίδιο μάθημα με τις ουρές» → «η ίδια αρχή» (αποφυγή του όρου «μάθημα»).
- Επαληθεύτηκαν: HyperLogLog (2¹⁴ × 6 bits ≈ 12 KB, 1,04/√16384 ≈ 0,8%), 800 MB vs 12 KB, 80 TB vs 1,2 GB, MapReduce 2004, lambda (Marz) / kappa (Kreps), salting 3 ώρες → ~18 λεπτά.

### Ενότητα 08 — Security & Ops (32–36) · ✅

**32 Authentication**
- *Λάθος:* πίνακας παραγόντων — «push: ✗ phishing, **εκτός με number matching**» → το number matching περιορίζει το MFA fatigue, όχι το phishing σε πραγματικό χρόνο (ο proxy βλέπει και προωθεί τον αριθμό).
- Επαληθεύτηκαν: 26⁸ ≈ 2×10¹¹ → ~20 s με GPU vs ~660 χρόνια με 100 ms, LinkedIn 2012 (unsalted SHA-1), HIBP k-anonymity (5 χαρακτήρες SHA-1), bcrypt 72 bytes, OWASP argon2id.

**33 Authorization** — χωρίς διορθώσεις. Επαληθεύτηκαν: OWASP API #1 BOLA, Zanzibar (2019, τρισεκατομμύρια ACLs), Cedar, OPA, σύνταξη RLS PostgreSQL.

**34 Encryption**
- *Αριθμός:* άσκηση «10M data keys × 32 bytes = 320 MB **τυλιγμένα**» → τα τυλιγμένα keys είναι μεγαλύτερα (~150–200 bytes στο AWS KMS) → ~1,5–2 GB· το συμπέρασμα (λίγα GB, όχι 500 TB) μένει.
- Επαληθεύτηκαν: TLS 1.3 (1 RTT, forward secrecy), envelope encryption/rotation, Let's Encrypt/ACME, Signal protocol, PCI DSS/tokenization.

**35 Testing** — χωρίς διορθώσεις. Επαληθεύτηκαν: 3 × 9,99 € −10% = 26,973 → 26,97 €, πυραμίδα, test doubles, 200 × 30 s = 100 λεπτά, Testcontainers, Pact, AWS FIS.

**36 CI/CD**
- *Διατύπωση:* «οι τέσσερις αρχικές DORA metrics **του παραδείγματος**» → αφαιρέθηκε η άστοχη φράση.
- Επαληθεύτηκαν: οι 5 μετρικές DORA (2024, dora.dev), Amazon (deploy κάθε λίγα δευτερόλεπτα), Kayenta/Spinnaker, expand/contract.

### Ενότητα 09 — Case studies (37–40) + παραρτήματα · ✅

**37 HLD & LLD**
- *Παραπομπή:* «βλ. REST, RPC & GraphQL» → «βλ. το κεφάλαιο APIs».
- Επαληθεύτηκαν: κατανομή 45 λεπτών (άθροισμα 45), μεταβάσεις καταστάσεων παραγγελίας, μοντέλο C4.

**38 URL shortener**
- *Αριθμός:* «100M/μήνα ÷ (30 × 10⁵ s) ≈ 40/s» — η πράξη δίνει 33 → «÷ (30 × 86.400 s ≈ 2,6 × 10⁶ s) ≈ 40/s».
- *Γεγονός:* «το goo.gl έκλεισε και έσπασε όλους τους συνδέσμους» → σταμάτησε νέους το 2019 και το 2025 απενεργοποίησε όσους δεν χρησιμοποιούνταν πια.
- Επαληθεύτηκαν: 62⁷ ≈ 3,5×10¹², birthday ≈ 2,3M, 125 → «21», 3.844 → «100», 62⁶ ≈ 57 δισ., 960 reads/s, 6 δισ. × 500 B = 3 TB.

**39 News feed**
- *Παραπομπή:* «βλ. REST, RPC & GraphQL» → «βλ. APIs».
- Επαληθεύτηκαν: 23k/s, 600/s, 40:1, 4,6M lookups/s, 120k εγγραφές/s, 1,3 TB, 500 s για 50M followers, 10 s, 320 GB.

**40 Chat**
- *Ακρίβεια:* WhatsApp «εκατομμύρια συνδέσεις ανά server» → «έως ~2 εκατομμύρια» (συνεπές με το κεφ. 23).
- *Διατύπωση:* «το μάθημα του CAP» → «το δίδαγμα του CAP».
- Επαληθεύτηκαν: 23k msg/s, 400 GB/ημέρα, ~150 TB/έτος, 100 gateways, registry 2 GB / 670k ανανεώσεις/s, άσκηση 89–90 gateways, Discord/ScyllaDB, Slack/Vitess.

**Παράρτημα Α, Παράρτημα Β, εισαγωγή Cheat Sheet** — χωρίς διορθώσεις. Επαληθεύτηκαν όλοι οι υπολογισμοί (πίνακας downtime, 82 MB/s για 20k IOPS × 4 KiB, λυμένα παραδείγματα 231/1.160/1.102/58/110 req/s, 44 MB/s, 675 GB, error budget 50k/600k, walkthrough κράτησης θέσης).

## Σύνολο
Ελέγχθηκαν και τα 40 κεφάλαια, τα 2 παραρτήματα, ο πρόλογος και η εισαγωγή του Cheat Sheet. **54 διορθώσεις** συνολικά (01: 18 · 02: 7 · 03: 7 · 04: 5 · 05: 1 · 06: 1 · 07: 5 · 08: 3 · 09: 7). Η πλειονότητα των λαθών ήταν στο συμπληρωματικό υλικό (Εμβάθυνση, ασκήσεις, παραδείγματα πραγματικών συστημάτων)· στα βήματα του Οδηγού βημάτων διορθώθηκαν μόνο διατυπώσεις που διαβάζονταν λάθος (π.χ. ορισμός p50/p99, «η διαγραφή είναι πάντα ασφαλής»).
