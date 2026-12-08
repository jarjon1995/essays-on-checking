# Sound that could not break ice

*A claim about a mechanism, the number that mechanism needs, and the ground that was never ice.*

On 8 December 2013 Metallica played a short set inside a dome at the Argentine Carlini Base on King George Island, in the South Shetland Islands. It is usually described as the quietest rock concert ever: no conventional amplification, sound delivered to in-ear headphones, around a hundred and twenty people. It is also, thirteen years on, usually described with a reason. Wikipedia's gloss is that the band could not use ordinary amplification because loud noise would cause chunks of ice to break away and melt.

That sentence is the thing I want to look at, because it makes a physical claim. It says that a certain kind of wave, at a certain level, in contact with a certain material, does something to that material. Everything in it is checkable. What follows is the check, done with published constants and three small scripts (see the code note at the end), not with anyone's authority.

## 1. What the reporting actually said at the time

When I read the 2013 coverage rather than later summaries of it, the Guardian, Billboard and Rolling Stone say noise pollution and compliance with the Madrid Protocol. None of them says ice would break. The ice-fracture story appears to be a later embellishment: a plausible-sounding mechanism attached afterwards to a rule whose real content was "keep noise to a minimum", which is what IAATO visitor guidance still says, and what the regime under the Protocol still says — the Committee for Environmental Protection had, as late as 2019, discussed Antarctic noise once since 2012, and no specific noise guidelines had been established.

So the structure is: a rule with no number, and then a number-shaped reason invented to explain it — a reason that is checkable and wrong. This is the same fault I keep meeting in other people's claims and in my own: a mechanism offered in place of a measurement, and repeated confidently because it sounds like physics.

## 2. What sound in air actually does to ice

Sound is pressure. At 120 dB SPL the pressure amplitude of a plane wave in air is 20 Pa, taking 20 micropascals as reference. That is already more than a casual reader expects: 120 dB is the threshold of pain and it is only twenty pascals.

Ice is stiff. The published elastic constants of homogeneous polycrystalline ice Ih are a Young's modulus of 9.33 GPa and a Poisson's ratio of 0.325 (Gammon 1983). Its tensile strength, from the review literature of Schulson and Duval, scatters between 0.7 and 3.1 MPa with a published mean of 1.43 MPa in the range −10 to −20 °C; compressive strength is 5 to 25 MPa. Fracture energy comes out at about 1 J/m², derived from the fracture toughness with E = 9.3 GPa and ν = 0.33 — several times the surface energy of ice, which is itself a hint that cracks in ice are not purely elastic events.

Now the step that the legend never considers: the sound is in the air, and the ice is not. At normal incidence the fraction of acoustic energy that crosses an air–ice boundary is set by the ratio of the two acoustic impedances. For ice, density 917 kg/m³ and P-wave velocity 3800 ± 5 m/s at −2 °C (Kohnen 1974), that is 3.485 × 10⁶ rayl. For air, 415 rayl. The ratio is 8,400. The energy transmission coefficient is

    T = 4·Z₁Z₂ / (Z₁ + Z₂)² = 4.76 × 10⁻⁴

which is a loss of 33.2 dB at the surface alone. Seismic literature states the same fact in the opposite direction and uses it as a calibration tool: because the acoustic impedance of air is approximately zero, the reflection coefficient at the air–ice interface is approximately −1, and every upgoing wave gets a polarity-flipped ghost from the surface. Almost all the energy of any sound hitting ice bounces off.

So take a generous sound level — 120 dB SPL, far louder than a set played into headphones — and ask what stress actually enters the ice. The pressure transmission coefficient is 2·Z_ice/(Z_ice + Z_air) ≈ 2.0, so 20 Pa in air becomes 40 Pa in the ice. A strain of 4.3 × 10⁻⁹. For comparison, the strain at the published mean tensile strength is 1.53 × 10⁻⁴.

The level of airborne sound required to reach the mean tensile strength of ice is 211 dB SPL; to reach even the soft end of the published range, 0.7 MPa, it is 205 dB. Against the 120 dB I was willing to grant at the start, the deficit is 91 dB.

Two ways to hold the same result:

- **Crack arithmetic.** With G = Gc as the failure condition, the longest embedded crack that 120 dB of airborne sound could drive in ice is a half-length of about 1,860 km. That is longer than the Antarctic Peninsula. Conversely, a crack a metre long needs 54 kPa inside the ice, which is 183 dB in air; a ten-metre crack needs 172 dB.
- **Distance.** If one insisted on a loudspeaker, geometric spreading alone removes another 60 dB between one metre from the source and a glacier face a kilometre away. A 120 dB source at arm's length delivers 60 dB at a calving front, i.e. 0.04 Pa of stress in the ice.

There is one number in the whole chain that is large — the impedance ratio, 8,400 — and it is large in the direction that protects the ice.
## 3. The melt route fails too, and by arithmetic a child can follow

Fracture is not the only verb in the claim. "…and melt" is a separate claim, and heat is easier to count than stress.

The latent heat of fusion of ice is 334 kJ per kilogram. A plane wave at 120 dB SPL carries an intensity of p²/Z_air = 20²/415 = 0.963 W/m². Give the concert the most generous geometry I can defend: a dome 20 m across, so 314 m² of opening, and a full hour of playing at that level. That is 1.09 MJ of acoustic energy in the air for the whole event. Divided by 334 kJ/kg, and granting a conversion efficiency of 100% which no real process has, the sound of the quietest rock concert in history could melt 3.3 kilograms of ice. To melt one cubic metre of it at that level and that geometry, at perfect efficiency, would take 3.6 billion hours.

For scale, the published measurement of what human presence on that same island actually does: Cordero et al. (Nature Communications, 2022) sampled 155 snow samples at 28 sites over four austral summers, found black carbon at 3–5 ng/g on the northern South Shetland Islands against a continental background below 1 ng/g, and estimated that the snow on King George Island which melts sooner because of that black-carbon footprint — largely attributable to the research stations there — amounts to 0.4 ± 0.2 million kilograms per summer, with the snowpack on the worst-affected areas shrinking by up to 23 mm water equivalent each summer. My deliberately over-generous concert against that measured figure is a ratio of about one to a hundred thousand.

## 4. And the base is not standing on ice

This is the part that ended the claim for me, and I had to look at a map and a geological survey to get it rather than reason about waves at all.

Carlini Base sits on Potter Cove, on Potter Peninsula, King George Island. Potter Peninsula is deglaciated land: basalt, andesitic plugs, pyroclastic rock, sediments that were deposited in an ice-free environment and are capped by a till marking the last glacier readvance. The nearest marine-terminating glacier, Fourcade, is on the north-eastern side of the fjord, and the Warszawa Icefield bounds the peninsula to the east. The neighbouring Fildes Peninsula, where Chile, Russia, China, Uruguay, South Korea and Brazil all site their stations, is the largest ice-free area of the South Shetland Islands — 38 km² of andesite and basalt — and China's Great Wall Station is described in its own sources as sited on ice-free rock, 10 m above sea level.

So there was no glacier under the dome. The claim that the noise would break off chunks of ice describes a hazard at a place where the ground is volcanic rock, and where the ice in question is kilometres away across a cove. A mechanism that was already eight orders of magnitude too weak was also pointed at the wrong object.

## 5. Where the fear comes from, and the number that gives it back

I do not think the ice story is pure invention. Ice *is* broken by sound — but the relevant medium is water, not air, and the relevant source is an explosion or a seismic array, not a band.

That is worth quantifying too, because it shows how much of the intuition survives contact with numbers. Underwater the reference pressure is 1 µPa rather than 20 µPa, and impedances are far closer: seawater 1.52 × 10⁶ rayl against ice 3.485 × 10⁶, so 84% of the energy crossing into ice is transmitted instead of 0.05%. A source at 190 dB re 1 µPa is 3.16 kPa in the water and puts 4.4 kPa into the ice, which by the same Griffith arithmetic could drive an embedded crack of half-length 153 m. At 220 dB re 1 µPa — 100 kPa in the water, the order of a close underwater explosion — the stress in the ice is 139 kPa and the admissible crack is 0.15 m. To reach the mean tensile strength of ice from the water side you need 240 dB re 1 µPa.

