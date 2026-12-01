---
id: cheat-intro
---
### Αριθμοί που αξίζει να θυμάσαι
| Λειτουργία | Χρόνος |
|---|---|
| RAM reference | ~100 ns |
| SSD random read 4 KB | ~100 µs |
| RTT ίδιο data center | ~0,5 ms |
| RTT Ευρώπη ↔ ΗΠΑ | ~80 ms |
| RTT πάνω από ωκεανό | 75–150 ms |
| Φως σε ίνα | ~200 km / ms |

### Napkin math
- **1 μέρα ≈ 10⁵ s** · **1M/ημέρα ≈ 12/s** · 1 δισ./μήνα ≈ 400/s
- **Αιχμή ≈ 2–3× μέσος όρος**
- Servers = αιχμή ÷ χωρητικότητα + ~30% + N+1
- Αποθήκευση = αντικ./ημέρα × μέγεθος × 365 × αντίγραφα
- 1 KB × 1M = 1 GB · 1 MB × 1M = 1 TB
- 2¹⁰ ≈ 10³ · 2³² ≈ 4 × 10⁹ · 2⁶⁴ ≈ 1,8 × 10¹⁹

### Πλαίσιο συνέντευξης (45')
1. **Απαιτήσεις** (5'): functional, non-functional (latency, διαθεσιμότητα, consistency), κλίμακα
2. **Εκτιμήσεις** (5'): QPS, αποθήκευση, bandwidth, μνήμη
3. **API & μοντέλο δεδομένων** (5')
4. **High-level σχέδιο** (10'): client → LB → services → cache/DB/queue
5. **Βάθος** (15'): bottlenecks, scaling, failure modes
6. **Trade-offs & επόμενα βήματα** (5')

### Κανόνες απόφασης
- Read-heavy → **cache + read replicas** (+ CDN για στατικά)
- Write-heavy / μεγάλος όγκος → **sharding**, LSM βάσεις, batching
- Αργή/ασύγχρονη δουλειά → **message queue + workers**
- Κάθε SPOF → **redundancy + failover**
- Λάθος απάντηση κοστίζει → **consistency**· αλλιώς → **availability**
