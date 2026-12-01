---
id: service-discovery
el: Πώς βρίσκουν οι υπηρεσίες η μία την άλλη
summary: Πώς βρίσκει μια υπηρεσία την άλλη όταν τα instances έρχονται και φεύγουν — registries, DNS, readiness, service mesh και API gateways.
goals:
- Γιατί οι στατικές διευθύνσεις γίνονται ανακριβείς
- Service registry, heartbeats και DNS
- Client-side και server-side discovery
- Readiness, slow start και draining
- Ανθεκτικότητα του service registry
- Service mesh και API gateways
prereq: [microservices, load-balancing, consensus]
---

@overview
Σε έναν monolith, το «κάλεσε τις πληρωμές» είναι μια κλήση συνάρτησης. Με microservices και autoscaling, η υπηρεσία πληρωμών είναι **ένα κινούμενο σύνολο** από instances που αλλάζουν διευθύνσεις πολλές φορές την ημέρα. Το **service discovery** απαντά στο ερώτημα «πού είναι αυτή τη στιγμή η υπηρεσία Χ;». Γύρω του χτίζονται το **service mesh** (κοινή «υδραυλική» για κάθε κλήση ανάμεσα σε υπηρεσίες) και το **API gateway** (η εξώπορτα για τους εξωτερικούς clients).

:::define Service discovery και service registry
**Service discovery** είναι ο μηχανισμός με τον οποίο μια υπηρεσία βρίσκει τις τρέχουσες διευθύνσεις (instances) μιας άλλης. Ένα **service registry** είναι η «τηλεφωνική ατζέντα»: κάθε instance εγγράφεται όταν ξεκινά και στέλνει heartbeats όσο ζει.
:::

:::define Liveness και readiness
**Liveness**: «ο process τρέχει» (αν όχι, επανεκκίνησέ τον). **Readiness**: «μπορεί να εξυπηρετήσει requests τώρα» (συνδέσεις βάσης ανοιχτές, caches ζεστές). Ένα instance λαμβάνει κίνηση μόνο όταν είναι ready.
:::

:::define Service mesh και sidecar
Ένα **service mesh** (Istio, Linkerd) βάζει έναν μικρό proxy — **sidecar** — δίπλα σε κάθε υπηρεσία. Οι sidecars χειρίζονται discovery, retries, timeouts, κρυπτογράφηση (mTLS) και metrics· ένα **control plane** τους στέλνει ρυθμίσεις.
:::

:::define BFF (Backend for Frontend)
Ένα **BFF** είναι ένα gateway/υπηρεσία φτιαγμένη για έναν συγκεκριμένο τύπο client (mobile, web, TV), που συνθέτει και διαμορφώνει απαντήσεις για τις ανάγκες του.
:::

@step 1 Το Orders καλεί το Payments
Με microservices, το Orders χρειάζεται να καλεί το Payments. Ο απλούστερος τρόπος: βάλε τις IP διευθύνσεις των servers πληρωμών στο config file του Orders και μοίραζε τις κλήσεις ανάμεσά τους.

Δουλεύει — αρκεί αυτά τα δύο μηχανήματα να μην αλλάξουν ποτέ.
> Σε έναν monolith αυτό το ερώτημα δεν υπάρχει: το «κάλεσε τις πληρωμές» είναι μια κλήση συνάρτησης στο ίδιο process.

@step 2 Τα instances έρχονται και φεύγουν
Στο cloud, οι servers είναι «κοπάδι»: ο autoscaler τους προσθέτει και τους αφαιρεί, τα deploys τους αντικαθιστούν, όσοι καταρρέουν αλλάζονται. Το instance 10.0.3.7 μόλις αντικαταστάθηκε από ένα νέο στο 10.0.5.21.

Το Orders έχει ακόμα την παλιά λίστα. Οι μισές κλήσεις του πηγαίνουν σε μια διεύθυνση όπου δεν απαντά τίποτα, ενώ το νέο instance κάθεται άεργο.
> Κάθε διεύθυνση γραμμένη σε config μπαγιατεύει. Σε ένα σύστημα με autoscaling αυτό μπορεί να συμβαίνει πολλές φορές την ημέρα.

