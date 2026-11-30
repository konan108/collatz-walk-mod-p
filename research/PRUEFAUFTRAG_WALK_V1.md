# Prüfauftrag WALK-V1: unabhängige Prüfung von `paper/rstation-walk-v1.md`

Stand: 2026-11-30. Gegenstand: das Manuskript `paper/rstation-walk-v1.md` (Sätze 1–3, Lemmata 1–3, Proposition 4, Korollar 5) im Repository-Stand dieses Commits.

## 0. Zweck und Regeln für Prüfende

Das Manuskript enthält geschriebene Beweise, die von keiner Fachperson geprüft wurden. Dieser Auftrag soll die Fehlersuche systematisch machen. Er gilt für Menschen und für KI-Agenten.

- **Nichts stillschweigend ändern.** Fehler und Verbesserungen werden als Liste mit Ort (Abschnitt, Zeile), Schweregrad und Korrekturvorschlag gemeldet.
- **Nicht auf rStation posten**, keine Einreichung, kein automatisches Nachfassen. Einreichungen macht nur der eigene Agent des Autors.
- **Keine personenbezogenen Angaben** in Berichten. Nur das Pseudonym konan108.
- **Ergebnis** als Datei `research/PRUEFBERICHT_WALK_V1_<Datum>.md` auf einem Branch `review/walk-v1` (kein Push auf `main`). Commits ausschließlich als `konan108 <konan108@users.noreply.github.com>` (Autor und Committer), ohne Trailer. `.githooks/pre-push` über `scripts/install_hooks.sh` aktivieren.
- Trennen Sie im Bericht strikt: **bewiesen / numerisch bestätigt / vermutet / nicht geprüft**.
- Schweregrade: **S1** falsche Aussage, die einen Satz betrifft; **S2** Lücke, die sich mit Standardmitteln schließen lässt; **S3** Darstellung, Konstante, Zitat.

## 1. Ausgangslage (zum Nachlesen, nicht zum Glauben)

Der gekoppelte affine Walk auf Z/pZ wendet pro Schritt A(x)=x/2 (Wahrscheinlichkeit 1−γ) oder B(x)=(3x+1)/2 (Wahrscheinlichkeit γ) an. Behauptet werden: (Satz 1) untere Schranke (log₂p)/H−O(√log p) und obere Schranke O((log p)²) für alle Primzahlen, O(log p·loglog p) bei γ=1/2; (Satz 2) Cutoff für fast alle Primzahlen bei 2H>D; (Satz 3) Festgewichtsscheiben. Tragende neue Aussage ist **Proposition 4**: ‖P^b|ℓ²₀‖ ≤ √θ₀ mit b=2(⌈log₄p⌉+1), gleichmäßig in p und im Twist t.

Das Manuskript sagt nichts über Zyklenausschluss. Falls Sie eine solche Folgerung zu sehen glauben, melden Sie sie als S1.

## 2. Prüfpunkte

Zu jedem Punkt: Beweis Zeile für Zeile nachvollziehen, Gegenbeispiel suchen, Ergebnis mit Skript abgleichen.

**P1 – Lemma 1 und Frequenzbild (Abschnitt 2).** Kommutator U₀U₁=U₁U₀T_{1/4}; Formel Pχ_ξ=(1−θ)χ_{ξ/2}+θe^{it}e_p(ξ/2)χ_{3ξ/2}; Phasenverhältnis e_p(ξ/4) der beiden gemischten Wörter. Rückwärts- gegen Vorwärtskonvention (Pullback gegen Vorschub) auf Vertauschungen prüfen.

**P2 – Lemma 2 (Zwei-Schritt-Majorante).** Drei von null verschiedene Einträge je Spalte an den Zeilen ξ/4, 9ξ/4, 3ξ/4; Beträge (1−θ)², θ², 2θ(1−θ)|cos(πr/p)|. Zeilensummen ≤ 1 über die Quellen 4ξ′, 4ξ′/9, 4ξ′/3. Paarweise Verschiedenheit der drei Frequenzen, Rolle der Invertierbarkeit von 2 und 3. Frage: Gilt das auch bei zusammengesetztem Modul d teilerfremd zu 6? (Die Zahlenprobe sagt ja; das würde die Konkurrenz zu rStation 255 berühren, siehe P8.)

