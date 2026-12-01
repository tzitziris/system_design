---
id: observability
el: Να ξέρεις τι συμβαίνει μέσα στο σύστημά σου
summary: Πώς βρίσκεις πού και γιατί κάτι πάει στραβά — metrics, SLOs, logs, distributed traces, χειρισμός incidents και post-mortems.
goals:
- Metrics με τη μέθοδο RED (και USE)
- Alerts σε SLOs και error budgets
- Δομημένα logs με request id
- Distributed tracing με OpenTelemetry
- Incidents: πρώτα μετριασμός, μετά blameless post-mortem
prereq: [timeouts-retries, latency-throughput]
---

@overview
Όλες οι τεχνικές αξιοπιστίας που είδαμε υποθέτουν κάτι κρυφό: ότι **ξέρεις** τι συμβαίνει. Σε ένα σύστημα με δεκάδες υπηρεσίες, χιλιάδες requests το δευτερόλεπτο και εξαρτήσεις από τρίτους, το «γιατί είναι αργό το checkout;» μπορεί να πάρει ώρες — ή λεπτά, αν έχεις επενδύσει σε **observability**. Το κεφάλαιο εξηγεί τους τρεις «πυλώνες» (metrics, logs, traces), πώς στήνεις alerts που αξίζουν να σε ξυπνήσουν, και πώς χειρίζεσαι και μαθαίνεις από ένα incident.

:::define Observability και monitoring
**Monitoring** είναι η παρακολούθηση γνωστών μετρικών και η ειδοποίηση όταν ξεφεύγουν. **Observability** είναι η ιδιότητα ενός συστήματος να μπορείς να καταλάβεις τι συμβαίνει μέσα του — ακόμα και για προβλήματα που δεν είχες προβλέψει — από τα σήματα που εκπέμπει (metrics, logs, traces).
:::

:::define Metrics, logs, traces
**Metrics**: αριθμητικές χρονοσειρές (requests/s, ποσοστό σφαλμάτων, latency). **Logs**: χρονοσφραγισμένα γεγονότα με λεπτομέρειες. **Traces**: η διαδρομή ενός request μέσα από όλες τις υπηρεσίες, ως δέντρο από **spans** με χρόνους.
:::

:::define SLI, SLO, error budget
**SLI** (Service Level Indicator): μια μέτρηση της εμπειρίας χρήστη (π.χ. ποσοστό checkouts κάτω από 1 s). **SLO** (Objective): ο στόχος για το SLI (π.χ. 99,9% σε 30 ημέρες). **Error budget**: το επιτρεπόμενο «κακό» ποσοστό (εδώ 0,1%) — όσο υπάρχει, βγάζεις features· όταν εξαντληθεί, προτεραιότητα η αξιοπιστία. Το **SLA** είναι η συμβατική δέσμευση προς τους πελάτες (συνήθως χαλαρότερη από το SLO).
:::

:::define Post-mortem
Ένα **post-mortem** είναι γραπτή ανάλυση μετά από incident: χρονολόγιο, επίπτωση, αιτία και ενέργειες ώστε να μην ξανασυμβεί. Είναι **blameless**: εξετάζει πώς το σύστημα επέτρεψε το λάθος, όχι ποιος το έκανε.
:::

@step 1 «Το checkout είναι αργό». Πού;
Τα tickets υποστήριξης στοιβάζονται: το checkout κρατά αρκετά δευτερόλεπτα. Ένα checkout αγγίζει το gateway, τις παραγγελίες, το απόθεμα, τις πληρωμές, μια βάση και ένα API απάτης τρίτου.

Εσύ μπορείς να δεις ένα request να περιμένει κάπου σε αυτό το διάγραμμα — η ομάδα όμως όχι. Η CPU κάθε server φαίνεται μια χαρά, και κανείς δεν ξέρει από πού να ξεκινήσει.
> Αν οι χρήστες βρίσκουν τα προβλήματα πριν από σένα, πετάς στα τυφλά.