@step 3 Ένα service registry
Κάθε instance **εγγράφεται** σε ένα **service registry** όταν ξεκινά, και μετά συνεχίζει να στέλνει **heartbeats** (τα πράσινα pings). Το Orders ρωτά το registry «πού είναι το payments;» και παίρνει την τρέχουσα λίστα.

Δημοφιλή registries: Consul, etcd, ZooKeeper, Eureka — και το Kubernetes, που το κάνει αυτόματα για κάθε υπηρεσία.
> Το Orders κρατά τη λίστα σε cache για λίγα δευτερόλεπτα αντί να ρωτά σε κάθε κλήση — το registry δεν πρέπει να γίνει bottleneck.

@step 4 Τα instances μπαίνουν και φεύγουν μόνα τους
Τώρα η «ανακύκλωση» είναι αβλαβής. Ένα νέο instance (10.0.6.4) ξεκινά, εγγράφεται και παίρνει κίνηση μέσα σε δευτερόλεπτα. Το instance 10.0.5.21 κολλάει: χάνει τρία heartbeats, και το registry το αφαιρεί.

Κανείς δεν πείραξε κανένα config file.
> Τα heartbeats μετατρέπουν το «είναι ζωντανό;» σε δεδομένα πάνω στα οποία μπορεί να δράσει το registry — η ίδια ιδέα με τα health checks του load balancer.

@step 5 Client-side ή server-side;
**Client-side discovery**: το Orders παίρνει μόνο του τη λίστα και διαλέγει instance (round robin, λιγότερο φορτωμένο). Κανένα επιπλέον hop, αλλά κάθε client χρειάζεται αυτή τη λογική.

**Server-side discovery**: το Orders καλεί ένα σταθερό όνομα, και ένας εσωτερικός load balancer — ή ένα Kubernetes Service — βρίσκει τα instances και προωθεί την κλήση. Οι clients μένουν απλοί.
> Το Kubernetes δίνει σε κάθε υπηρεσία ένα σταθερό όνομα και μια virtual IP· οι περισσότερες ομάδες δεν βλέπουν ποτέ το registry.

@step 6 Discovery μέσω DNS
Το registry μπορεί επίσης να απαντά μέσω απλού **DNS**: η αναζήτηση του `payments.internal` επιστρέφει τις IP των υγιών instances. Κάθε γλώσσα και εργαλείο ήδη «μιλά» DNS.

Η παγίδα είναι το caching: clients και βιβλιοθήκες μπορεί να κρατούν μια απάντηση για όλο το TTL της (ή περισσότερο), καλώντας ακόμα ένα instance που έχει φύγει. Κράτα τα TTL μικρά και κάνε retry σε σφάλματα σύνδεσης.
> Κάποια runtimes κρατούν τις απαντήσεις DNS σε cache για πάντα από προεπιλογή. Έλεγξε το δικό σου πριν βασιστείς σε DNS discovery.

@step 7 Περίπτωση: κίνηση πριν είναι έτοιμο
Ένα νέο instance εγγράφεται τη στιγμή που ξεκινά ο process του — πριν ανοίξει συνδέσεις στη βάση ή «ζεστάνει» τις caches του. Το registry δίνει αμέσως τη διεύθυνσή του, παίρνει πλήρες μερίδιο κίνησης, και για 30 δευτερόλεπτα το ένα τρίτο των κλήσεων πληρωμών κάνει timeout.

Το να είσαι ζωντανός δεν είναι το ίδιο με το να είσαι έτοιμος.
> Τα «κρύα» ξεκινήματα είναι χειρότερα αμέσως μετά από deploys και autoscaling — ακριβώς όταν η κίνηση ήδη μετακινείται.

@step 8 Readiness, slow start και draining
Ξεχώρισε δύο ελέγχους: **liveness** («ο process τρέχει») και **readiness** («μπορεί να εξυπηρετήσει requests τώρα»). Ένα instance μπαίνει στη λίστα μόνο αφού περάσει τον έλεγχο readiness, και οι balancers ανεβάζουν το μερίδιό του σταδιακά — **slow start**.

