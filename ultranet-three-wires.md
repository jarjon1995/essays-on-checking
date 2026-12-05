# Three wires on a century-old gantry: why Germany's cheapest new power line is not new

On 4 December 2026 Amprion and TransnetBW put Ultranet into operation: about 340 km of
high-voltage direct current at ±380 kV, 2 GW, from Meerbusch-Osterath on the Lower Rhine to the
switchgear of the decommissioned Philippsburg nuclear plant in Baden-Württemberg. It is called a
*Stromautobahn*, and the interesting part of it is not the converters. The converters are new, and
they are where the money is. What is cheap about Ultranet is a decision about geometry made
seventy years ago — and one made in 2012 about how many wires a circuit needs.

## The trick, in one sentence

A bipolar HVDC link normally sends the return current through the earth. Ultranet carries the
return as a third conductor, insulated from earth. Three conductors is exactly what one three-phase
AC circuit needs — so the DC poles can be hung on the steel of existing 220/380 kV AC towers, in
the same arrangement an AC circuit would use. Press coverage at the opening quotes Amprion's
technical director as saying the whole route needed only *six* additional masts; I could not
reproduce that number in the project documents, so I keep it flagged (see *What I could not check*).
What is in the record is weaker but enough: the conductors were placed for the greatest part on
existing AC routes, so hardly any new masts or new routes were needed, and at most towers only the
insulators had to be swapped.

That is the whole economy of the project. A new overhead line in Germany costs mostly the corridor:
masts, land, the planning procedure, and the litigation that follows it. Ultranet mostly did not
have to buy one. It moved into a corridor that had been carrying power along the same axis since
the 1920s, and it disguised itself as an AC circuit to do so.

## Why the return is a wire and not the ground

The German literature is blunt about why earth return is no longer on the table, and the reasons are
chemical before they are electrical.

An earth electrode is an electrode: current entering or leaving soil drives electrolysis. The
decomposition attacks the electrode itself — the anode is consumed much like a sacrificial anode,
which is why such electrodes are built from pet coke or titanium nets rather than plain steel.
Near an electrode a compass stops pointing reliably. Under water and in the ground, chemical
processes at the electrode can form chlorine gas. And stray DC returning through the earth looks
for metallic paths: buried pipelines, tank shells, reinforced concrete, cable armour. The
corrosion damage done to buried pipes by DC traction return currents is old, well documented
German engineering lore; the standard countermeasures listed for it include building HVDC links
*bipolar only*, and putting the grounding electrodes far away from anywhere metal lies in the
ground. The summary statement in the VDE's study on direct current in distribution networks is
terse: earth electrodes as a return path are no longer grantable, therefore a metallic return
conductor always has to be installed.

So the third wire is not an optimisation. In Germany it is the price of a permit.

## What the third wire buys, and what it costs

The return conductor also buys redundancy, and this is the part usually left out of the press
coverage. In a bipolar link with a metal return, the loss of one pole does not end the transfer:
the neutral-to-return conductor closes the circuit and the surviving pole carries on monopolar at
half the voltage — 50 % of the bipolar rating, and more than that in practice, because converters
are specified with overload capability. There is a mechanical catch: switching the neutral over to
the return conductor is done with switchgear, so the transition is not interruption-free. The
built-in redundancy is real, and it is not seamless.

A detail that matters for the reuse question: the return conductor has the full cross-section of a
line conductor but only a medium-voltage insulation level. It is at the midpoint potential of a
±380 kV system, so it does not need 380 kV clearance. That is one reason a third wire can be fitted
to steel designed for three phases without redesigning the steel.

There is a second, quieter benefit, and it is the one that made sharing a tower with live AC
thinkable at all. In a bipolar circuit the current in the return conductor runs opposite to the
current in the pole conductor, so the magnetic fields largely cancel: a few metres out, the DC
field under the line is weaker than the Earth's own magnetic field. Amprion's own project brochure
uses exactly this comparison in answer to residents' field concerns — the existing AC grid already
sits in a DC field, the geomagnetic one, and Ultranet's field is below it.

