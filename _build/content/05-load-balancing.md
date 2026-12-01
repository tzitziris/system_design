---
id: load-balancing
el: Μία εξώπορτα για πολλούς servers
summary: Μία εξώπορτα για πολλούς servers — και οι κανόνες για το ποιος παίρνει ποιο request.
goals:
- Γιατί ένα pool servers χρειάζεται μία εξώπορτα
- Round robin ή least connections
- Health checks που παρακάμπτουν τις αποτυχίες
- Πώς ο ίδιος ο load balancer παύει να είναι SPOF
- Layer-7 δρομολόγηση και deploys χωρίς downtime
prereq: [vertical-horizontal]
---

@overview
Ο **load balancer (LB)** είναι ο «τροχονόμος» μπροστά από μια ομάδα servers. Δέχεται όλα τα requests σε μία σταθερή διεύθυνση και τα μοιράζει στους servers πίσω του, παρακάμπτοντας όσους είναι νεκροί ή υπερφορτωμένοι. Είναι το πρώτο στοιχείο που προσθέτουμε όταν κάνουμε scale out, και εμφανίζεται σχεδόν σε κάθε διάγραμμα system design.

:::define Load balancer
Ένα **load balancer** είναι ένας server (ή υπηρεσία) που λειτουργεί ως **reverse proxy**: οι clients συνδέονται σε αυτόν και εκείνος προωθεί κάθε request σε έναν από τους **backend servers** ενός **pool**, επιστρέφοντας την απάντηση. Οι clients δεν βλέπουν ποτέ τους backend servers.
:::

:::define Reverse proxy
Ένας **reverse proxy** στέκεται μπροστά από servers και μιλά για λογαριασμό τους προς τους clients (σε αντίθεση με έναν *forward* proxy, που μιλά για λογαριασμό των clients προς το Internet). Load balancers, API gateways και CDN είναι όλα μορφές reverse proxy.
:::

@step 1 Τρεις servers, μία διεύθυνση
Κάναμε scale out σε τρεις servers — αλλά οι χρήστες ξέρουν μόνο μία διεύθυνση, αυτή που βρίσκεται στο DNS. Κάθε request καταλήγει στον Server B ενώ οι A και C κάθονται άεργοι.

Το επιπλέον hardware δεν μας αγόρασε τίποτα. Χρειαζόμαστε μία εξώπορτα που μοιράζει τα requests σε όλους.
> Η προσθήκη servers βοηθά μόνο αν η κίνηση πράγματι φτάνει σε αυτούς.

@step 2 Βάλε έναν load balancer μπροστά
Ένας **load balancer (LB)** γίνεται η μία δημόσια διεύθυνση της υπηρεσίας. Οι clients συνδέονται σε αυτόν· εκείνος προωθεί κάθε request σε έναν από τους servers πίσω του και μεταφέρει την απάντηση πίσω.

Οι servers μπορούν πλέον να έρχονται και να φεύγουν χωρίς οι clients να το μαθαίνουν ποτέ.
> Οι servers πίσω από έναν load balancer λέγονται **pool** (ή target group).

@step 3 Round robin: με τη σειρά
Πώς διαλέγει ο LB; Ο απλούστερος κανόνας είναι το **round robin**: A, μετά B, μετά C, μετά ξανά A. Δες τα requests να φεύγουν με τη σειρά.

Είναι φθηνό και δίκαιο — εφόσον οι servers είναι εξίσου ισχυροί και κάθε request κοστίζει περίπου το ίδιο.
> Το **weighted** round robin δίνει στους μεγαλύτερους servers μεγαλύτερο μερίδιο, π.χ. A : B : C = 2 : 1 : 1.

@step 4 Όταν τα requests δεν είναι ίσα
Η πραγματική κίνηση είναι «ανώμαλη». Η φόρτωση μιας σελίδας κοστίζει 5 ms· η εξαγωγή αναφορών ενός χρόνου, 5 δευτερόλεπτα. Το round robin μετρά requests, όχι δουλειά.

Εδώ κάθε τρίτο request είναι βαρύ (τα μεγάλα τετράγωνα), και λόγω της εναλλαγής καταλήγουν όλα στον Server B. Αυτός πνίγεται ενώ οι A και C χαλαρώνουν.
> Το round robin δεν έχει ιδέα πόσο απασχολημένος είναι πραγματικά ένας server.

@step 5 Least connections
Με το **least connections**, ο LB παρακολουθεί πόσα requests εξυπηρετεί κάθε server και στέλνει το επόμενο στον λιγότερο απασχολημένο.