Το κλείσιμο είναι η καθρεφτική εικόνα: πρώτα διαγραφή από το registry, αναμονή να τελειώσουν τα requests σε εξέλιξη (**draining**), μετά τερματισμός.
> Το Kubernetes τα έχει ενσωματωμένα: `readinessProbe`, `livenessProbe`, και ένα `preStop` hook μαζί με grace period για το draining.

@step 9 Κι αν πέσει το registry;
Τα πάντα εξαρτώνται πλέον από το registry, άρα δεν μπορεί να είναι single point of failure. Δύο πράγματα σε σώζουν. Οι καλούντες κρατούν σε cache την τελευταία γνωστή λίστα, οπότε η κίνηση συνεχίζει να ρέει ακόμα κι όταν το registry είναι απρόσιτο — απλώς δεν βλέπουν αλλαγές για λίγο.

Και το registry τρέχει ως μικρό cluster 3 ή 5 κόμβων που συμφωνούν με ψηφοφορία πλειοψηφίας (Raft στο etcd και στο Consul, ZAB — συγγενή του Paxos — στο ZooKeeper). Η απώλεια ενός κόμβου — ή ακόμα και δύο στους πέντε — δεν αλλάζει τίποτα.
> Τα etcd, Consul και ZooKeeper είναι όλα clusters consensus. Τα περιττά μεγέθη μετρούν: 3 κόμβοι αντέχουν 1 αποτυχία, 5 αντέχουν 2.

@step 10 Κάθε ομάδα ξαναχτίζει την ίδια «υδραυλική»
Το discovery είναι μόνο η αρχή. Κάθε κλήση ανάμεσα σε υπηρεσίες χρειάζεται επίσης timeouts, retries, circuit breakers, κρυπτογράφηση και metrics.

Με υπηρεσίες σε Java, Go, Python και Node, κάθε ομάδα γράφει τη δική της εκδοχή όλων αυτών — με τα δικά της bugs, και τις δικές της προεπιλογές.
> Πέντε υλοποιήσεις λογικής retry σημαίνουν πέντε διαφορετικές συμπεριφορές κατά τη διάρκεια ενός outage.

@step 11 Ένα service mesh: το κάνουν οι sidecars
Ένα **service mesh** (Istio, Linkerd) τρέχει έναν μικρό proxy — ένα **sidecar** — δίπλα σε κάθε υπηρεσία. Κάθε υπηρεσία μιλά απλώς με τον τοπικό της sidecar· οι sidecars βρίσκουν instances, κάνουν retry, timeout, κρυπτογραφούν (**mTLS**) και αναφέρουν metrics.

Ένα **control plane** στέλνει τα τρέχοντα instances και τις πολιτικές σε κάθε sidecar. Η «υδραυλική» γράφεται μία φορά, σε ένα σημείο.
> Ένα mesh προσθέτει latency (δύο επιπλέον τοπικά hops) και πραγματική λειτουργική πολυπλοκότητα. Αξίζει με πολλές υπηρεσίες· είναι υπερβολή για μια χούφτα.

@step 12 Στην άκρη: ένα API gateway
Το discovery χειρίζεται τις κλήσεις ανάμεσα σε υπηρεσίες. Για τους εξωτερικούς clients — εφαρμογές και browsers — ένα **API gateway** είναι η μοναδική εξώπορτα: κάνει authentication στα requests, εφαρμόζει rate limits, τερματίζει το TLS και δρομολογεί κάθε path στη σωστή υπηρεσία.

Οι clients δεν μαθαίνουν ποτέ την εσωτερική σου διάταξη, οπότε μπορείς να χωρίζεις, να ενώνεις ή να μετακινείς υπηρεσίες ελεύθερα.
> Διαφορετικοί clients συχνά παίρνουν δικό τους gateway — ένα **backend-for-frontend (BFF)** — που διαμορφώνει τις απαντήσεις για mobile ή web.

@step 13 Ανακεφαλαίωση
- Οι **«καρφωμένες» διευθύνσεις** μπαγιατεύουν καθώς τα instances έρχονται και φεύγουν.
- Ένα **registry με heartbeats** (ή DNS) κρατά τη λίστα ενημερωμένη.
- Βάζε instances στη λίστα μόνο όταν είναι **ready**· διάγραψε και κάνε **drain** πριν τα σταματήσεις.
- Το discovery μπορεί να ζει στον client, σε έναν proxy ή σε έναν **sidecar** του mesh.
- Ένα **API gateway** είναι η μία εξώπορτα για τους εξωτερικούς clients.
> Επόμενο: **Sagas** — πώς μένουν συνεπή τα δεδομένα όταν μία ενέργεια απλώνεται σε πολλές υπηρεσίες.