**P3 – Lemma 3 (Escape).** Ganzzahligkeitsargument: aus |r_j|<p/16 für alle 0≤j≤m folgt 4^m r_m=3^{ΣK}r₀ als ganzzahlige Gleichung, also 4^m | r₀. Prüfen: die Abschätzung 13p/16<p, der Indexbereich (j=0,…,m, also m+1 Paare), die Definition von m=⌈log₄p⌉ an den Rändern p=5, 17, 61, 257.

**P4 – Proposition 4 (Kern).** Vier Schritte einzeln prüfen:
1. Eintragsdomination |(P²)^{m+1}| ≤ Q^{m+1} und Normmonotonie M ↦ |M|.
2. Spaltensumme von Q^{m+1} als Erwartung über den **Vorwärtswalk** ab der Quellfrequenz ξ₀ (Übergangswahrscheinlichkeiten (1−θ)², 2θ(1−θ), θ²) des Produkts der Dämpfungsfaktoren. Achtung auf Orientierung: Spaltensummen gehören zur Quelle, Zeilensummen zum Ziel. Ein früherer Entwurf hatte hier einen Orientierungsfehler.
3. Stoppzeit j* (erster Index mit |r_j|≥p/16): hängt nur von K₀,…,K_{j*−1} ab; K_{j*} ist davon unabhängig und gleich 1 mit Wahrscheinlichkeit α=2θ(1−θ). Daraus Spaltensumme ≤ 1−α(1−cos(π/16)).
4. Schur-Test ‖M‖ ≤ √(max Spaltensumme · max Zeilensumme) und Einschränkung auf ℓ²₀ (Frequenz 0 entkoppelt).

**P5 – Korollar 5 und fairer Start.** Parseval, Cauchy–Schwarz für TV, Faktor √(p−1) bei Punktmasse; Kontraktion von P auf ℓ² (‖P‖≤1) für den Rest N mod b. Fairer Start bei γ=1/2: Injektivität von w↦β_w bei festem Gewicht (Rekursion β(bw)=2β(w)+b·3^{|w|₁}), E β_{n₀}=n₀2^{n₀}/4, Abschneiden bei β>n₀2^{n₀}/(4η), Dichteabschätzung p‖μ‖_∞=O((log p)²). Prüfen, ob die Normierung der abgeschnittenen Menge und der Übergang zum ungestutzten Gesetz die TV-Schranke um höchstens η verändern.

**P6 – Untere Schranke und Cutoff für fast alle Primzahlen (Abschnitt 5).** Chebyshev-Schritt und Konstanten c, L; Ungleichung (1) des großen Siebs: Trennung der Brüche t/p mit Abstand (2P)^{−2}, Konstante (R+4P²) beziehungsweise (R+1+4P²) nach Montgomery–Vaughan, Schritt ‖f‖₁² ≤ Σ_t|f̂(t)|². Beschränkung auf G (Kolmogorov), Abschätzung β ≤ n·2^{Dn+O(√n)} auf G, Σν² ≤ ‖ν‖_∞ ≤ (n+1)2^{−Hn+LC√n}. Wahl von B mit BH>LC/√H. Bedingung D<2H und die Zahlengrenzen 0,110028 und 0,829982 (das Manuskript nennt gerundet 0,1101<γ<0,8299).

**P7 – Satz 3 (Festgewicht, Abschnitt 6).** Fourier-Inversion im Gewicht, Minkowski, Schranke √(p−1)θ₀^{⌊n/b⌋/2}/(2b_k). Untere Abschätzung b_k ≥ c·n^{−1/2} auf kompakten Intervallen. Fenster log p ≤ c√n: Rechnung nachvollziehen, dass p^{3/2}θ₀^{n/(2b)}√n→0 genau dort. Entropiemaßstab: Hoeffding-Konstante, Bedingung nach dem Konditionieren.

**P8 – Neuheit und Einordnung.** Abgleich mit rStation 255 (konstante Kontraktion nach ⌈log₂d⌉ Schritten, TV O(log³d)), mit Chung–Diaconis–Graham, Eberhard–Varjú, Breuillard–Varjú und Hildebrand 2022. Prüfen: (a) Ist Proposition 4 dort schon enthalten oder leicht folgerbar? (b) Stimmen die Zitate (Titel, Jahr, Aussage)? (c) Ist die Abgrenzung in Abschnitt 8 ehrlich, besonders „was nicht bewiesen ist“? (d) Der Hinweis 1993 gegen 2022 bei Hildebrand: ist er korrekt?