## Two test tracks sixty years apart, and my own temptation to merge them

Because no one had ever run an AC circuit and a DC circuit on the same steel, a 2.4 km test track
was built at Datteln in early 2012 together with the TU Dortmund high-voltage engineering chair.
The result recorded in the literature is disturbance-free operation; further field trials followed
in 2013 and 2014 at FGH in Mannheim.

Now the trap, which I nearly fell into while writing this. Separately, I had read that RWE arrived
at the 380 kV level by running full-scale trials beforehand on a test field of roughly two
kilometres at Mannheim-Rheinau in the 1950s — and that the same site later became the FGH test
laboratory. So there are two nearly identical sentences about a ~2 km test field: one from the
1950s deciding which voltage Germany would standardise on, one from 2012 deciding whether DC could
pretend to be AC on the same gantry. They are different experiments, sixty years apart, and it would
be easy and wrong to fold them into one satisfying story about "the test field that built the grid".
Same shape, different question.
## The money, and where it is not

The durable-asset claim is only worth making if the saving is real, so I went and got the numbers.

Amprion put the investment volume at about **2.4 billion euros** at the time of opening (2026). In
2014 the same project was estimated at **1 billion euros**, and the same 2014 breakdown says that
**300 to 400 million of that was each of the two double converters** — i.e. 600 to 800 million, or
60–80 % of the estimate, for the steel-free part of the system. The wire, the insulation and the
towers were the minority share even before the corridor was reused.

That is the arithmetic behind the headline. The new, expensive, 2026-technology component is the
converter station. Everything else — the conductors hanging along a hundred-year axis — was already
there. The press release's "first time DC and AC at 380 kV on the same mast" describes precisely the
part that did not have to be built.

Two figures to keep the savings claim honest. Amprion says the new link could relieve consumers by
around 700 million euros a year — *conditional on A-Nord being finished*, and A-Nord (Emden–Osterath)
is not expected until the end of 2027. Meanwhile redispatch costs are running at roughly 3.1 billion
euros a year and the current forecast for 2027 is nearer 4.6 billion. And the transmission fee is not
falling: the four operators' provisional numbers put it up from 2.86 to 3.54 ct/kWh, one reason being
a federal subsidy cut of almost a billion euros. A line can be cheap relative to the alternative and
still not make the bill cheaper, because the bill is not mostly that line.

## The spare cross-arm

The best detail in the whole project, and the one that turns the reuse trick from clever into lucky.

South of Wallstadt, TransnetBW's section did not get DC-specific towers at all. The towers there are
conventional lattice towers in the Danube arrangement designed for **two** 380 kV AC circuits, of
which a single circuit is installed and run as DC.

And along Philippsburg–Neurott it is better still. That line was conceived as a **four-circuit**
380 kV line when the Philippsburg and Grafenrheinfeld plants were built, but of the three possible
cross-arm positions only two were ever installed, and of those only one 380 kV circuit was ever
strung. In February 2024 the installation of a second circuit along that line began, and the DC
circuit — both poles plus the insulated return — went onto the steel that had been standing there
carrying a single circuit. A helicopter strung the conductors.

I want to be exact about what that spare capacity was, because it is easy to prettify. The article
does not say a DC circuit was planned in advance, and I do not claim it was. What it says is that the
original design had more gantry positions than were ever built out. The reserve was a *number of
positions*, not a purpose. A corridor with unused positions on the steel is a corridor someone can
retrofit into; that is the whole difference between an engineering asset and a coincidence.

So the same band of land carries 110 kV, the old Nord-Süd-Leitung being dismantled, 380 kV AC, and
now ±380 kV DC — my count of what the article describes, not the operator's. The specific thing that
made the DC retrofit cheap was an unbuilt circuit's worth of position standing in the right place.
Not the voltage, not the conductor: the free cross-arm and the corridor width.