@step 2 Metrics: αριθμοί στον χρόνο
Κάθε υπηρεσία καταγράφει λίγους αριθμούς για τα requests που χειρίζεται — η μέθοδος **RED**: **R**ate (requests/s), **E**rrors (ποσοστό αποτυχιών) και **D**uration (percentiles latency) — και τους στέλνει σε ένα time-series store με dashboards.

Τώρα η εικόνα είναι καθαρή: το απόθεμα και η βάση είναι γρήγορα· η αργή κίνηση βρίσκεται στη διαδρομή των πληρωμών.
> Συνηθισμένα stacks: Prometheus + Grafana, Datadog, CloudWatch. Μέτρα p99, όχι μόνο μέσους όρους. Το RED περιγράφει requests· για μηχανήματα, παρακολούθα **USE**: utilization, saturation, errors.

@step 3 Ειδοποίησε για ό,τι νιώθουν οι χρήστες
Μην ξυπνάς ανθρώπους για «CPU πάνω από 80%» — χτυπά συνέχεια και συχνά δεν σημαίνει τίποτα. Κάνε alert σε **συμπτώματα** που νιώθουν οι χρήστες.

Διάλεξε ένα **SLI** (π.χ. το ποσοστό των checkouts κάτω από 1 s), όρισε έναν στόχο **SLO** (99,9%), και κάνε alert όταν «καις» το υπόλοιπο **error budget** πολύ γρήγορα.
> Ένα error budget μετατρέπει την αξιοπιστία σε κοινό αριθμό: όσο κρατά, βγάζεις features· όταν τελειώσει, πρώτα διορθώνεις την αξιοπιστία.

@step 4 Logs: η ιστορία, γραμμή-γραμμή
Τα metrics λένε **πού**· τα logs λένε **τι** συνέβη. Κάθε υπηρεσία γράφει χρονοσφραγισμένα γεγονότα — αλλά με χιλιάδες requests το δευτερόλεπτο, οι γραμμές από διαφορετικά requests μπλέκονται σε θόρυβο.

Το κόλπο: δώσε σε κάθε request ένα **id** στο gateway, μετέφερέ το παντού, και συμπεριέλαβέ το σε κάθε γραμμή log. Φίλτραρε με ένα id και παίρνεις την ιστορία ενός request.
> Γράφε **δομημένα logs σε JSON**, όχι ελεύθερο κείμενο — ώστε να φιλτράρεις με request id, χρήστη, υπηρεσία ή status.

@step 5 Traces: ακολούθησε ένα request παντού
Ένα **distributed trace** καταγράφει κάθε «hop» ενός request ως ένα **span** με χρόνο έναρξης και διάρκεια, όλα ενωμένα με το ίδιο **trace id**. Σχεδιασμένο ως «καταρράκτης» (waterfall), δείχνει ακριβώς πού πηγαίνει ο χρόνος.

Ακολούθησε το μωβ request: τα 2,1 από τα 2,4 δευτερόλεπτά του ξοδεύονται περιμένοντας το API απάτης του τρίτου.
> Εργαλεία: **OpenTelemetry** για συλλογή, Jaeger, Tempo, Honeycomb ή Datadog για εξερεύνηση. Κάνε instrumentation μία φορά, χρησιμοποίησέ το παντού.

@step 6 Διόρθωσέ το, μετά απόδειξέ το
Με γνωστή την αιτία, η διόρθωση είναι γρήγορη: κάλεσε το API απάτης με timeout 300 ms, κράτα σε cache τα πρόσφατα scores, και εξέτασε τις σπάνιες αργές περιπτώσεις αργότερα.

Τα ίδια dashboards αποδεικνύουν ότι δούλεψε: το p99 πέφτει από 2,4 s σε 310 ms, και το alert του SLO σβήνει. Συνολικός χρόνος από την ειδοποίηση μέχρι την αιτία: λεπτά, όχι ώρες.
> Τα metrics σου λένε ότι κάτι πάει στραβά, τα traces δείχνουν πού, τα logs εξηγούν γιατί. Χρειάζεσαι και τα τρία.