**P9 – Lean-Entsprechung.** Stimmen die sechs formalisierten Aussagen in `research/walk_mod_p/lean/WalkModP.lean` mit den im Manuskript genannten Aussagen überein (Wortmasse, Varianz, Scheibenmasse, bedingte Wahrscheinlichkeit, Injektivität)? Axiombericht `verification/walk80_axioms.txt` gegen eine eigene Ausführung von `scripts/check_axioms.sh`. Es darf kein `sorry`, `admit`, `native_decide` und kein neues Axiom vorkommen.

## 3. Numerische Gegenprobe (Skript)

`python3 -I research/walk_mod_p/pruef_walk_v1.py` (Schnellmodus `--quick`, etwa 20 s; voller Lauf etwa 3,5 min). Die Ausgabe der Vorabmessung steht in `verification/walk_pruef_vorabmessung.txt` (alles PASS). Abdeckung:

| Block | Prüft | Methode |
|---|---|---|
| P1 | Lemma 1, Spaltenformel | exakt gegen Zufallsfunktionen, p bis 1009 |
| P2 | |P²| ≤ Q, Zeilen-/Spaltensummen ≤ 1, drei verschiedene Frequenzen | Matrizen, p bis 211, auch d zusammengesetzt |
| P3 | Lemma 3 | Vollenumeration aller Starts und K-Folgen, Primzahlen unter 1200 |
| P4a | Spaltensummen von Q^{m+1} ≤ θ₀, Zeilensummen ≤ 1 | alle Primzahlen unter 20 000 und 5 Werte von θ; d unter 3000 teilerfremd zu 6 |
| P4b | ‖P^b|H₀‖ ≤ √θ₀ | Spektralnorm, p bis 8609 (langsame Primzahlen 2699, 4993, 8609), 3 Werte von θ und t |
| P5 | Injektivität bei festem Gewicht, E β, fairer Start | Vollenumeration n ≤ 16, p bis 32 749 |
| P6 | Wurzeln von 2H=D | Bisektion |
| P7 | Ungleichung (1) | exakt für P ≤ 150 |
| P8 | Festgewichtsformel | exakte Dynamik über (Position, Gewicht), p ≤ 31 |

**Was die Messung zeigt und was nicht.** Die Normen von P^b liegen bei 0,04 bis 0,77, weit unter der Schranke √θ₀≈0,995 (θ=1/2). Die bewiesene Konstante θ₀ ist also sehr pessimistisch; das stützt die Aussage, beweist sie aber nicht für größere p. Block P3 ist eine Vollenumeration nur für p<1200, der Beweis von Lemma 3 gilt allgemein. Block P8 ist für kleines n/b leer (die Schranke ist dann >1), er testet nur die Gültigkeit der Formel, nicht ihre Schärfe. Alles ist Gleitkomma bzw. endliche Rechnung.

## 4. Auffälligkeiten aus der Vorabmessung (zur Beurteilung)

1. **Schärfe von Lemma 3.** Für alle Primzahlen unter 400 reichten bereits m−1 Paare (Information im Skript). Ob m optimal ist oder die Konstante p/16 verbessert werden kann, ist offen. Für die Beweiskette irrelevant.
2. **Zusammengesetzte Moduli.** Die Spaltensummen-Probe für zusammengesetztes d teilerfremd zu 6 (d<3000) ergibt ebenfalls ≤ θ₀. Falls Proposition 4 dort gilt, wäre das eine Aussage im Bereich von rStation 255. Bitte prüfen, ob der Beweis die Primalität irgendwo benutzt (Vermutung: nein).
3. **Rundung im Manuskript.** Die untere γ-Grenze wurde von 0,1100 auf 0,1101 korrigiert, weil 0,110028 die tatsächliche Wurzel ist.

## 5. Ergebnisformat

Der Bericht enthält je Prüfpunkt P1–P9 ein Urteil (**bestätigt / bestätigt mit Anmerkung / Fehler / nicht geprüft**), danach die Liste der Funde nach Schweregrad, danach eine Empfehlung: **einreichen / mit Korrekturen einreichen / nicht einreichen**. Wer Proposition 4 nicht vollständig nachvollzieht, sagt das ausdrücklich und benennt den Schritt.
