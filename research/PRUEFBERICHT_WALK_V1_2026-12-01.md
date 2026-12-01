# Unabhängiger Prüfbericht WALK-V1 · 1. Dezember 2026

Manuskript von **konan108**, Prüfstand `17bfd41fdf803cc81d67b0151b2aed5d2331095d`. Diese Fassung rekonstruiert den vollständigen fachlichen Befund aus dem ursprünglichen Prüfprotokoll. Sie ist eine neu erstellte Markdown-Datei. Abschnitts- und Zeilenangaben beziehen sich auf das gepinnte Manuskript, sofern keine andere Datei genannt ist. Die SHA-256 des Prüfauftrags wurde vor der Prüfung bestätigt: `6418f86ee08204ced05e9dfb258ff3fafd1fa19a789a4b90d70b914f1cee3a3e`.

## Urteile P1 bis P9

| Punkt | Urteil | Ergebnis |
|---|---|---|
| P1 · Frequenzbild und Lemma 1 | bestätigt mit Anmerkung | Kommutator und Phasen stimmen. Die Matrixbeschreibung braucht eine Einschränkung auf Nichtnullfrequenzen. |
| P2 · Lemma 2 | Fehler | „Genau drei Nichtnulleinträge“ gilt in der Nullspalte nicht. Auf dem benötigten Unterraum ist die Aussage richtig, auch für zusammengesetztes Modul. |
| P3 · Escape | bestätigt | Hebung, Teilbarkeit und Randfälle stimmen. Bei Schwelle $d/16$ ist der optimale garantierte Trefferindex $m-2$. |
| P4 · Proposition 4 | bestätigt | Alle vier Schritte vollständig analytisch nachvollzogen. Dieselbe Konstante gilt für jedes $d\ge5$ mit $\gcd(d,6)=1$. |
| P5 · Korollar 5 und fairer Start | bestätigt mit Anmerkung | Restblock, Normierung und Abschneidefehler stimmen. Im Wahrscheinlichkeitskorollar $t=0$ festlegen. |
| P6 · Untere Schranke und typischer Cutoff | bestätigt mit Anmerkung | Siebkonstante, Restriktion auf $G$ und Bedingung $D<2H$ stimmen. Beide Dezimalwerte sind gerundet. |
| P7 · Festgewicht | bestätigt mit Anmerkung | Die Beweise in §6 tragen mit der Wahl $\theta=k/n$. Die Einführung und das Abstract brauchen die genauen Hypothesen des Entropieteils. |
| P8 · Neuheit und Vorarbeiten | Fehler | Die logarithmische Kontraktion verbessert Paper 255. Dessen Satz 2 enthält bereits ein Festgewichtsresultat. |
| P9 · Lean | bestätigt mit Anmerkung | Sechs Namen und Axiomlisten stimmen mit der CI-Ausgabe des Prüfcommits überein. Kein eigener lokaler Kernelneubau. |

## Mathematische Einzelprüfung

### P1–P2 · Kommutator und Matrix (§2, Z. 17–29)

Die Pullbacks erfüllen $U_0U_1 f(x)=f(B(A(x)))$. Da $B(A(x))-A(B(x))=1/4$, stimmt Lemma 1. Auf einem Charakter liefert $U_0$ die Frequenz $\xi/2$ und $U_1$ die Frequenz $3\xi/2$ mit Faktor $e_p(\xi/2)$. Die zwei gemischten Pfade landen bei $3\xi/4$ mit Phasen $e_p(\xi/2)$ und $e_p(\xi/4)$. Ihr Quotient ist $e_p(\xi/4)$ und ihre Summe hat mit den Zweiggewichten Betrag $2\theta(1-\theta)|\cos(\pi r/p)|$.

Die Differenzen zwischen den Zielmultiplikatoren $1,3,9$ sind $2,6,8$. Sie sind Einheiten modulo $d$ für $\gcd(d,6)=1$. Die drei Zielfrequenzen sind daher paarweise verschieden für jedes $\xi\ne0$, einschließlich Nicht-Einheiten $\xi$. Bei ungeradem $d$ verschwindet der gemischte Kosinus nicht. Die drei Quellen einer Nichtnullzeile $y$ sind $4y,4y/3,4y/9$. Ihre Beiträge summieren sich auf höchstens 1. Für $\xi=0$ gibt es nur den Skalar $\lambda=(1-\theta)+\theta e^{it}$ bzw. $\lambda^2$ in $P^2$. Bei $\theta=1/2,t=\pi$ verschwindet dieser Eintrag.