Ένας server κολλημένος σε αργή δουλειά κρατά περισσότερες ανοιχτές συνδέσεις, άρα αυτόματα δέχεται λιγότερη νέα δουλειά. Το φορτίο εξισορροπείται.
> Άλλες στρατηγικές: **least response time**, **IP hash** (ίδιος client → ίδιος server) και **power of two choices** (διάλεξε δύο τυχαία και χρησιμοποίησε τον λιγότερο απασχολημένο).

@step 6 Τα health checks παρακάμπτουν τις αποτυχίες
Κάθε λίγα δευτερόλεπτα ο LB «ρωτά» κάθε server — π.χ. `GET /health`. Ένας server που αποτυγχάνει σε αρκετούς συνεχόμενους ελέγχους βγαίνει από το pool· μόλις συνέλθει, επιστρέφει.

Ο Server C μόλις κατέρρευσε και οι χρήστες δεν κατάλαβαν τίποτα. Στο προηγούμενο κεφάλαιο, ένας νεκρός server σήμαινε σφάλματα για το ένα τέταρτο από αυτούς.
> Health checks συν εφεδρικοί servers σημαίνουν ότι κανένας μεμονωμένος server δεν είναι πια single point of failure.

@step 7 Ποιος «ζυγίζει» τον ζυγιστή;
Αφαιρέσαμε ένα SPOF και δημιουργήσαμε άλλο. Κάθε request περνά πλέον από έναν load balancer — όταν πεθάνει, πεθαίνουν και όλα πίσω του.

Οι servers είναι απολύτως υγιείς. Απλώς κανείς δεν μπορεί να τους φτάσει.
> Οτιδήποτε εξαρτάται από αυτό κάθε request πρέπει να είναι το ίδιο redundant.

@step 8 Πρόσθεσε έναν standby
Τρέξε δύο load balancers: έναν **active** που εξυπηρετεί την κίνηση και έναν **passive** σε αναμονή (standby). Μοιράζονται μια **virtual IP (VIP)** — τη διεύθυνση που πραγματικά χρησιμοποιούν οι clients — και ανταλλάσσουν **heartbeats** κάθε δευτερόλεπτο.
> Οι cloud load balancers (AWS ELB, Google Cloud LB…) το κάνουν αυτό για εσένα: τρέχουν redundant σε πολλά μηχανήματα και zones.

@step 9 Failover σε δευτερόλεπτα
Ο active LB πεθαίνει. Ο standby αντιλαμβάνεται ότι λείπουν τα heartbeats, διεκδικεί τη virtual IP και αρχίζει να προωθεί κίνηση.

Οι clients συνεχίζουν να χρησιμοποιούν την ίδια διεύθυνση. Στη χειρότερη περίπτωση, λίγα requests που ήταν «εν πτήσει» επαναλαμβάνονται.
> Αυτό το μοτίβο — **active–passive failover** — προστατεύει επίσης βάσεις δεδομένων, caches και ουρές.

@step 10 Δρομολόγηση με βάση το περιεχόμενο του request
Οι load balancers υπάρχουν σε δύο είδη. Ένας **layer 4** βλέπει μόνο IP διευθύνσεις και ports και προωθεί ολόκληρες συνδέσεις. Ένας **layer 7** διαβάζει το ίδιο το HTTP request.

Αυτό του επιτρέπει να δρομολογεί με βάση το path: `/api/*` στους API servers, `/images/*` σε μια ξεχωριστή υπηρεσία εικόνων — κάθε pool κλιμακώνεται και γίνεται deploy ανεξάρτητα.
> Οι L7 balancers μπορούν επίσης να δρομολογούν με βάση host name, header ή cookie, να τερματίζουν TLS και να προσθέτουν caching ή συμπίεση.

@step 11 Περίπτωση: deploy χωρίς downtime
Ώρα για την έκδοση 2. Ένα **rolling deploy** ενημερώνει έναν server τη φορά: ο load balancer πρώτα τον **κάνει drain** — κανένα νέο request, αλλά όσα είναι σε εξέλιξη ολοκληρώνονται — μετά ενημερώνεται, περνά το health check και επιστρέφει.

Εδώ ο C είναι ήδη στη v2, ο B αδειάζει και ο A περιμένει τη σειρά του. Οι χρήστες δεν βλέπουν ποτέ σφάλμα.
> Τα **blue-green** deploys πάνε ένα βήμα παραπέρα: σηκώνεις ολόκληρο pool v2 και γυρίζεις τον load balancer σε αυτό μονομιάς — και πίσω, αν κάτι δεν πάει καλά.

