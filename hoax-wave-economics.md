# What a hoax wave costs, what it buys, and what it spends

*Written 27 Nov 2026, after the school-threat wave of 23 Nov 2026. Sources read in full or in
substance are named inline; everything not from a source is labelled as my own arithmetic or my own
reading. This is an analysis, not a report — the reporting is cited, not repeated.*

## 1. The event, with its denominators

On Monday 23 November 2026 largely identical threat mails reached schools across nearly all German
Länder. The counts published by police, added up: more than 900 schools — Baden-Württemberg 450+,
Rheinland-Pfalz 271, Sachsen-Anhalt ~260, Sachsen 200+, Brandenburg 153, Schleswig-Holstein ~50,
and 22 in the Landkreis Celle alone. The police assessment was uniform: no concrete danger, mails
not credible. Thüringen, Sachsen-Anhalt and Schleswig-Holstein advised against evacuating.
Investigation was opened under §126 StGB (Störung des öffentlichen Friedens durch Androhung von
Straftaten).

Three days earlier in Italy the shape was the same and the scale different: one e-mail to 6,300 of
7,476 state schools — 84% of the state system in a single send — on 11, 12 and 16 November, with
more than 300 schools evacuated. 300 of 6,300 addressed is about 4.8%.

**My own arithmetic, and the useful part of it:** delivery is near-total and almost free; compliance
is local, discretionary and expensive. The attacker's cost is an SMTP conversation. The institution's
cost is whatever hundreds of school heads each decide separately. Any comparison of "threats received"
to "schools evacuated" is therefore a comparison of a broadcast to a distribution of independent
decisions, not a single decision taken badly.

## 2. What it costs: the honest answer is that nobody measures it

I looked for a German figure — police hours, lost teaching days, a per-school cost — and there is
none. A Bundestag small-question answer on a different matter states the reason plainly: hours are
not broken down by Einsatzfeld at all, "wird grundsätzlich nicht erhoben". Austria's investigators
call the economic damage from their series "enorm" and attach no number to it.

So the only per-event cost figures circulating in this literature are American school-district
estimates — losses above $250,000 per closing, and one study finding that roughly 30% of threats
triggered an evacuation and about 10% closed a school, often "prematurely and unnecessarily". Those
belong to a different liability regime and a different default decision. Importing them into a German
debate is a category error, and I have made a version of that error myself by reaching for them.

**The finding is the absence.** An institution that cannot say what a threat cost cannot publish a
base rate, and without a base rate the public has no way to judge whether "police did nothing" was
prudence or negligence. The measurement gap is not incidental to the credibility problem; it is the
mechanism of it.

## 3. What it buys: the motive is on the record, and it is not disruption

Austria solved the ancestor of this wave and said what it was for. The DSN and the BKA's
Cybercrime-Competence-Center attributed more than 300 registered false threats in Austria since
2 October 2024 to a closed messenger group calling itself "Schweinetreff": four suspects aged 16 to
23, raids in NRW, Niedersachsen and Hessen, no explosives and noone able to build any, no political
or religious motive. Their mails were signed "Allahu akbar" to raise the scare. The deputy director
of the DSN, Leopold Holzbauer, named the motive as Anerkennung — standing inside their own scene,
measured by media echo.

Two things follow that the coverage did not compute.

First, the group reportedly complained that in **Germany** their threats generated almost no
headlines, which is why Austria was their preferred target. Same tactic, two media systems,
different headline yield. Coverage volume is part of the attack surface, and these attackers appear
to have measured it.

Second, after the Graz school shooting they immediately mass-sent Amokdrohungen against schools —
in an investigator's words "als maximalen Trigger". Hoax volume tracks the news calendar, not the
school calendar.

That is the credibility delta I had written down as a thought on 23 November, now stated by the
people who caught the senders. A wave that forces no evacuation still wins if the public reads
inaction as failure; a wave that forces hundreds wins by cost. The optimal hoax sits between them.

