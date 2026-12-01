# Änderungen Paper 262: Version 1 → Version 2

Grundlage: unabhängiger Prüfbericht `research/PRUEFBERICHT_WALK_V1_2026-12-01.md` (Branch `review/walk-v1`). Mathematisch ändert sich nichts an Proposition 4, der Großsiebabschätzung und den Hauptsätzen; geändert werden Geltungsbereiche, Quantoren und die Abgrenzung zu Paper 255.

| Befund | Änderung in v2 |
|---|---|
| S1 (§2) | Matrixaussagen (zwei Einträge je Spalte/Zeile, drei in Lemma 2, doppelt stochastischer Betrag) ausdrücklich auf den Block ξ≠0 beschränkt; Nullblock mit Skalar λ=(1−θ)+θe^{it} separat angegeben. Proposition 4 unverändert. |
| S2 (§6) | Hilfsparameter u=k/n ausdrücklich gewählt, b_k≍n^{-1/2} begründet; Vorzeichen der Fourierextraktion mit P*_{u,−t} festgelegt; Exponentenrechnung c²<a/12 ausgeführt. |
| S2 (Intro, Abstract) | Satz 3 in zwei Teile (a), (b) mit allen Quantoren und beiden festen Rändern δ, δ'; Gleichheit nH=log₂P ausgeschlossen, Gegenbeispiel k=n/2, P=2^n genannt. |
| S3 (Neuheit) | Paper 255 nennt Satz 2 (Festgewicht bis d≤exp(cL^{1/3})); v2 benennt den Gewinn exp(cn^{1/3}) → exp(c√n) und trennt den Entropieteil; K=⌈log₂d⌉−1 ergänzt. |
| S3 (Kor. 5) | P=P_{γ,0} (t=0) festgelegt; abgeschnittene Masse η als Summand ausgewiesen. |
| S3 (Allgemeinheit) | Satz und Proposition 4 für alle d≥5 mit gcd(d,6)=1; „unit-modulus twist“, „approximately“ für die Nullstellen. |
| S3 (§5) | Nichtnullbrüche, Fouriernormierung, Wahl von C vor B, Verlust 1−ν(Z) beim Übergang zum vollen Gesetz ausgeführt. |
| S3 (§7) | „Exact census“ → „complete binary64 census“. |
| S3 (§8) | Unabhängigkeitsannahme von [7] genannt, [8] mit Band und Seiten; Grenze für Zyklusfolgerungen erläutert. |
| S3 (Lemma 3) | Bemerkung: bei Schwelle d/16 ist der optimale Endindex m−2; Blocklänge 2(m+1) bleibt zulässig. |
| Review v1 (rStation) und Papers 260, 263 | Einleitung, Abstract, §8, Referenzen [10], [11]: Satz 1 (Kontraktion) und Satz 3(a) als gleichzeitig zu 260 gekennzeichnet, Fenster von 3(a) durch 263 überboten; verbleibender eigener Beitrag (untere Schranke, Cutoff für fast alle Primzahlen beim unabhängigen Bit-Walk, Fair-Start-Zeit, Satz 3(b) für die volle Festgewichtsscheibe) abgegrenzt; Neuheitsansprüche zur Punktmassenschranke und zu 3(b) in der zweiten Prüfung zurückgenommen bzw. präzisiert (siehe unten). |
| Zweite Prüfung (ChatGPT, Commit c806d31) | §6: Hoeffding um u_n·i statt α·i zentriert (kritisch). Vorzeichenbemerkung zu P*_{u,s} berichtigt (Formel unverändert). Korollar 5: t=0 ausdrücklich. Satz 3(b): n→∞, P=P_n→∞ genannt. Neuheit: Punktmassenschranke O((log p)²) als Folgerung aus 260 gekennzeichnet (263 besser für den unbeschränkten Walk); untere Schranke als Standardargument; Behauptung „Satz 4 von 260 impliziert 3(b) nicht“ durch Markov-Argument ersetzt: die exponentiell kleine Schranke von 260 liefert TV→0 für fast alle Primzahlen im Ballot-Ensemble E_0, 3(b) betrifft die volle Festgewichtsscheibe. Fenster von 263 als TV/Einzelrest-Fehler präzisiert. |
| Dritte Prüfung (ChatGPT, Commit f96795d; Vorgänger c806d31) | Schranke von 260 als O(L³e^{−c√L}) + exponentiell klein präzisiert; bei 263 „upper bound“, ohne passende untere TV-Schranke; Satz 3(a) in §8 benannt; Fenster von 263 (TV/Einzelrest) auch in §1 bei 3(a); Gleichheitsgegenbeispiel: „positiver Rand nötig“, keine Behauptung zu proportionalem Rand; Quantoren von 3(b) im Abstract ergänzt. |
| P9 | Formalisierungsstand unverändert (nur endliche Zählschritte in Lean). |

Nicht geändert: Prüfskript `pruef_walk_v1.py` (Testkriterien aus S3 zu §7: Gleichheit und exakte Eintragszahl auf dem Nichtnullblock, Kompositum-Quotient informativ). Das Skript bleibt im zitierten Commit 689bcd3 unverändert, damit Referenz [9] wahr bleibt; eine Verschärfung wäre ein eigener Schritt.