@step 12 Ανακεφαλαίωση
- Ένας load balancer δίνει σε ένα pool servers **μία σταθερή διεύθυνση**.
- Το **round robin** είναι απλό· το **least connections** προσαρμόζεται σε άνιση δουλειά.
- Τα **health checks** βγάζουν αυτόματα τους νεκρούς servers από το pool.
- Και ο LB πρέπει να είναι redundant: **active–passive** με κοινή VIP.
- Οι **L7** balancers δρομολογούν ανά path· το **draining** επιτρέπει deploys χωρίς downtime.
> Επόμενο: **Stateless Services** — τι χαλάει όταν το επόμενο request ενός χρήστη καταλήγει σε άλλον server.

@deep
## Οι αλγόριθμοι σε σύγκριση

| Αλγόριθμος | Πώς διαλέγει | Καλός για | Αδυναμία |
|---|---|---|---|
| Round robin | Με τη σειρά | Ομοιόμορφα requests, ίδιοι servers | Αγνοεί το πραγματικό φορτίο |
| Weighted round robin | Με τη σειρά, ανάλογα με βάρη | Servers διαφορετικού μεγέθους | Στατικά βάρη |
| Least connections | Λιγότερες ενεργές συνδέσεις | Requests άνισης διάρκειας | Χρειάζεται κατάσταση στον LB |
| Least response time | Συνδυασμός συνδέσεων και latency | Ετερογενή backends | Πιο πολύπλοκο |
| IP hash / consistent hash | Hash του client ή κλειδιού | Affinity, caches ανά server | Άνιση κατανομή με «βαριούς» clients |
| Power of two choices | 2 τυχαίοι, ο λιγότερο φορτωμένος | Πολλοί LBs χωρίς κοινή κατάσταση | Ελαφρώς λιγότερο βέλτιστο |
| Random | Τυχαία | Απλότητα σε μεγάλα pools | Διακυμάνσεις σε μικρά pools |

:::note Γιατί το «power of two choices» είναι τόσο καλό
Όταν έχεις πολλούς load balancers, κανείς δεν ξέρει ακριβώς το φορτίο που βλέπουν οι άλλοι. Αν όλοι στέλνουν στον «λιγότερο φορτωμένο», συχνά στέλνουν όλοι μαζί στον ίδιο server (herd behavior). Η επιλογή ανάμεσα σε δύο τυχαίους μειώνει δραματικά το μέγιστο φορτίο σε σχέση με την καθαρή τύχη, χωρίς αυτό το φαινόμενο.
:::

## Layer 4 ή Layer 7;

| | Layer 4 (transport) | Layer 7 (application) |
|---|---|---|
| Τι βλέπει | IP, port, TCP/UDP | HTTP: path, headers, cookies, host |
| Ταχύτητα | Πολύ υψηλή, χαμηλή latency | Λίγο πιο αργός (parse του request) |
| TLS | Pass-through (συνήθως) | Τερματισμός TLS, έλεγχος πιστοποιητικών |
| Δυνατότητες | Απλή κατανομή συνδέσεων | Routing ανά path/host, rewrites, caching, auth, rate limiting |
| Παραδείγματα | AWS NLB, LVS, Maglev | AWS ALB, NGINX, HAProxy (mode http), Envoy |

## Health checks: shallow ή deep;

- **Shallow (liveness):** «ο process τρέχει και απαντά» — π.χ. `/health` επιστρέφει 200.
- **Deep (readiness):** «μπορώ να εξυπηρετήσω requests» — ελέγχει και εξαρτήσεις (βάση, cache).

:::mistake Deep health checks που ρίχνουν όλο το pool
Αν το health check αποτυγχάνει όταν η βάση αργεί, μια προσωρινή επιβράδυνση της βάσης κάνει τον LB να βγάλει **όλους** τους servers από το pool ταυτόχρονα — μετατρέποντας μια μικρή επιβράδυνση σε πλήρες outage. Πολλοί LBs έχουν «fail open»: αν όλοι οι targets φαίνονται unhealthy, στέλνουν κίνηση σε όλους.
:::

## Πού βρίσκονται οι load balancers σε ένα πραγματικό σύστημα