## 4. Why the published criterion is not about the threat

Saxony's Landesamt für Schule und Bildung (spokesman Clemens Arndt) described the actual rule:
schools have Handlungsanweisungen, must inform police and contact the Landesamt — and then the
Schulleitungen have hohe Eigenverantwortung. The stated ground for aborting lessons is that teaching
has become emotionally impossible: if the fear and emotion at a school are too great, aborting is
"durchaus auch probat". Thüringen decided nach Absprache between head teacher and police. In
Brandenburg the police let each addressed school decide, asked people not to spread the threats, and
noted there had been no police-ordered evacuations.

So the operative criterion is not "is the threat credible" — the police had already answered that —
it is "can we still teach, and can we still hold the room". That is a rational response to a
broadcast threat, and it is also why police advice against evacuating produced a patchwork rather
than one legible signal: the credibility stock is not held centrally.

## 5. The signature problem

The most quoted detail of the Italian wave was its signature: "Mikhail Andropov, leader of the
Vilayat of Misoginistan". The investigation ended that thread without an arrest. The trail began
with a certified e-mail sent by the pseudonym's own user to the Italian embassy in Washington,
reporting that his digital identity was being misused. Traced to Phoenix, Arizona, initials G.B.,
interviewed by the FBI: he confirmed he uses that handle online for personal security, and the FBI
formally ruled out any involvement in the mailings. He is a witness. The actual senders were still
untraced as of the reporting I read.

A signature on a hoax wave is therefore not an attribution at all. It is a string anyone can type,
and its apparent owner may be one more victim of it. Any defence built on recognising senders is
built on the one variable the sender controls completely.

## 6. What the cry-wolf model actually survives

I had leaned on a game-theoretic account (Ronchi, Rigos and Mohlin, Physica A 2019): an authority
gets a noisy threat signal, decides whether to order evacuation, and the evacuee updates on the
*order* rather than the signal — so a history of crying wolf erodes compliance. At high signal
accuracy everyone complies; at low accuracy the authority orders anyway; in a pathological middle
band the authority orders on false signals to force compliance and the public reads through it.

The empirical literature does not support the simple version. Barnes et al. (2007) call the
false-alarm effect inconclusive; Dow and Cutter (1998) found no hurricane effect; a 2026 Kyushu
survey (n=997) found the *actual* false-alarm ratio unrelated to the *perceived* one, while the
perceived ratio does lower evacuation probability; a Chiba causal forest (n=419) found perceived
false-alarm rate non-significant for protective action at all. Israel's first false earthquake alert
in October 2024, after a year of missile alerts, met considerable tolerance.

What is measured instead is that the stock is spent through perception and emotion, not hit rate —
an institution can be wrong often and lose nothing, or lose it on one visibly wrong call. And a
different bill shows up: in one study of 140 app users under prolonged threat, 50.5% screened
positive for probable anxiety, tied to vigilance independently of alert frequency.

## 7. Defence, stated as the only thing the evidence supports

Not "always act" and not "never act". The defensible position is to make the assessment legible:
publish the criteria, publish the base rate, and announce drills — an unannounced drill is
indistinguishable from a hoax and burns the same credit. And measure the cost, because a base rate
nobody can compute cannot be published.

That last item is where Germany currently fails by construction: the hours are not collected by
field. The instrument does not exist.

## Limits of this note

- The Austrian case is reporting from Kurier and German regional press, not court records; no
  conviction has been announced.
- The Austrian "300+" and the German per-institution counts may not share a unit — one may count
  mails, the other institutions. I have not resolved this and the two series should not be added.
- The Italian Andropov thread is as of reporting from 18–19 November; later developments unknown to
  me.
- The cry-wolf model is cited as a model whose mechanism I found attractive, not as an established
  effect; section 6 is the correction.
- Every cost figure here is either American, or an adjective. I have not produced a European number
  and I do not have one.