### P3 · Escape (§3, Z. 33–37)

Solange $|r_j|,|r_{j+1}|<d/16$, ist die durch $d$ teilbare Differenz $4r_{j+1}-3^{K_j}r_j$ betragsmäßig kleiner als $13d/16<d$. Sie ist also null. Die $m$ Übergänge von $r_0$ bis $r_m$ liefern $4^m r_m=3^{\sum_{j<m}K_j}r_0$. Wegen $\gcd(4,3)=1$ folgt $4^m\mid r_0$, im Widerspruch zu $0<|r_0|<d/16\le4^m$. Um auch bei erstmaligem Treffen an $r_m$ zu dämpfen, braucht der verwendete Block $m+1$ Paare, einschließlich des Zuges $K_m$.

| $p$ | $m=\lceil\log_4p\rceil$ | Indizes | $b=2(m+1)$ | Kleinster ganzzahliger Trefferbetrag |
|---:|---:|---|---:|---:|
| 5 | 2 | 0 bis 2 | 6 | 1 |
| 17 | 3 | 0 bis 3 | 8 | 2 |
| 61 | 3 | 0 bis 3 | 8 | 4 |
| 257 | 5 | 0 bis 5 | 12 | 17 |

Die Hebung genügt bereits für $h=\lceil\log_4(d/16)\rceil=m-2$ bei $d\ge5$. Falls $h\ge1$, zeigt $r_0=4^{h-1}<d/16$ mit ausschließlich $K_j=0$, dass $r_j=4^{h-1-j}$ noch für alle $j<h$ unter der Schwelle liegen kann. Bei $h=0$ trifft jeder Nichtnullstart sofort. Dies beweist die Optimalität des Endindex bei dieser Schwelle. Selbst $d/13$ wäre mit derselben strikten Hebungsungleichung zulässig. Eine optimale Schwelle wurde nicht bestimmt.

### P4 · Proposition 4 (§4, Z. 39–43)

1. **Eintragsdomination.** Auf $H_0$ sei $Q=|P^2|$ eintragsweise. Aus $|AB|\le |A||B|$ folgt $|P^{2(m+1)}|\le Q^{m+1}$. Die komponentenweise Schranke $|P^{2(m+1)}v|\le Q^{m+1}|v|$ impliziert die entsprechende Schranke der Operatornorm.
2. **Spaltensumme.** Die Matrixzeile ist die Zielfrequenz, die Spalte die Quellfrequenz. Der Schritt $x\mapsto 3^kx/4$ hat Gewicht $\Pr(K=k)h(x,k)$ mit $h(x,1)=|\cos(\pi r(x)/d)|$ und $h(x,0)=h(x,2)=1$. Über Pfade multiplizieren sich die Gewichte. Die Summe über alle Endzeilen bei festem Start $x_0$ ist daher exakt $\mathbf E_{x_0}\prod_{j=0}^{m}h(x_j,K_j)$. Die Zeilenschranke folgt gesondert aus $Q\mathbf 1\le\mathbf 1$.
3. **Stoppzeit.** Für $\mathcal F_j=\sigma(K_0,\ldots,K_{j-1})$ und den ersten Treffer $J$ gilt $\{J=j\}\in\mathcal F_j$. Somit $\Pr(J=j,K_j=1)=\Pr(J=j)\alpha$ mit $\alpha=2\theta(1-\theta)$. Weil $J\le m$, ist $\Pr(K_J=1)=\alpha$. Auf diesem Ereignis ist das gesamte Produkt höchstens $\cos(\pi/16)$, sonst höchstens 1. Die Spaltensumme ist daher höchstens $\theta_0=1-\alpha(1-\cos(\pi/16))$.
4. **Schur-Test.** Die induzierten Matrixnormen erfüllen $\|Q^{m+1}\|_1\le\theta_0$ und $\|Q^{m+1}\|_\infty\le1$ auf dem Nichtnullblock. Die $2\to2$-Norm ist höchstens $\sqrt{\theta_0}$. Die Nullfrequenz ist entkoppelt. Der Twist ändert die gemeinsame Phase der gemischten Pfade. Kein Schritt verwendet Primalität.