```dg Load balancing σε πολλά επίπεδα: DNS/GSLB ανάμεσα σε regions, L4 και L7 μέσα σε κάθε region, εσωτερικοί LBs ανάμεσα σε υπηρεσίες.
crowd u -4,-24,4,-19 count=8 "users"
n dns block:yellow:globe -12,-16 "GeoDNS" sub="region"
n l4 block:orange:balancer 0,-11 "L4 LB" sub="TCP, VIP"
n l7 block:orange:route 0,-3 "L7 LB" sub="TLS, paths"
n api1 block:blue:server -6,5 "API"
n api2 block:blue:server 0,5 "API"
n img block:green:file 8,5 "Images"
n ilb block:orange:balancer -3,13 "internal LB"
n svc block:blue:server -3,21 "Orders svc"
l u dns style=dashed heads=both label="DNS"
l u l4 kind=req
l l4 l7 kind=req
l l7 api1 elbow kind=req label="/api/*"
l l7 api2 kind=req
l l7 img elbow kind=req label="/images/*"
l api1 ilb elbowv kind=req
l ilb svc kind=req
```

:::example Από πραγματικά συστήματα
- Η **Google** χρησιμοποιεί το **Maglev**, έναν software L4 load balancer που τρέχει σε commodity servers και χρησιμοποιεί consistent hashing για να μοιράζει συνδέσεις.
- Το **NGINX** και το **HAProxy** είναι οι πιο διαδεδομένοι open-source L7 load balancers· το **Envoy** είναι η βάση πολλών service meshes.
- Στο **AWS**: NLB (L4), ALB (L7), και Route 53 για DNS-based load balancing ανάμεσα σε regions.
- Η **Cloudflare** και άλλα CDN κάνουν load balancing σε επίπεδο edge, πριν η κίνηση φτάσει καν στο data center σου.
:::

:::analogy Ο υπάλληλος υποδοχής σε ιατρείο
Οι ασθενείς (requests) έρχονται σε μία ρεσεψιόν (LB), όχι κατευθείαν στα γραφεία των γιατρών. Η ρεσεψιόν ξέρει ποιος γιατρός είναι ελεύθερος (least connections), ποιος έχει άδεια σήμερα (health checks), και στέλνει τα παιδιά στον παιδίατρο (L7 routing). Αν η ρεσεψιονίστ λείψει, μια συνάδελφος παίρνει τη θέση της στο ίδιο γκισέ (failover με VIP).
:::

## Πλεονεκτήματα και κόστη

| Πλεονεκτήματα | Κόστη / κίνδυνοι |
|---|---|
| Ένα σταθερό endpoint, κρυμμένα backends | Ένα ακόμη hop (λίγη latency) |
| Αντοχή σε αποτυχίες servers | Ο ίδιος ο LB πρέπει να είναι redundant |
| Οριζόντια κλιμάκωση και autoscaling | Κόστος (managed LB) ή λειτουργικό βάρος |
| Deploys χωρίς downtime (draining) | Λάθος config μπορεί να ρίξει τα πάντα |
| Τερματισμός TLS, routing, rate limiting | Ο L7 LB βλέπει την αποκρυπτογραφημένη κίνηση (θέμα ασφάλειας) |

## Συνηθισμένα λάθη και παρανοήσεις

:::mistake Sticky sessions «για σιγουριά»
Η affinity (ίδιος χρήστης → ίδιος server) καταστρέφει την ομοιόμορφη κατανομή και κάνει κάθε server μικρό SPOF για τους χρήστες του. Κάνε τους servers stateless (επόμενο κεφάλαιο).
:::

:::mistake Παραλείπεις το connection draining
Χωρίς draining, κάθε deploy ή scale in κόβει requests στη μέση — μικρά, «ανεξήγητα» σφάλματα σε κάθε release.
:::

:::mistake Μακρύ DNS TTL μπροστά από τον LB
Αν η διεύθυνση του LB αλλάξει (π.χ. failover σε άλλο region) και το TTL είναι μία ώρα, οι clients συνεχίζουν να πηγαίνουν στη νεκρή διεύθυνση.
:::

## Πότε χρειάζεσαι — και πότε όχι

- **Χρειάζεσαι** μόλις έχεις πάνω από έναν server για την ίδια υπηρεσία, ή θέλεις deploys χωρίς downtime, TLS termination, routing.
- **Ίσως όχι** για ένα εσωτερικό εργαλείο σε έναν server, ή όταν client-side load balancing μέσω service discovery (π.χ. gRPC με λίστα endpoints) είναι πιο κατάλληλο — βλ. Service Discovery.