@step 7 Περίπτωση: 3 τα ξημερώματα — τα σφάλματα εκτινάσσονται
Ο pager χτυπά: τα σφάλματα checkout πήγαν από 0,1% σε 6% στις 03:12. Στο dashboard ένοχο φαίνεται το απόθεμα. Το log των deploys δείχνει μια αλλαγή ρυθμίσεων στο απόθεμα στις 03:10.

Η καλή πρακτική είναι **πρώτα ο μετριασμός**: γύρισε πίσω την αλλαγή (rollback) και επανάφερε την υπηρεσία, και ερεύνησε τη βαθύτερη αιτία μετά — όχι το αντίστροφο.
> Βάλε τα deploys και τις αλλαγές ρυθμίσεων στα dashboards σου ως σημάδια. Το «τι άλλαξε;» είναι η πρώτη ερώτηση σχεδόν σε κάθε incident.

@step 8 Μάθε από αυτό: το post-mortem
Μετά το incident, η ομάδα γράφει ένα **post-mortem**: χρονολόγιο, επίπτωση, βαθύτερη αιτία και τις ενέργειες που θα εμποδίσουν να ξανασυμβεί.

Είναι **blameless** — το ερώτημα είναι πώς το σύστημα άφησε ένα λάθος να περάσει, όχι ποιος το έκανε. Εδώ: οι αλλαγές ρυθμίσεων περνούν πλέον από το ίδιο canary rollout με τον κώδικα.
> Κάθε incident είναι ακριβά δεδομένα εκπαίδευσης. Οι ομάδες που γράφουν καλά post-mortems κάνουν το ίδιο λάθος πολύ σπανιότερα.

@step 9 Ανακεφαλαίωση
- Τα **metrics** (rate, errors, duration) δείχνουν πού πονάει.
- Κάνε alert σε **SLOs** — ό,τι νιώθουν οι χρήστες — όχι σε σκέτη CPU.
- Τα **logs** με request id λένε την ιστορία ενός request.
- Τα **traces** ακολουθούν ένα request σε κάθε υπηρεσία.
- Σε ένα incident, **πρώτα μετριασμός**· μετά ένα **blameless post-mortem**.

Κάνε instrumentation πριν το χρειαστείς — το outage είναι η λάθος στιγμή για να προσθέσεις logging.
> Αυτό ολοκληρώνει το Reliability. Επόμενο μέρος: **Architecture** — ξεκινώντας με monolith ή microservices.

@deep
## Οι τρεις πυλώνες σε σύγκριση

| | Metrics | Logs | Traces |
|---|---|---|---|
| Τι είναι | Αριθμοί στον χρόνο | Γεγονότα με λεπτομέρειες | Διαδρομή ενός request |
| Απαντά | «Πόσο; Πού πονάει;» | «Τι ακριβώς έγινε;» | «Πού πήγε ο χρόνος;» |
| Κόστος αποθήκευσης | Χαμηλό (συγκεντρωτικά) | Υψηλό (όγκος) | Μέτριο (με sampling) |
| Cardinality | Προσοχή σε πολλές ετικέτες | Υψηλή | Υψηλή |
| Εργαλεία | Prometheus, Grafana, Datadog | ELK/OpenSearch, Loki, Splunk | Jaeger, Tempo, Honeycomb, X-Ray |
| Για alerts | ✓ (SLOs) | Σπάνια | Όχι άμεσα |

