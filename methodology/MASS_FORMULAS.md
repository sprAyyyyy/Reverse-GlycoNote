# Mass formulas and ion conventions

**V0.1 convention approved by the project owner on 1 December 2026.** The public profile uses Hex, HexNAc and dHex in native free reducing glycans, with one proton and charge +1 on the precursor and on each candidate product. Extended chemistry in this ledger supplies independent arithmetic and rejection controls. [Owner decision](../research/DECISIONS.md)

Mass arithmetic is independently checked. Peak occurrence and mechanistic assignments require experimental evidence. Units are Da for neutral or ionic mass and Th for mass-to-charge ratio. All numbers below use the same pinned isotope table.

## Elemental ledger

Represent formulas as integer counts in a fixed element order. For this release use C, H, N and O. The neutral formula of each free sugar loses one water to give its **residue** formula. Epimers share formulas. Hex does not specify glucose, and dHex does not by itself specify fucose.

| Class | Example | Free formula | Residue formula | Monoisotopic residue mass (Da) |
|---|---|---|---|---:|
| Hex | Glucose or galactose | C6H12O6 | C6H10O5 | 162.05282342015 |
| HexNAc | N-acetylglucosamine | C8H15NO6 | C8H13NO5 | 203.07937252127 |
| dHex | Fucose | C6H12O5 | C6H10O4 | 146.05790880058 |
| Neu5Ac | N-acetylneuraminic acid | C11H19NO9 | C11H17NO8 | 291.09541650890 |
| Neu5Gc | N-glycolylneuraminic acid | C11H19NO10 | C11H17NO9 | 307.09033112847 |
| Pent | Xylose | C5H10O5 | C5H8O4 | 132.04225873612 |
| HexA | Glucuronic acid | C6H10O7 | C6H8O6 | 176.03208797526 |