@remember
- Ένας proxy-based load balancer εκθέτει μία σταθερή διεύθυνση για πολλά backends. Υπάρχουν και υλοποιήσεις L4 που προωθούν πακέτα χωρίς HTTP proxy.
- **Round robin** για ομοιόμορφη δουλειά· **least connections** για άνιση· **consistent hash** για affinity.
- **Health checks** βγάζουν αυτόματα νεκρούς servers· πρόσεχε τα deep checks.
- Ο LB δεν πρέπει να είναι SPOF: **active–passive με VIP** ή managed LB σε πολλά zones.
- **L4** = γρήγορος, βλέπει συνδέσεις· **L7** = έξυπνος, βλέπει HTTP (paths, headers, TLS).
- **Draining** και readiness επιτρέπουν rolling/blue-green deploys όταν υπάρχει αρκετή διαθέσιμη χωρητικότητα και συμβατότητα εκδόσεων.

@interview
??? Ποια η διαφορά ανάμεσα σε L4 και L7 load balancer; Πότε θα διάλεγες τον καθένα;
Ο L4 δουλεύει σε επίπεδο TCP/UDP: βλέπει IP/port και προωθεί συνδέσεις, είναι πολύ γρήγορος και απλός. Ο L7 διαβάζει HTTP: μπορεί να δρομολογήσει ανά path/host/header, να τερματίσει TLS, να κάνει caching, auth ή rate limiting. L4 για τεράστιο όγκο ή μη-HTTP πρωτόκολλα· L7 όταν χρειάζεσαι έξυπνο routing ή microservices πίσω από ένα endpoint. Συχνά: L4 μπροστά από L7.

??? Πώς αποφεύγεις ο load balancer να είναι single point of failure;
Τρέχεις τουλάχιστον δύο, σε active–passive (κοινή virtual IP, heartbeats, failover — π.χ. keepalived/VRRP) ή active–active (πολλοί LBs πίσω από DNS ή anycast/ECMP). Στο cloud, οι managed LBs είναι ήδη κατανεμημένοι σε πολλά availability zones.

??? Ένας από τους servers σου έχει διπλάσιο p99 από τους άλλους, αλλά το round robin του στέλνει την ίδια κίνηση. Τι κάνεις;
Αλλάζω σε least connections ή least response time ώστε ο αργός server να λαμβάνει αυτόματα λιγότερη δουλειά, και ταυτόχρονα ερευνώ τη ρίζα (noisy neighbor, ελαττωματικό hardware, GC). Μπορώ προσωρινά να μειώσω το βάρος του ή να τον βγάλω από το pool (outlier detection).

??? Πώς κάνεις deploy νέας έκδοσης χωρίς downtime πίσω από έναν load balancer;
Rolling deploy με connection draining: βγάζεις έναν server από το pool, περιμένεις να τελειώσουν τα τρέχοντα requests, αναβαθμίζεις, τον επαναφέρεις μόλις περάσει το health check. Εναλλακτικά blue-green (δύο πλήρη pools, γρήγορη εναλλαγή και rollback) ή canary (μικρό ποσοστό κίνησης στη νέα έκδοση πρώτα).

@exercises
??? Τρεις servers, round robin, κάθε τρίτο request είναι βαρύ. Γιατί μπορεί όλα τα βαριά να καταλήγουν στον ίδιο server;
Γιατί η περίοδος του μοτίβου (3) ταυτίζεται με το μέγεθος του pool (3): το request #3, #6, #9… πηγαίνει πάντα στον ίδιο server. Το round robin μετρά requests, όχι δουλειά.

??? Ένα health check τρέχει κάθε 5 s και ο server αφαιρείται μετά από 3 αποτυχίες. Πόσος χρόνος (το πολύ) περνά μέχρι να σταματήσει να λαμβάνει κίνηση ένας νεκρός server;
Περίπου **15 δευτερόλεπτα** (3 × 5 s), συν τον χρόνο timeout κάθε ελέγχου. Σε αυτό το διάστημα, ένα μέρος των requests αποτυγχάνει — γι' αυτό βοηθούν και τα retries.

??? Θέλεις το `/api/*` να πηγαίνει σε μια ομάδα servers και το `/static/*` σε άλλη. Τι τύπο load balancer χρειάζεσαι;
Έναν **layer 7** load balancer, γιατί μόνο αυτός διαβάζει το HTTP path.

@cheat
- LB = **reverse proxy**: 1 διεύθυνση, pool από backends
- Αλγόριθμοι: **round robin** (ίσα requests), **least connections** (άνισα), weighted, IP/consistent hash, **power of two choices**
- **Health checks** → αφαίρεση νεκρών· προσοχή στα deep checks
- LB όχι SPOF: **active–passive + VIP + heartbeats** ή managed/multi-AZ
- **L4** (TCP, γρήγορο) vs **L7** (HTTP: paths, headers, TLS)
- **Draining** + rolling / blue-green / canary = zero downtime
