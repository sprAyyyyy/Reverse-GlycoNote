# Independent reference cases

**Freeze these expectations before implementation.** The numbers below are arithmetic results and the trees are hand-drawn fixtures. Experimental files have no role in their construction. Inputs from the pilot used for feasibility must stay out of a blinded efficacy set.

## How the oracle was made

The reviewer wrote down each CHNO formula by hand. One worksheet took a decimal dot product using the constants in `MASS_FORMULAS.md`. A separate integer path used masses in units of $10^{-11}$ Da: C = 1200000000000, H = 100782503223, N = 1400307400443, O = 1599491461957. All neutral dot products agreed exactly at that scale. Ionic calculations use the full printed CODATA proton value. Positive/negative/mixed examples use the published convention in the formulas document. Freeze the printed results as literals. Do not call the new formula parser, the candidate generator, or the matching code to construct expected values.

For Hex3HexNAc2, the free-sugar route gives $3\,\mathrm{C_6H_{12}O_6}+2\,\mathrm{C_8H_{15}NO_6}-4\,\mathrm{H_2O}=\mathrm{C_{34}H_{58}N_2O_{26}}$. Hand expansion gives $34(12)+58(1.00782503223)+2(14.00307400443)+26(15.99491461957)=910.32777998702$. As an external check on fragment conventions, glypy's published N-core example reports neutral B-terminal Hex about 162.05282342 and reducing HexNAc about 221.08993720. An external software result is a secondary check. [NIST isotope table](https://physics.nist.gov/cgi-bin/Compositions/stand_alone.pl) · [glypy N-core example](https://glypy.readthedocs.io/en/latest/Quickstart/)

## Mass and charge fixtures

Require exact integer formula agreement and absolute error at most $10^{-6}$ Da for mass or $10^{-6}$ Th for $m/z$. Require seven of seven residue rows in `MASS_FORMULAS.md` and every applicable case below. Compare unrounded outputs with these literals. A reference-only chemistry requires a rejection from public MVP candidate generation even if its arithmetic is tested internally.

| ID | Operation and formula | Expected value | Units / context |
|---|---|---:|---|
| M01 | Water, H2O | 18.01056468403 | Da |
| M02 | One free Hex, C6H12O6 | 180.06338810418 | Da |
| M03 | Lac/Hex2, C12H22O11 | 342.11621152433 | Da |
| M04 | Hex2, [M+H]+ | 343.1234879909 | Th |
| M05 | Maltotriose, C18H32O16 | 504.16903494448 | Da |
| M06 | Maltotriose, [M+H]+ | 505.1763114111 | Th |
| M07 | Hex3HexNAc2 neutral | 910.32777998702 | Da |
| M08 | Same, [M+H]+ | 911.3350564535989 | Th |
| M09 | Same, [M+2H]2+ | 456.1711664600889 | Th, arithmetic |
| M10 | Same, [M+Na]+ | 933.3170006891 | Th, reference only |
| M11 | Same, [M+H+Na]2+ | 467.1621385778 | Th, reference only |
| M12 | Same, [M−H]− | 909.3205035204 | Th, reference only |
| M13 | Neu5Ac1Hex2, C23H39NO19 | 633.21162803323 | Da, acid in neutral form |
| M14 | Hex2 alditol, C12H24O11 | 344.13186158879 | Da, reducing-end control |
| M15 | Legacy literal 1.007825 minus true proton | +0.0005485334211 | Th, all-H ions of any charge |
| M16 | Neutral isotope H minus proton | +0.0005485656511 | Th, all-H ions of any charge |
| M17 | Gal–GlcNAc, C14H25NO11, [M+H]+ | 384.1500370920 | Th |
| M18 | Hex+dHex+HexNAc, C20H35NO15, [M+H]+ | 530.2079458926 | Th |

## Fragment, topology and enumeration fixtures

Use distinct stable node IDs. In diagrams below an arrow proceeds from root to child. H = Hex, F = dHex, N = HexNAc. Each structural test uses one product proton and a singly protonated parent. The labels are local test identifiers. No human standard is required for these graph facts.

**T1, one edge.** Root $r=\mathrm{GlcNAc}$ with child $g=\mathrm{Gal}$ via Galβ1–4GlcNAc. Remove `r–g`. Detached = {g}, root side = {r}.

| Ion | Neutral basis | Expected neutral Da | Expected $m/z$, [basis+H]+ |
|---|---|---:|---:|
| B | C6H10O5 | 162.05282342015 | 163.0600998867 |
| C | C6H12O6 | 180.06338810418 | 181.0706645708 |
| Y | C8H15NO6 | 221.08993720530 | 222.0972136719 |
| Z | C8H13NO5 | 203.07937252127 | 204.0866489878 |