### P5 · Korollar und fairer Start (§4, Z. 45–51)

Bei $t=0$ ist $U$ stationär. Die Adjungierte hat dieselbe Blocknorm auf $H_0$, und $\|P\|\le1$ kontrolliert den Rest $N\bmod b$. Aus $\|f\|_1\le\sqrt p\|f\|_2$ folgt das Korollar mit $\sqrt{p-1}$ bei einer Punktmasse. Für faire Bits ergibt Anhängen des letzten Bits $\mathbf E\beta_{n+1}=2\mathbf E\beta_n+2^{n-1}$, also $\mathbf E\beta_n=n2^n/4$. Bei festem Gewicht bestimmt die Parität das erste Bit, danach liefert $\beta(bw)=2\beta(w)+b3^{|w|_1}$ die Schwanzdaten. Pro Zähler gibt es höchstens $n_0+1$ Wörter über alle Gewichte. Für die normierte gute Verteilung gilt
$$p\|\mu_G\|_\infty\le\frac{p(n_0+1)}{(1-\eta)2^{n_0}}\left(1+\frac{n_0 2^{n_0}}{4\eta p}\right)=O_\eta((\log p)^2).$$
Das ursprüngliche Gesetz ist auch nach den weiteren Markovschritten eine Mischung mit schlechtem Anteil höchstens $\eta$. Mit $\eta<\varepsilon/2$ und gutem TV-Fehler höchstens $\varepsilon/2$ folgt die Behauptung.

### P6 · Entropie und Großsieb (§5, Z. 55–59)

Chebyshev gibt mit $c^2=\gamma(1-\gamma)/\eta$ einen guten Anteil mindestens $1-\eta$. Dessen Wörter haben je Masse mindestens $2^{-nH-cL\sqrt n}$, also höchstens $2^{nH+cL\sqrt n}$ Endpunkte. Der Test an dieser Menge beweist die untere Schranke.