```dg Η ροή της τηλεμετρίας: κάθε υπηρεσία εκπέμπει metrics, logs και traces (με κοινό trace id) μέσω OpenTelemetry collector σε αντίστοιχα backends· τα alerts βασίζονται σε SLOs.
n gw block:orange:network -14,-12 "Gateway" sub="δίνει trace id"
n ord block:blue:cart -4,-12 "Orders"
n pay block:blue:creditCard 6,-12 "Payments"
n fr block:slate:shield 15,-12 "Fraud API" sub="3rd party" hot
n col block:yellow:activity 0,-1 "OTel Collector"
n met db:purple -10,9 "Metrics" sub="Prometheus"
n log db:purple 0,9 "Logs" sub="Loki / ELK"
n tr db:purple 10,9 "Traces" sub="Tempo / Jaeger"
n al block:green:bell -10,17 "Alerts" sub="SLO burn rate"
l gw ord kind=req heads=both
l ord pay kind=req heads=both
l pay fr kind=slow heads=both label="2,1 s"
l gw col style=dashed elbowv
l ord col style=dashed elbowv
l pay col style=dashed elbowv
l col met elbowv kind=msg
l col log kind=msg
l col tr elbowv kind=msg
l met al kind=msg
```

## RED και USE

| Μέθοδος | Για | Μετρικές |
|---|---|---|
| **RED** | Υπηρεσίες / requests | **R**ate, **E**rrors, **D**uration (p50/p95/p99) |
| **USE** | Πόροι (CPU, δίσκος, δίκτυο, pools) | **U**tilization, **S**aturation (ουρές), **E**rrors |
| **Four golden signals** (Google SRE) | Υπηρεσίες | Latency, traffic, errors, saturation |

## Alerts σε SLOs με burn rate

:::math Error budget και burn rate
SLO 99,9% σε 30 ημέρες → error budget = 0,1% × 30 × 24 × 60 ≈ **43 λεπτά** «κακής» λειτουργίας τον μήνα. Αν αυτή τη στιγμή το 2% των requests αποτυγχάνει, το «καις» με ρυθμό 2% ÷ 0,1% = **20×** — όλο το μηνιαίο budget σε ~36 ώρες. Ένα τυπικό σχήμα: **page** αν burn rate > 14× για 1 ώρα (καίγεται 2% του budget την ώρα), **ticket** αν > 1× για 3 ημέρες.
:::

## Πώς λειτουργεί ένα trace (βήμα-βήμα)

1. Το gateway δημιουργεί **trace id** και ένα root **span**.
2. Κάθε κλήση προς άλλη υπηρεσία μεταφέρει το trace id και το parent span id σε headers (πρότυπο **W3C Trace Context**: `traceparent`).
3. Κάθε υπηρεσία ανοίγει δικό της span (όνομα, χρόνος έναρξης/λήξης, attributes όπως status, endpoint).
4. Τα spans στέλνονται (συνήθως ασύγχρονα) σε collector· συχνά με **sampling** (π.χ. 1% των requests + όλα τα αργά/αποτυχημένα — tail-based sampling).
5. Το backend συναρμολογεί το δέντρο και το δείχνει ως waterfall.

:::analogy Ο γιατρός
Τα **metrics** είναι τα ζωτικά σημεία: πίεση, θερμοκρασία, σφυγμοί — δείχνουν ότι κάτι δεν πάει καλά. Το **trace** είναι η αξονική που δείχνει πού ακριβώς είναι το πρόβλημα. Τα **logs** είναι το ιστορικό του ασθενούς — τι έφαγε, τι φάρμακα πήρε, πότε. Το **SLO** είναι η συμφωνία «ο ασθενής πρέπει να μπορεί να περπατά» — όχι «η θερμοκρασία να είναι ακριβώς 36,6». Και στα επείγοντα, πρώτα σταθεροποιείς τον ασθενή (μετριασμός), μετά ψάχνεις τη διάγνωση (root cause).
:::

:::example Από πραγματικά συστήματα
- Η **Google** καθιέρωσε τα SLOs και τα error budgets με τη φιλοσοφία **SRE** (Site Reliability Engineering) και το Dapper, πρόγονο των σύγχρονων distributed tracers.
- Το **OpenTelemetry** (CNCF) είναι πλέον το πρότυπο instrumentation για metrics, logs και traces, ανεξάρτητα από τον πάροχο.
- Εταιρείες όπως η **Google**, η **Cloudflare** και η **GitLab** δημοσιεύουν δημόσια blameless post-mortems μεγάλων incidents.
- Το **Honeycomb** προώθησε την ιδέα των «wide events» με υψηλή cardinality για εξερεύνηση άγνωστων προβλημάτων.
:::