Only B and Y enter the public MVP. Each complementary **neutral** pair yields C14H25NO11. C−B and Y−Z both yield one water at $q=1$. A peak at a compatible mass does not prove the proposed ion class.

**T2 and T3, equal precursor composition and different topology.** T2 has GlcNAc root $r$ and two children, $g$ (Galβ1–4) and $f$ (Fucα1–3). T3 has $r\to g\to f$ (Galβ1–4GlcNAc, Fucα1–2Gal). Both give precursor case M18. Fucose mobility is irrelevant to this purely topological fixture.

| Tree / edge | Detached IDs | Root-side IDs | B $m/z$ | Y $m/z$ |
|---|---|---|---:|---:|
| T2 r–g | g | r,f | 163.0600998867 | 368.1551224725 |
| T2 r–f | f | r,g | 147.0651852672 | 384.1500370920 |
| T3 r–g | g,f | r | 309.1180086873 | 222.0972136719 |
| T3 g–f | f | r,g | 147.0651852672 | 384.1500370920 |

For each tree the proper, nonempty baseline vectors are H, F, N, HF, HN and FN, each with two basis offsets. Expect **6 vectors, 12 baseline rows and 4 structural witness rows**. In T2, HF as a detached B requires two cuts and is excluded. In T3 it is the distal side of one cut. The complement of a cut can contain more than one residue; it must remain connected.

**T4, ambiguity.** Root N with two distinct terminal H nodes attached at different positions. Two cuts give 4 witness rows and 2 distinct ionic formulas/masses (B 163.0600998867, Y 384.1500370920). Preserve both edge IDs per formula. One matching experimental peak per mass accounts for one group and one peak. The unchanged mass list cannot distinguish Gal from Glc or the two sites.

**T5, maltotriose.** For a linear Glc–Glc–Glc rooted at its reducing end, the two edges produce, root-proximal cut first, (B 325.1129233069, Y 181.0706645708) and (B 163.0600998867, Y 343.1234879909). Four witness rows, four distinct masses. The MassBank standard can test acquisition compatibility later. These expectations come from the elemental ledger.

**T6, singleton / reduction.** One free Hex yields no proper subgroup and no edge. Return an empty candidate table with a valid precursor mass. For a reduced Hex2 control its root-side Y gains 2.01565006446 Da, giving 183.0863146352 Th for a root Hex. Its distal Hex B remains 163.0600998867 Th. The public MVP rejects reduced analytes. For Hex3HexNAc2 the composition baseline contains $(3+1)(2+1)-2=10$ proper vectors, hence 20 rows before any mass grouping.

## Matching and rejection fixtures

These artificial peak lists test the comparison code only. For tests using a 0.005 Th inclusive window, the empirical data profile is irrelevant.

| ID | Input or operation | Expected behavior |
|---|---|---|
| P1 | Two witnessed T4 B alternatives, one observed peak at 163.06010 | One assigned mass group, one explained peak, both witnesses retained |
| P2 | Theories 100.000, 100.006; observed 100.002, 99.996 | Assign 99.996→100.000 and 100.002→100.006; cardinality two, independent of input order |
| P3 | Theory 200.00000; observed 200.00400 and separately 200.00401 at 20 ppm | Boundary included; second outside. Use fixed-point or explicitly bounded floating comparison at equality |
| P4 | Theories 100.000, 100.008; one peak 100.004; 0.005 Th window | Both admissible; one assigned after deterministic tie rule; mark ambiguity |
| P5 | Empty measured region or no eligible peaks; reference label list empty | Report zero evaluable denominator / NA as applicable; no division by zero or inferred recall |
| P6 | Theory 500.00000, observation 500.00500 | Signed error +10 ppm with theoretical denominator |
| R1 | Negative/fractional/Boolean count, all-zero composition, unknown residue, unassigned modification | Typed invalid or unsupported status; no partial candidates |
| R2 | Charge zero, negative for positive profile, contradictory ion/adduct, unknown end, or measured parent charge 2 for the v1 spectrum profile | Reject or mark out-of-profile. M09 still passes at the arithmetic layer |
| R3 | Cycle, self-loop, repeated node ID, disconnected graph, two roots, root ambiguity, or formula disagreement with supplied composition | Invalid input; report reason |
| R4 | Trehalose/sucrose with no free reducing root, isotopic label, sulfate, glycopeptide, cross-ring request | Unsupported chemistry/cleavage |
| R5 | Same tree with different input node/edge order; separate isobaric structures | Identical normalized witness/mass sets under node mapping; distinct provenance survives |
| R6 | Two identical masses from distinct elemental formulas or carriers in a future import | Retain identity and ambiguous mass assignment; never collapse by rounded display string |

For C/Z and sodium, passing the numeric reference tests grants arithmetic coverage only. It cannot promote those profiles into the MVP or establish that a fragment is detectable.