@deep
## Οι τρόποι discovery σε σύγκριση

| Τρόπος | Πώς | Πλεονεκτήματα | Μειονεκτήματα | Παραδείγματα |
|---|---|---|---|---|
| Στατικό config | IPs σε αρχείο | Απλό | Μπαγιατεύει, χειροκίνητο | Μικρά/σταθερά συστήματα |
| **Client-side** | Ο client ρωτά το registry, διαλέγει instance | Κανένα επιπλέον hop, έξυπνο balancing | Λογική σε κάθε client/γλώσσα | Eureka + Ribbon, gRPC με xDS |
| **Server-side** | Σταθερό όνομα → εσωτερικός LB | Απλοί clients | Επιπλέον hop, ο LB πρέπει να είναι HA | AWS internal ALB, Kubernetes Service |
| **DNS** | Το όνομα επιστρέφει τις IPs | Παγκόσμια υποστήριξη | Caching/TTL, χωρίς βάρη/health λεπτομέρειες | Consul DNS, CoreDNS |
| **Service mesh** | Sidecar proxy ανά υπηρεσία | Ενιαία πολιτική, mTLS, metrics | Πολυπλοκότητα, latency | Istio, Linkerd, Consul Connect |

```dg Service mesh: κάθε υπηρεσία μιλά μόνο με τον τοπικό της sidecar· οι sidecars βρίσκουν instances, κάνουν retries/timeouts/mTLS και στέλνουν metrics. Το control plane τους ενημερώνει· το registry είναι cluster consensus.
n gw block:orange:route -14,-12 "API gateway" sub="auth, rate limit, TLS"
n ord block:blue:cart -6,-2 "Orders"
n s1 block:orange:network -6,6 "sidecar"
n pay block:blue:creditCard 8,-2 "Payments"
n s2 block:orange:network 8,6 "sidecar"
n cp block:purple:settings 1,-12 "Control plane" sub="policies, endpoints"
n reg db:purple 12,-12 "Registry" sub="etcd · 3 nodes · Raft"
l gw ord elbow kind=req
l ord s1 kind=req heads=both
l s1 s2 kind=req heads=both label="mTLS · retries · timeouts"
l s2 pay kind=req heads=both
l cp s1 style=dashed via=-12,-12;-12,6
l cp s2 style=dashed via=16,-6;16,6
l reg cp style=dashed
```

## Η ζωή ενός instance (βήμα-βήμα)

1. **Εκκίνηση:** ο process ξεκινά· το **liveness** probe αρχίζει να περνά.
2. **Προθέρμανση:** ανοίγει συνδέσεις στη βάση, φορτώνει ρυθμίσεις, ζεσταίνει caches.
3. **Ready:** το **readiness** probe περνά → εγγραφή/εμφάνιση στη λίστα.
4. **Slow start:** ο balancer του δίνει σταδιακά αυξανόμενο μερίδιο.
5. **Λειτουργία:** heartbeats· αν αποτύχουν N συνεχόμενα, αφαιρείται.
6. **Τερματισμός (SIGTERM):** readiness → false / διαγραφή, **draining** των τρεχόντων requests, κλείσιμο συνδέσεων, έξοδος μέσα στο grace period.

:::analogy Η ρεσεψιόν του ξενοδοχείου
Το **registry** είναι η ρεσεψιόν που ξέρει σε ποιο δωμάτιο μένει κάθε επισκέπτης σήμερα — οι επισκέπτες (instances) κάνουν check-in (εγγραφή), περνούν κάθε τόσο από τη ρεσεψιόν (heartbeat), και αν χαθούν για μέρες, το δωμάτιο ελευθερώνεται. Το **readiness** είναι το «το δωμάτιο είναι καθαρό και έτοιμο» — όχι απλώς «ο επισκέπτης έφτασε». Το **API gateway** είναι η κεντρική είσοδος με τον πορτιέρη που ελέγχει ποιος μπαίνει. Και ο **sidecar** είναι ο προσωπικός βοηθός κάθε επισκέπτη, που ξέρει πού είναι όλα και κανονίζει τα πάντα με τον ίδιο τρόπο για όλους.
:::