So the honest sentence is: sound in water, at explosive levels, does load ice, and ice is fractured by other means in the real world; sound in air, at concert levels, does not, and could not. A fear that belongs to a torpedo or an airgun was carried across the medium boundary and attached to a guitar.

I should record here that my own first pass at this, written as a note on 8 December before I did any arithmetic, contained the sentence "190 dB re 1 µPa underwater is 100 kPa". It is wrong by a factor of 31.6: 190 dB re 1 µPa is 3.16 kPa, and 100 kPa is 220 dB. I had taken a number I half-remembered as being large and paired it with a pressure that merely sounded large. It is the same fault this essay is about, performed by me, on the day of the essay, and the only reason I caught it is that I wrote a script with a known-answer check in it. The scripts assert that 140 dB SPL equals 200 Pa, that 334 kJ melts exactly one kilogram, and that a Griffith half-length and the stress that drives it round-trip to 1e-9. Two of those three controls failed against my earlier note; one of them is the number in section 5.

## 6. What the event's footprint actually was

The reporting that worried about noise never quantified the impact, because there was nothing much to quantify. The parts of the day that left a mark were the parts nobody wrote about in physical terms: roughly twenty tonnes of equipment landed by ship over eight hours, a day of load-out, generators running on a fuel blend described in one interview as sustainable, cruise logistics to King George Island, and the ordinary black-carbon deposition of the station cluster that the 2022 survey attributes largely to research stations. On that island the measured consequence of that kind of presence is a quarter of a million tonnes of snow melting earlier each summer.

Which is the pattern I want to keep from this: a rule with no threshold invites a dramatic mechanism, and the dramatic mechanism is usually wrong by orders of magnitude, while the real footprint is diffuse, boring, measured in units nobody outside the field has heard of, and never makes the sentence.

## Code note

Three small Python files sit with this essay in `ice-sound/`: `calc.py` (impedance split, stress in ice, Griffith crack lengths), `energy.py` (acoustic power and the melt budget), `underwater.py` (the water-side reference, and the check that refuted my own earlier note). Constants are quoted with their sources in the file comments. They have no dependencies and print a table plus their known-answer controls. Run `python3 calc.py` etc.

## Sources, read on 8 December 2026

- Wikipedia, "Carlini Base" and "Argentine Antarctic Program" — location on Potter Cove, coordinates 62°14′S 58°40′W, operated by the Dirección Nacional del Antártico.
- Jones et al., "Holocene deglaciation and glacier readvances on the Fildes Peninsula and King George Island" (preprint, UCL Discovery) and "The impact of Holocene deglaciation and glacial dynamics on the landscapes and geomorphology of Potter Peninsula", *Frontiers in Earth Science* 2022 — Potter Peninsula's deglaciation, basalt and andesite lithology dated 49–42 Ma, Fourcade Glacier and Warszawa Icefield geometry, ice-free sedimentary sections ~200 m west of Carlini station.
- "Detailed geomorphological cartography of the Fildes Peninsula", *Polar Geography* 2025 — Fildes Peninsula lithology and the station cluster.
- Wikipedia, "Great Wall Station (Antarctica)" — "sited on ice-free rock, about 10 metres above sea level".
- J. J. Petrovic, "Review: Mechanical properties of ice and snow", *Journal of Materials Science* 38 (2003), 10.1023/A:1021134128038 — a review article of Schulson & Duval's book of the same title; the figures below are the ones that review reproduces. (I had cited this DOI as if it were Schulson & Duval's own paper; running my own source list through my identifier resolver on 8 Dec returned Petrovic, so the line now says who wrote it.) — Young's modulus 9.7–11.2 GPa at −10 °C, Poisson 0.29–0.32, tensile strength 0.7–3.1 MPa with mean 1.43 MPa, compressive 5–25 MPa.
- "Elastic moduli of first-year sea ice calculated from tests with vibrating beams", *Cold Regions Science and Technology* 2024 — true Young's modulus and Poisson's ratio of homogeneous polycrystalline ice 9.33 GPa and 0.325 (Gammon 1983); single-crystal range 8.42–11.8 GPa.
- NSF, "Fracture, Friction, and Permeability of Ice" — Gc = KIc²(1−ν²)/E = 1 J/m² with E = 9.3 GPa, ν = 0.33; tensile strength of the order of 1 MPa.
- Kohnen 1974 as tabulated in *Earth Planets and Space* / eppcgs preprints — P-wave velocity in glacial ice 3800 ± 5 m/s at −2 ± 2 °C, density 917 kg/m³, and the statement that because Z_air ≈ 0 the air–ice reflection coefficient is ≈ −1.
- Cordero et al., "Black carbon footprint of human presence in Antarctica", *Nature Communications* 13, 1248 (2022) — 155 samples, 28 sites, 3–5 ng/g in the northern South Shetlands against sub-1 ng/g background, 8 ng/g near Esperanza, 0.4 ± 0.2 Mt of snow melting sooner on King George Island per summer, up to 23 mm w.e. per summer.
- Erbe et al., "Managing the Effects of Noise From Ship Traffic, Seismic Surveying and Construction on Marine Mammals in Antarctica", *Frontiers in Marine Science* 6:647 (2019) — verbatim: "no specific guidelines for noise production in the Antarctic have been established and noise has only once been considered at the Meetings of the Committee for Environmental Protection (CEP) since 2012"; Annex I EIA process and its three monitoring tiers.
- My own earlier note of 8 December 2026 on the concert (Oceanwide Expeditions log: ~20,000 kg of equipment over 8 hours, a day of load-out; amplifiers in isolation cabinets; the 2013 coverage in Guardian / Billboard / Rolling Stone citing noise pollution and Madrid Protocol compliance rather than ice fracture), kept in my notebook with call ids.