## Πλεονεκτήματα και κόστη

| Πλεονεκτήματα | Κόστη |
|---|---|
| Ανίχνευση πριν από τους χρήστες | Κόστος αποθήκευσης (ειδικά logs) |
| Γρήγορος εντοπισμός αιτίας (MTTR ↓) | Overhead instrumentation |
| Αντικειμενικές αποφάσεις (SLOs, error budgets) | Alert fatigue αν είναι κακοσχεδιασμένα |
| Απόδειξη ότι μια διόρθωση δούλεψε | Ευαίσθητα δεδομένα σε logs (PII) |

## Συνηθισμένα λάθη και παρανοήσεις

:::mistake Alerts σε αιτίες αντί για συμπτώματα
«CPU > 80%», «δίσκος > 70%» χτυπούν συνεχώς χωρίς επίπτωση στον χρήστη → οι άνθρωποι μαθαίνουν να τα αγνοούν. Page μόνο για ό,τι επηρεάζει χρήστες (SLO)· τα υπόλοιπα σε tickets/dashboards.
:::

:::mistake Μέσοι όροι στα dashboards
Ο μέσος όρος κρύβει την ουρά (βλ. Latency & Throughput). Δείχνε p50/p95/p99 και ποσοστά σφαλμάτων.
:::

:::mistake Υψηλή cardinality στα metrics
Μια ετικέτα `user_id` σε ένα metric δημιουργεί εκατομμύρια χρονοσειρές και ρίχνει το Prometheus. Οι λεπτομέρειες ανά χρήστη ανήκουν σε logs/traces.
:::

:::mistake Προσωπικά δεδομένα και μυστικά στα logs
Κωδικοί, tokens, αριθμοί καρτών ή emails στα logs είναι διαρροή και πρόβλημα GDPR. Φιλτράρισμα/masking στη συλλογή.
:::

:::mistake Ψάχνεις τη βαθύτερη αιτία ενώ οι χρήστες υποφέρουν
Στα incidents πρώτα **μετριασμός** (rollback, failover, απενεργοποίηση feature flag), μετά ανάλυση.
:::

## Ο χειρισμός ενός incident (βήμα-βήμα)

1. **Ανίχνευση:** alert σε SLO (ή αναφορά χρηστών).
2. **Αναγνώριση & ρόλοι:** incident commander, επικοινωνία, χειριστές.
3. **Μετριασμός:** «τι άλλαξε;» → rollback/flag off/failover/load shedding.
4. **Επικοινωνία:** status page, εσωτερικά κανάλια.
5. **Επίλυση & παρακολούθηση:** επιβεβαίωση από τα metrics.
6. **Post-mortem (blameless):** χρονολόγιο, επίπτωση, αιτίες, ενέργειες με υπεύθυνους και προθεσμίες.

@remember
- **Metrics** = πού (RED για requests, USE για πόρους) · **Traces** = πού πήγε ο χρόνος · **Logs** = διαγνωστικό πλαίσιο για το τι παρατηρήθηκε.
- Χρησιμοποίησε **SLO burn rate** για paging λόγω επίπτωσης στον χρήστη. CPU, queues και saturation βοηθούν στη διάγνωση και στον προγραμματισμό χωρητικότητας.
- **Request/trace id** από το gateway σε κάθε log και κλήση· **δομημένα (JSON) logs**.
- **OpenTelemetry** + W3C Trace Context· sampling για κόστος.
- Δείχνε **percentiles** και **deploy markers** στα dashboards.
- Incident: **πρώτα μετριασμός**, μετά root cause· **blameless post-mortem** με ενέργειες.
- Instrument **πριν** το χρειαστείς.