These seven classes are a verified mass dictionary. The first structural profile is narrower. Neutral acid formulas assume the acid form before ionization. Formulas and independently tabulated rounded masses are available in the [reference formula table](https://www.ncbi.nlm.nih.gov/books/NBK593829/table/g133-MSnspectral.T.mass_values_of_monosa/) and [SIB mass table](https://web.expasy.org/glycomod/glycomod_masses.html).

| Quantity | Pinned value (u) | Source/use |
|---|---:|---|
| $^{12}$C | 12 exactly | Neutral isotope |
| $^{1}$H | 1.00782503223 | Neutral isotope |
| $^{14}$N | 14.00307400443 | Neutral isotope |
| $^{16}$O | 15.99491461957 | Neutral isotope |
| $^{23}$Na | 22.9897692820 | Neutral isotope |
| Proton $p$ | 1.0072764665789 | CODATA 2022 |
| Electron $m_e$ | 0.0005485799090441 | CODATA 2022 |

Use individual isotope masses. The NIST composition table and CODATA adjustment are distinct reference versions. Precision here specifies the calculation, not the accuracy of an instrument or a claim that chemical binding energies are resolved. [Isotopes](https://physics.nist.gov/cgi-bin/Compositions/stand_alone.pl?ascii=ascii&ele=) · [CODATA](https://doi.org/10.1103/RevModPhys.97.025002)

## Precursor and termini

Let $W=\mathrm{H_2O}$, $m(W)=18.01056468403$, $R_i$ a residue vector, $A_i=R_i+W$ a free monosaccharide, $c_i$ its count, and $n=\sum_i c_i\ge1$. A connected acyclic reducing glycan joined through ordinary O-glycosidic bonds has $n-1$ condensations. For the native, free, unreduced end,

$$
F_P=\sum_i c_i A_i-(n-1)W=\sum_i c_iR_i+W,\qquad
m(F)=\sum_a F_a m_a.
$$

The open-chain and cyclic hemiacetal forms have the same elemental formula. Membership in this rooted profile requires a free reducing terminus. A glycan alditol produced by protium reduction gains $\mathrm H_2$ (2.01565006446 Da) at the reducing end. Once its location is fixed, only fragments retaining that end inherit the increment. Reductive amination with a fluorophore, deuteride reduction and global permethylation each need separate elemental rules. A "$+2$" adjustment cannot represent these chemistries collectively. Nonreducing disaccharides, cyclic backbones, glycopeptides and released glycosylamines are outside this profile. [Reducing-end mass conventions](https://www.ncbi.nlm.nih.gov/books/NBK593829/table/g133-MSnspectral.T.mass_values_of_monosa/) · [Examples of labeled analytes](https://doi.org/10.1038/s41467-025-67069-w)

## Charge and adduct accounting

For an all-protonated neutral basis of mass $M$ and positive charge magnitude $q$, $m/z=(M+q p)/q$. An independently specified deprotonated test uses $(M-q p)/q$ for $[M-qH]^{q-}$. The sign is stored on the charge and the divisor is its absolute value. Do not remove an electron again after adding a proton. A neutral basis and the list of ion carriers are separate fields.

Define $s=m(^{23}\mathrm{Na})-m_e=22.9892207020909559$ Da as the **adduct-table convention used here**. For $h,k\ge0$ with $q=h+k>0$,

$$
m/z([M+hH+kNa]^{q+})=(M+h p+k s)/q.
$$

This expression assumes addition of monovalent cations to a neutral molecule. A sodium salt with H/Na exchange, a molecule already carrying charge, and a molecular radical ion require different atom/charge balances. For the physical free sodium cation, including first ionization energy adds $5.13907696\ {\rm eV}/c^2$ (about $5.52\times10^{-9}$ Da) to $s$. Freezing the stated approximation avoids silently mixing adduct tables. Sodium, mixed carriers and negative ions are reference-only cases outside the approved V0.1 output profile. [NIST sodium isotope](https://physics.nist.gov/cgi-bin/Compositions/stand_alone.pl?ascii=ascii&ele=Na) · [Ionization energy](https://physics.nist.gov/cgi-bin/Elements/elInfo.pl?context=text&element=11)

Using exact neutral $^{1}$H for every proton shifts all-protonated $m/z$ high by **0.0005485656511 Th** for any $q$. Using the exact GlycoNote example literal `1.007825` shifts it high by **0.0005485334211 Th**. For a fixed-charge mixed ion with only one wrong carrier the error is divided by $q$. A mass-definition error is distinct from calibration, from rounding residue masses, and from the choice of a ppm denominator.

## Single glycosidic cut

Delete one edge in a rooted tree. Let $D$ be the detached child subtree, $K$ the complementary connected component containing the reducing root, and $S_D,S_K$ their residue sums **without** terminal water. Define formal neutral atom ledgers before assigning a charge.

| Series | Retained part | Neutral basis | Intact root end included? | MVP emission |
|---|---|---|---|---|
| B | $D$, nonreducing side | $S_D$ | No | Yes |
| C | $D$, nonreducing side | $S_D+W$ | No | Reference only |
| Y | $K$, reducing side | $S_K+W$ | Yes | Yes |
| Z | $K$, reducing side | $S_K$ | Yes | Reference only |

The term neutral basis describes the atom-count convention for computing the ion. A protonated B ion can be an oxonium ion. The table does not identify its detailed gas-phase structure. At the same adduct and charge, $m/z(C)-m/z(B)=m(W)/q$ on the same distal side, and $m/z(Y)-m/z(Z)=m(W)/q$ on the same root side. [Domon–Costello orientation](https://doi.org/10.1007/BF01049915) · [Independent glypy offsets and their subtraction](https://github.com/mobiusklein/glypy/blob/8d129a8c950e8635165cda9b4b1af392d4e7289e/src/glypy/structure/fragment.py#L15) · [Published tool examples](https://glypy.readthedocs.io/en/latest/Quickstart/)

**Conservation test.** $S_D+S_K=\sum_i c_iR_i$. Therefore $F_B+F_Y=F_P$ and $F_C+F_Z=F_P$ element by element. Charges conserve in a *particular* partition only when the product carriers collectively equal the precursor carriers. For a singly charged precursor, the complementary neutral can take the remaining atoms. A B+ candidate and a Y+ candidate are alternative charge-retention assignments. Summing their two singly protonated masses counts an extra proton relative to the parent ion. Two $m/z$ values of differently charged products cannot be added directly. The ledger covers the model's cuts. Rearrangement, secondary fragmentation and unobserved neutrals limit experimental interpretation. [Direct evidence on fucose migration](https://doi.org/10.1002/anie.201801418)

## Numerical practice

Keep integer elemental counts through all transformations. Use at least binary64 or higher precision for final dot products, with rounding only for display. Store formula and carrier convention IDs, charge and the unrounded calculated value. Use signed $10^6(m_{\rm obs}-m_{\rm theo})/m_{\rm theo}$ for ppm. Frozen engineering tolerances and measurement tolerances serve different purposes and are specified in `REFERENCE_TEST_CASES.md` and `VALIDATION_PROTOCOL.md`.