Für $f=\nu_p-aU_p$ und die unnormierte Fouriertransformierte gilt
$$\|f\|_1^2\le p\|f\|_2^2=\sum_{t=1}^{p-1}|\widehat\nu(t/p)|^2.$$
Die reduzierten Nichtnullbrüche haben Kreisabstand mindestens $(2P)^{-2}$. Die Stütze umfasst bis zu $\lfloor R\rfloor+1$ ganze Stellen. Montgomery–Vaughan, Satz 1, gibt den Faktor $\lfloor R\rfloor+1+4P^2$. Quadrieren des TV-Faktors und Mittelung geben genau den zulässigen Vorfaktor in (1). [Originalquelle](https://doi.org/10.1112/S0025579300004708)

Auf $G$ gilt $S_n-S_i\le\gamma(n-i)+2C\sqrt n$. Jeder Summand hat daher Zweierlogarithmus höchstens $Dn+2C\log_2(3)\sqrt n$. Mit der Einzelwortschranke und höchstens $n+1$ Gewichten folgt $\sum\nu^2\le\|\nu\|_\infty\le(n+1)2^{-nH+LC\sqrt n}$. Zuerst $C$ mit Verlust unter $\varepsilon/2$ wählen, dann $BH>LC/\sqrt H$. Aus $D<2H$ folgt $R=o(P^2)$. Die Siebrechte ist $O(n\log P\,2^{-c'\sqrt{\log P}})$. Der volle TV-Abstand kostet zusätzlich höchstens die abgeschnittene Masse, und die Skalierung mit $2^{-n}$ permutiert die Restklassen. Markov und $\log_2 p-\log_2P=O(1)$ schließen den Beweis. Unabhängig numerisch bestimmt wurden die Nullstellen $0{,}11002786443836\ldots$ und $0{,}82998225336408\ldots$.

### P7 · Festgewicht (§6, Z. 63–65)

Die bedingte Wortverteilung ist unabhängig vom Hilfsparameter $u\in(0,1)$. Wähle $u=k/n$. Dann ist $b_k=\binom nk u^k(1-u)^{n-k}\asymp n^{-1/2}$ gleichmäßig auf jedem kompakten inneren Dichteintervall. Für festes $u=1/2$ und $k=n/4$ wäre $b_k$ exponentiell klein. Die vorzeichenfeste Vorwärtsformel ist
$$b_k(\mu_k-U)=\frac1{2\pi}\int_0^{2\pi}e^{-ikt}(P_{u,-t}^*)^n(\delta_0-U)\,dt.$$
Im Adjungierten trägt der $B$-Schritt den Faktor $e^{it}$. Minkowski, Proposition 4 und $\|\delta_0-U\|_2=\sqrt{1-1/p}$ geben die behauptete TV-Schranke. Setze $a=\min_u[-\ln\theta_0(u)]>0$ auf dem Dichteintervall. Wegen $b\le4\ln p$ für $p\ge5$ ist der Logarithmus der oberen Schranke für $p\,\mathrm{TV}$ durch $O(1)+\frac12\ln n+\frac32\ln p-an/(8\ln p)$ beschränkt. Es genügt $c^2<a/12$ bei $\ln p\le c\sqrt n$.

Für $u_n=k/n\to\alpha$ kostet die Hoeffding-Restriktion auf Präfixabweichungen höchstens $n^{2/3}$ nach Konditionierung $O(n^{3/2}e^{-2n^{1/3}})=o(1)$. Die feste-Gewicht-Injektivität liefert $\sum\nu^2\le1/\binom nk$. Bei festen $\delta,\delta'>0$ mit $nH(u_n)\ge(1+\delta)\log_2P$ und $nD(u_n)\le(2-\delta')\log_2P$ folgen $R=o(P^2)$ und TV $o(1)$ außerhalb von $o(\pi_P)$ Primzahlen. Die Gleichheit $nH=\log_2 P$ reicht nicht. Bei geradem $n$, $k=n/2$, $P=2^n$ gilt für jede Primzahl $P<p\le2P$ bereits $\mathrm{TV}\ge1-\binom n{n/2}/p=1-O(n^{-1/2})$.

### P8 · Quellenvergleich

Paper 255 v1 liefert eine quadrierte Blocknorm von höchstens $1-\Theta_\theta(1/s)$ für $s=\lceil\log_2d\rceil$. Die dortige Iteration erreicht eine konstante Kontraktion nach $O(s^2)$ Schritten. Proposition 4 erreicht sie nach $O(s)$ für denselben Twist, Unterraum und dieselbe Modulklasse. Der bewiesene unbedingte TV-Upper-Bound verbessert sich von $O(\log^3 d)$ auf $O(\log^2 d)$. Satz 2 von 255 beweist jedoch bereits Festgewichts-Gleichverteilung in allen Restklassen mit TV-Kontrolle bis $d\le\exp(cn^{1/3})$. Neu gegenüber diesem Vergleich ist das größere Fenster $\exp(c\sqrt n)$. Das Entropieresultat für typische Primzahlen ist ein separater Beitrag. [Paper 255 v1](https://rstation.ai/problems/collatz/papers/255)

| Referenz | Abgleich |
|---|---|
| [2] | *Random walks arising in random number generation*, Ann. Probab. 15 (1987), 1148–1165. Schwerpunkt fester Multiplikator, insbesondere 2. Die Einleitung bespricht auch allgemeinere unabhängige Koeffizienten. [Original](https://doi.org/10.1214/aop/1176992088) |
| [3] | *Mixing time of the Chung–Diaconis–Graham random process*, PTRF 179 (2021), 317–344. Fester Multiplikator, Entropierate und Halbentropieschwelle stützen den Methodenvergleich. [Original](https://doi.org/10.1007/s00440-020-01009-1) |
| [4] | *Collatz cycle numerators modulo a fixed divisor*, 2026, v3. Nullrest auf dem Relationsgitter bei festem Modul, Kommutator und Twist sind Vorarbeiten. [Paper 245 v3](https://rstation.ai/problems/collatz/papers/245) |
| [5] | *The large sieve*, Mathematika 20 (1973), 119–134. Die verwendete Konstante steht in Satz 1. |
| [6] | *Cut-off phenomenon for the ax+b Markov chain over a finite field*, PTRF 184 (2022), 85–113. Fester Multiplikator je Kette. Der Cutoff für typische Primzahlen und Multiplikatoren setzt die Dedekind-Zeta-RH voraus. Schwächere obere Schranken sind unbedingt. [Original](https://doi.org/10.1007/s00440-022-01161-w) |
| [7] | Hildebrand, *Random processes of the form …*, Ann. Probab. 21 (1993), 710–720. Der Abstract setzt unabhängige Multiplikator- und Innovationsfolgen voraus. Die Hauptaussage ist daher auf die gekoppelte Kette nicht direkt anwendbar. Der gesamte Volltext wurde nicht auf Methodenüberschneidungen geprüft. [Quelle](https://doi.org/10.1214/aop/1176989264) |
| [8] | Hildebrand, *A multiplicatively symmetrized version of the Chung–Diaconis–Graham random process*, J. Theoret. Probab. 35 (2022), 1216–1225, Preprint 2020. Hier stehen obere und untere Schranke der Ordnung $(\log p)^2$ für das symmetrisierte Modell mit unabhängiger Innovation. [Original](https://arxiv.org/abs/2007.09126) |

Die Trennung von Verteilungssätzen und Zyklenausschluss in §8 ist sachgerecht. Auch die Erweiterung auf zusammengesetzte Moduln kontrolliert weder die erforderlichen konkreten großen Moduln noch einzelne Wörter.

### P9 · Lean und Reproduktion

Die sechs Deklarationen sind `beta_injective_on_weight` (Z. 15), `slice_mass` (Z. 46), `countMean_words` (Z. 132), `countMean_tail` (Z. 103), `entropy_lower` (Z. 216) und `conditional_slice` (Z. 243). Sie entsprechen der Injektivität bei gleicher Länge und gleichem Gewicht, der Scheibenmasse, der Identifikation der Wortsumme mit der Binomialerwartung, Chebyshev, der endlichen Entropie-Ereignisschranke unter `close` und dem bedingten Verhältnis der Anzahlen. Die quadratische Momentenidentität steht in `countMean_square` (Z. 90).

`scripts/check_forbidden.sh` lief erfolgreich. `scripts/check_axioms.sh` wurde auf dem gespeicherten Bericht und den sechs extrahierten CI-Zeilen ausgeführt. Beide meldeten sechs Einträge. Dateivergleich und Namen stimmten bytegleich. Die sechs Listen enthalten nur `propext`, `Classical.choice`, `Quot.sound`. Ein neuer lokaler Lean-Lauf wurde mangels installierter gepinnter Toolchain nicht ausgeführt. [Lean-CI am Prüfcommit](https://github.com/konan108/collatz-walk-mod-p/actions/runs/46594721061/job/142460893401)

## Status der Evidenz

- **Bewiesen.** Proposition 4 einschließlich zusammengesetzter Moduln, die angegebene Großsiebabschätzung und die Mischresultate unter den ausgeführten Hypothesen.
- **Numerisch bestätigt.** Schnelllauf und Volltest von `python3 -I research/walk_mod_p/pruef_walk_v1.py` endeten mit `GESAMT: ALLE PASS`. Der Volltest ergab bytegleich die Vorabmessung, SHA-256 `1b9844bd1afaf29bd051ae10877c47c361100f1c690f1b9d6151aa84b2e90ad2`. Escape umfasste 76 bzw. 194 Primzahlen, Spaltensummen 428 bzw. 2260. Der maximale Quotient Spaltensumme/$\theta_0$ war 0,983390, in der separaten Modulstichprobe 0,952777, beim Spektraltest Norm/Schranke 0,766229. Der kleine Festgewichtstest liegt im trivialen Schrankenbereich. Der Siebtest erreichte maximal 0,0014 des zulässigen Werts. `check_census.py` bestätigte 78 496 Primzeilen, 100 direkte Rekursionstests und drei exakte faire Profile. Aus den gespeicherten Daten berechnete Mediane sind 1,323 / 1,266 / 1,231 / 1,211, das Maximum im letzten Intervall ist 1,396, der kleinste dokumentierte Schwellenabstand rund $2{,}09\cdot10^{-7}$.
- **Vermutet.** Cutoff für alle Primzahlen am Entropiezeitpunkt mit Fenster $O(\sqrt{\log p})$.
- **Nicht geprüft.** Eigener Lean-Kernelneubau, Neuberechnung sämtlicher langer Zensusprofile, erschöpfende Prioritätssuche.

## Funde nach Schweregrad

| Grad | Ort | Befund und Korrekturvorschlag |
|---|---|---|
| S1 | §2, Z. 19, 27 | Die Aussagen über die Eintragszahl sind in der Nullspalte falsch, ebenso die doppelte Stochastizität von $|P|$ für alle Twists auf dem Gesamtraum. Beide Beschreibungen ausdrücklich auf $H_0$ beschränken und den skalaren Nullblock separat angeben. Proposition 4 bleibt gültig. |
| S2 | §6, Z. 63–65 | Die Binomialschranke braucht den zentrierten Parameter. $u=k/n$ ausdrücklich wählen und das Vorzeichen der Fourierextraktion mit $P_{u,-t}^*$ festlegen. |
| S2 | §1, Z. 9; §6, Z. 65; Abstract, Z. 1 | „At the entropy scale“ und „the same estimates“ lassen die nötigen Margen bzw. den Unterschied zum unbedingten Cutoff offen. Beide festen Margen, die Quantoren und das separate $o(1/p)$-Fenster in Satz und Abstract nennen. |
| S3 | §1, Z. 13; §8, Z. 76 | Der Festgewichtssatz von 255 ist ein direktes Gegenstück. Den Gewinn von $n^{1/3}$ zu $\sqrt n$ im Modulus-Exponenten nennen, die typische Entropieaussage getrennt ausweisen und $K=\lceil\log_2 d\rceil-1$ ergänzen. |
| S3 | §4, Z. 45–51 | Im Wahrscheinlichkeitskorollar $P=P_{\gamma,0}$ ausdrücklich festlegen. Den Fehler der entfernten Masse als Summanden $\eta$ ausweisen. |
| S3 | §1, Z. 7–9, 13; §4, Z. 41; Abstract | Den Satz für alle $d\ge5$ mit $\gcd(d,6)=1$ aussprechen. „Unit-modulus twist“ und „roots approximately“ verwenden. |
| S3 | §5, Z. 57–59 | Nichtnullbrüche, Fouriernormierung, Wahl von $C$ vor $B$ und den Verlust $1-\nu(\mathbb Z)$ beim Übergang zum vollen Gesetz explizit nennen. |
| S3 | §7, Z. 69; Abstract; Prüfskript, Z. 105–125, 196–223, 395–425 | „Exact census“ durch „complete binary64 census“ ersetzen. Der Matrixtest prüft einseitig und höchstens drei Einträge. Beim Kompositum-Test ist der maximale Spaltenquotient nur informativ. Gleichheit und exakte Eintragszahl auf dem Nichtnullblock sowie den Kompositum-Quotienten explizit als Testkriterien verwenden. |
| S3 | §8, Z. 75, 77; [7]–[8] | Unabhängigkeitsannahme von [7] nennen, bei [8] Band und Seiten ergänzen. Die Grenze für Zyklusfolgerungen anhand der fehlenden Kontrolle der konkreten Teiler und einzelnen Wörter erläutern. |
| S3 | Prüfauftrag §4 Nr. 1; Manuskript §3, Z. 35–37 | Bei fester Schwelle $d/16$ ist der optimale Endindex $m-2$. Die größere Blocklänge ist für den vorliegenden Satz zulässig. |

## Empfehlung

**Mit Korrekturen einreichen.** Proposition 4 und die Großsiebabschätzung sind tragfähig. Vor Einreichung sind der Geltungsbereich der Matrixaussagen, die Parameter und Quantoren des Festgewichtssatzes und die Abgrenzung zu Satz 2 von Paper 255 zu korrigieren.