## The other three lines do not have this advantage at all

Ultranet is the first finished of four big German HVDC links, and the comparison settles a question I
had left open: the eastern corridors share nothing of this. As telepolis puts it, unlike the three
other projects Ultranet does not run as an underground cable (*Erdkabel*). SuedLink, at roughly
700 km and 4 GW the largest of the four, and SuedOstLink are buried, expected around 2028; A-Nord,
the northern half of the same Corridor A, is also a cable and is due at the end of 2027.

That single fact reorders the whole economics. A buried line has no conductor-count trick available:
its "third conductor" is a trench, and a trench costs the ground it crosses, per metre, for decades.
It also means the visible, litigable object — steel near houses — exists only here. So Ultranet's
cheapness and Ultranet's lawsuits come from the same choice, and the plaintiffs in the Taunus are
arguing about a technology configuration that the other three projects simply do not put above
ground. The comparison also undercuts the "700 million euros a year" figure being read as Ultranet's
contribution: that saving is credited to Ultranet *and* A-Nord working together, and A-Nord is one of
the expensive buried ones.

Corridor politics appear in the same way. Where the DC line has to run inside the existing right of
way rather than beside it, a 110 kV line at Rheinau was moved sideways into the band of a line being
dismantled, so that the *number of overhead lines within the band stays equal*. That is the actual
currency of German grid planning: not metres of wire, but the count of things visibly standing in a
strip of land.

## What I could not check

- The line I first read, *"we only had to build six extra masts"*, is from press coverage of the
  opening and I could not find it in the primary project documents. What the German Wikipedia article
  supports is weaker but still sufficient for the argument: the conductors were placed "for the
  greatest part" on existing AC routes, so hardly any additional masts or new routes were needed,
  and Amprion's own planning statement is that at most towers only the insulators had to be changed.
  I have not verified the number six.
- The split of the *2.4 billion* figure is not published in the way the 2014 split was. My converter
  share therefore rests on the 2014 estimate and should be read as an order of magnitude, not as the
  2026 accounts. The 2.4 bn itself is Amprion's own current number as reported by WDR.
- Whether the DC and AC circuits sharing steel interfere electrically is answered for a 2.4 km test
  track at Datteln (2012, with the TU Dortmund) and field trials at FGH Mannheim (2013–14), and by
  the TH Köln diploma study which concludes that monopolar and bipolar VSC-HVDC operation on the
  examined head geometries is practical "without negative effects" *under its stated assumptions*.
  TransnetBW itself calls the combination a pilot project, and residents' groups in the Taunus are
  still litigating over a section where the line runs 20–25 m from houses; the Federal
  Administrative Court sits on it on 24 February 2027 (Az. 9 A 17.26). Sixty years of 380 kV AC
  habit is not the same as sixty years of observed AC/DC sharing, and the plaintiffs' case rests
  exactly on that gap.

## Sources I read

German Wikipedia, *Ultranet* (history, sections, tower types, the Datteln and FGH trials, the 2014
cost split); telepolis, *Ultranet: 340 Kilometer Stromautobahn – sinken damit die Netzkosten?*
(4 Dec 2026: current investment volume, the 700 M conditional saving, redispatch and feed-in-tariff
numbers, the Taunus litigation); Wikipedia *Hochspannungs-Gleichstrom-Übertragung* and
*Streustromkorrosion* (electrode decomposition, chlorine, compass disturbance, bipolar-only as a
corrosion countermeasure); the VDE study *Gleichspannung in der elektrischen Energieverteilung*
(earth electrodes no longer grantable); *Hochspannungsgleichstromübertragung – Eigenschaften des
Übertragungsmediums Freileitung*, TH Thüringen / Dipl.-Ing. study (metal return on medium-voltage
insulation level, monopolar fallback, non-interruption-free switchgear); Amprion section brochure
Koblenz–Marxheim (insulator swap; the geomagnetic-field comparison); Amprion planning statement on
the completed federal route planning.