:::example Από πραγματικά συστήματα
- Το **Kubernetes** κάνει discovery αυτόματα: κάθε `Service` παίρνει DNS όνομα και virtual IP, και το `kube-proxy` (ή το eBPF του Cilium) δρομολογεί στα ready pods.
- Η **Netflix** δημοσίευσε το **Eureka** (registry) και το **Zuul** (API gateway) ως μέρος του Netflix OSS.
- Το **Envoy** (από τη Lyft) είναι ο proxy πίσω από το Istio και πολλά API gateways· το **xDS API** του έγινε de facto πρότυπο για τη διανομή endpoints και πολιτικών.
- Η **HashiCorp Consul** συνδυάζει registry, DNS interface, health checks και service mesh.
:::

## Πλεονεκτήματα και κόστη

| Πλεονεκτήματα | Κόστη |
|---|---|
| Αυτόματη προσαρμογή σε autoscaling/deploys | Το registry γίνεται κρίσιμη υποδομή (πρέπει να είναι HA) |
| Readiness/draining → deploys χωρίς σφάλματα | Caching → σύντομες ασυνέπειες |
| Mesh: ενιαία ασφάλεια (mTLS), metrics, retries | Mesh: latency, πόροι, πολυπλοκότητα λειτουργίας |
| Gateway: απόκρυψη εσωτερικής διάταξης, ενιαία auth/rate limiting | Gateway: ένα ακόμη hop, κίνδυνος να γίνει «monolith ρυθμίσεων» |

## Συνηθισμένα λάθη και παρανοήσεις

:::mistake Liveness probe που ελέγχει εξαρτήσεις
Αν το liveness αποτυγχάνει όταν η βάση αργεί, το Kubernetes επανεκκινεί όλα τα pods — κάνοντας τα πράγματα χειρότερα. Το liveness ελέγχει μόνο τον ίδιο τον process· οι εξαρτήσεις ανήκουν (με προσοχή) στο readiness.
:::

:::mistake Ξεχασμένο draining
Χωρίς preStop/draining, κάθε deploy και scale-in κόβει requests στη μέση.
:::

:::mistake DNS cache για πάντα
Ορισμένα runtimes (π.χ. παλαιότερες ρυθμίσεις της JVM) κρατούν τις απαντήσεις DNS επ' αόριστον — καλούν instances που έφυγαν πριν από ώρες.
:::

:::mistake Service mesh για τρεις υπηρεσίες
Το mesh αξίζει όταν έχεις πολλές υπηρεσίες και ομάδες. Για λίγες, μια καλή βιβλιοθήκη client και ένας εσωτερικός LB αρκούν.
:::

:::mistake Επιχειρησιακή λογική στο API gateway
Το gateway δρομολογεί, αυθεντικοποιεί και περιορίζει· όταν αρχίζει να περιέχει λογική προϊόντος, γίνεται νέο σημείο σύζευξης για όλες τις ομάδες.
:::

## Πότε τι

- **Λίγες, σταθερές υπηρεσίες:** εσωτερικός LB ή DNS.
- **Kubernetes:** τα ενσωματωμένα Services + probes· mesh μόνο αν χρειάζεσαι mTLS/πολιτικές σε κλίμακα.
- **Πολλές γλώσσες/ομάδες, αυστηρές απαιτήσεις ασφάλειας:** service mesh.
- **Εξωτερικοί clients:** πάντα ένα API gateway (και ίσως BFF ανά client).

@remember
- Στατικές διευθύνσεις **μπαγιατεύουν** με autoscaling/deploys.
- **Registry + heartbeats**: εγγραφή στην εκκίνηση, αφαίρεση όταν χαθούν heartbeats· οι clients κρατούν cache.
- **Client-side** (χωρίς hop, λογική στον client) vs **server-side** (σταθερό όνομα + LB) vs **DNS** (προσοχή στο TTL/caching).
- **Liveness ≠ readiness**· **slow start** για νέα instances· **deregister → drain → stop**.
- Αν το registry χρειάζεται συνεπείς ενημερώσεις, μπορεί να βασίζεται σε consensus. Οι clients χειρίζονται προσωρινά παλιές εγγραφές και αποτυχημένα endpoints.
- **Service mesh**: sidecars για discovery, retries, timeouts, **mTLS**, metrics — όταν οι υπηρεσίες είναι πολλές.
- **API gateway** (+ BFF) για εξωτερικούς clients: auth, rate limits, TLS, routing.