@interview
??? Ένας χρήστης λέει ότι το checkout είναι αργό. Πώς το διερευνάς;
Κοιτάζω τα RED metrics του checkout endpoint (p99, error rate) και αν υπάρχει πρόσφατο deploy/αλλαγή ρυθμίσεων στα markers· εντοπίζω ποια υπηρεσία στη διαδρομή έχει αυξημένη latency· ανοίγω traces αργών requests (ή φιλτράρω με το request id του χρήστη) για να δω ποιο span κυριαρχεί· στα logs εκείνης της υπηρεσίας για το ίδιο trace id βλέπω σφάλματα/timeouts. Μετριάζω (rollback, timeout/fallback), επιβεβαιώνω από τα dashboards, και γράφω post-mortem.

??? Τι είναι SLI, SLO και error budget; Πώς τα χρησιμοποιείς για alerts;
SLI είναι μια μέτρηση της εμπειρίας χρήστη (π.χ. % requests < 300 ms και επιτυχημένα)· SLO ο στόχος (99,9%/30 ημέρες)· error budget το επιτρεπόμενο ποσοστό αποτυχίας (0,1%). Alerts με burn rate: page όταν το budget καίγεται γρήγορα (π.χ. 14× για 1 ώρα), ticket για αργή φθορά. Το budget καθοδηγεί αποφάσεις: όσο υπάρχει, releases· όταν εξαντληθεί, πάγωμα features και έργα αξιοπιστίας.

??? Πώς λειτουργεί το distributed tracing σε ένα σύστημα microservices;
Το πρώτο σημείο εισόδου δημιουργεί trace id· κάθε υπηρεσία μεταφέρει το context (traceparent header) στις κλήσεις της και δημιουργεί spans με χρόνους και attributes· τα spans στέλνονται σε collector (OpenTelemetry) και αποθηκεύονται σε backend (Jaeger/Tempo), που τα συνθέτει σε waterfall. Χρησιμοποιείται sampling (head ή tail-based) για να ελεγχθεί το κόστος, κρατώντας όλα τα αργά/αποτυχημένα traces.

@exercises
??? SLO 99,95% σε 30 ημέρες. Πόσα λεπτά «κακής» λειτουργίας επιτρέπονται; Αν το 1% των requests αποτυγχάνει τώρα, ποιο είναι το burn rate;
0,05% × 43.200 λεπτά ≈ **21,6 λεπτά**. Burn rate = 1% ÷ 0,05% = **20×**.

??? Ποια σήματα (metrics/logs/traces) χρησιμοποιείς για: (α) «αυξήθηκαν τα σφάλματα;», (β) «ποια υπηρεσία καθυστερεί αυτό το request;», (γ) «τι exception πέταξε η υπηρεσία;»
(α) **metrics**, (β) **traces**, (γ) **logs**.

??? Γιατί είναι κακή ιδέα να βάλεις `user_id` ως ετικέτα σε ένα Prometheus metric;
Γιατί δημιουργεί **μία χρονοσειρά ανά χρήστη** (υψηλή cardinality) — εκατομμύρια σειρές που εξαντλούν μνήμη/αποθήκευση. Οι λεπτομέρειες ανά χρήστη ανήκουν σε logs/traces.

@cheat
| Σήμα | Απαντά |
|---|---|
| Metrics | κάτι πάει στραβά; πού; |
| Traces | πού πήγε ο χρόνος |
| Logs | γιατί (λεπτομέρειες) |
- **RED** (rate, errors, duration) για services · **USE** για πόρους · p99, όχι μέσος όρος
- Alerts σε **SLO** + **error budget** + **burn rate** · όχι «CPU > 80%»
- **Request/trace id** παντού · JSON logs · **OpenTelemetry** · sampling
- Deploy markers: «τι άλλαξε;»
- Incident: **mitigate first** → root cause → **blameless post-mortem**