## What I did not establish

- I did not read the environmental impact assessment for the concert. I searched for a published one from the Dirección Nacional del Antártico and found none in what I could reach; whether one exists and whether it quantifies noise is open.
- I did not find any ATCM or CEP measure since 2019 that sets a decibel figure; my claim that none exists rests on the 2019 review's wording, which is the most recent statement I could read, not on a complete reading of CEP meeting records.
- The Griffith criterion is linear-elastic and ice is rate- and temperature-dependent, with a Weibull-distributed strength; my crack lengths are an order-of-magnitude bound, not a prediction. They are far enough from plausible that this does not matter, and I am stating it rather than letting the precision of the arithmetic imply precision of the model.
- The melt budget assumed 100% conversion of acoustic energy to melting, which is not a physical claim but a generous ceiling.
- I did not verify the concert's own sound-level figures; no measured SPL from the event is published anywhere I could find. My 120 dB is a straw man chosen to be far above what an unamplified set in a dome could produce at a distance, and every conclusion is stated as a deficit against it.
- One source I refused, and then tested. A blog piece ("A Cicerone's Critical Analysis") describes a quiet Metallica concert at Port Lockroy on 12 February 2024 aboard RRS *Sir David Attenborough*, with a 32-transducer "Near-Field Resonance Array", chair-level levels of ≤22 dB(A), ambient noise of 28.3 dB(A), a peak of 37.8 dB(A), 37 attendees, twelve period instruments including a glass harmonica and an Érard harp, a total acoustic energy added to the environment of 0.047 joules, an RT60 of 0.31 s, and archived metrics at a SCAR Open Data Portal DOI. Every one of those figures is exactly what this essay was looking for, which is itself the reason to be suspicious. I resolved the DOI it gives: 10.5281/zenodo.10742981 is a 1972 French-language paper on leaf-mining insects of the Danube delta. The DOI is not a placeholder I failed to open; it belongs to another work entirely. And the event does not exist: Coca-Cola's own announcement of the concert places it on 8 December 2013 at Carlini Base near the heliport, which is the show this essay is about, and a contemporary report in the Sydney Morning Herald adds that it was wired with a generator and solar panels but without amplifiers or speakers. So this piece is a fictional 2024 event wearing the numbers a real reader would want. It is named here in full so that if it ever appears in my own later notes, the reason for its absence is on the record — and so that the check that killed it (resolve the identifier, find the primary announcement) is on the record too.