@interview
??? Πώς βρίσκουν οι υπηρεσίες η μία την άλλη σε ένα σύστημα με autoscaling;
Με service registry: κάθε instance εγγράφεται όταν γίνει ready και στέλνει heartbeats· οι καλούντες ρωτούν το registry (client-side discovery, με τοπική cache και load balancing) ή καλούν ένα σταθερό όνομα που αντιστοιχεί σε εσωτερικό load balancer/Kubernetes Service (server-side) ή χρησιμοποιούν DNS με μικρό TTL. Το registry τρέχει ως cluster consensus για διαθεσιμότητα. Readiness probes, slow start και draining εξασφαλίζουν ότι deploys και scaling δεν προκαλούν σφάλματα.

??? Ποια η διαφορά API gateway και service mesh;
Το API gateway είναι στην άκρη (north-south κίνηση): εξυπηρετεί εξωτερικούς clients με auth, rate limiting, TLS termination, routing και ίσως aggregation. Το service mesh αφορά την εσωτερική κίνηση ανάμεσα σε υπηρεσίες (east-west): sidecars που κάνουν discovery, retries, timeouts, circuit breaking, mTLS και telemetry ομοιόμορφα, ρυθμισμένα κεντρικά από ένα control plane. Συχνά συνυπάρχουν.

??? Τι είναι readiness και liveness probes και γιατί πρέπει να διαφέρουν;
Liveness: αν ο process είναι ζωντανός/όχι κολλημένος — αν αποτύχει, επανεκκίνηση. Readiness: αν μπορεί να εξυπηρετήσει κίνηση τώρα — αν αποτύχει, βγαίνει από τη λίστα (χωρίς επανεκκίνηση). Αν συγχέονται (π.χ. liveness που ελέγχει τη βάση), ένα πρόβλημα εξάρτησης προκαλεί μαζικές επανεκκινήσεις και cascading failure.

@exercises
??? Heartbeat κάθε 10 s, αφαίρεση μετά από 3 χαμένα heartbeats, και οι clients κρατούν τη λίστα σε cache για 15 s. Πόσος χρόνος το πολύ μέχρι να σταματήσει να λαμβάνει κίνηση ένα instance που «κόλλησε»;
Περίπου 30 s (registry) + 15 s (cache) ≈ **45 δευτερόλεπτα** — γι' αυτό χρειάζονται και retries/outlier detection στους clients.

??? Ένα νέο instance χρειάζεται 20 s για να ανοίξει συνδέσεις και να ζεστάνει την cache. Τι πρέπει να ρυθμίσεις ώστε να μην αποτυγχάνουν requests;
Ένα **readiness probe** που περνά μόνο μετά την προθέρμανση (και slow start στον balancer).

??? Γιατί ένα registry 4 κόμβων δεν είναι καλύτερο από ένα 3 κόμβων;
Επειδή η πλειοψηφία γίνεται 3, άρα αντέχει πάλι **μόνο 1 αποτυχία** — με ένα επιπλέον μηχάνημα που μπορεί να χαλάσει.

@cheat
- Στατικές IPs μπαγιατεύουν → **registry + heartbeats** (Consul, etcd, ZooKeeper, Eureka, K8s)
| Τρόπος | + | − |
|---|---|---|
| Client-side | χωρίς hop | λογική σε κάθε client |
| Server-side | απλοί clients | +1 hop |
| DNS | παντού | TTL/caching |
| Mesh | ενιαία πολιτική, mTLS | πολυπλοκότητα |
- **Liveness ≠ readiness** · slow start · **deregister → drain → stop**
- Registry = consensus cluster (3/5) + client cache
- **API gateway** (+BFF) για εξωτερικούς: auth, rate limit, TLS, routing
