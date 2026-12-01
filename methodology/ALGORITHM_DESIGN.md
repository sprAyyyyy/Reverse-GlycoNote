# Algorithm design for the V0.1 mass generator

**The project owner approved the limited V0.1 scientific scope on 1 December 2026.** This specification defines the operations and invariants for a future implementation task. The present handoff covers research documentation. [Owner decision](../research/DECISIONS.md)

The existing package scaffold is sufficient for the handoff. The method needs no model, random fragmentation weights or access to a reference spectrum.

## Records shared by both modes

| Record | Identifiers and required content |
|---|---|
| Input | Input ID and source, composition and/or rooted graph, reducing-end and modification declarations, ion definition, requested mode and profile. Keep the supplied structure string alongside any parsed representation. |
| Node / edge | Stable local IDs, source residue identity, mass class and any unknown stereochemistry. Edges specify parent and child, optionally anomer and linkage positions. Keep unresolved positions as unknown. |
| Formula | Nonnegative integer C,H,N,O counts for the final neutral basis. Use a fixed element order, named residue table and isotope version. Keep ion carriers and signed charge separate. |
| Candidate | Stable ID, input ID, mode, series or formal offset class, retained composition, formula, adduct, charge, unrounded theoretical mass and `m/z`. Structural candidates include cut-edge ID, retained side and a lossless representation of retained nodes. |
| Mass group | Exact theoretical `m/z` identity within the profile, list of contributing candidate IDs and distinct ion identities. Distinguish same-formula/site ambiguity from coincident masses of distinct formulas. |
| Observation / assignment | Dataset/version, raw-file and native scan ID, peak ID, observed `m/z` and intensity, condition fields. An assignment records chosen mass group, all admissible alternatives, signed errors, rule version and ambiguity flags. |
| Outcome | `ok` (including physically valid singleton with no cuts), `invalid_input`, `unsupported_chemistry`, `inconsistent_metadata` or `resource_limit`. Include the field and reason for rejected inputs. Missing experimental context need not prevent theoretical-only use. |

For repeated or unordered input, normalize the display order by residue-class vector, formula, carrier, charge, series, edge identifier and node IDs as appropriate. Stable IDs can be local to a supplied tree. Renaming nodes may change display IDs while the mapped partitions and masses remain invariant. An external canonical glycan accession is optional.

## Composition baseline

For precursor counts $c\ne0$, consider each vector $v$ with $0\le v_i\le c_i$ except $0$ and $c$. There are $K=\prod_i(c_i+1)-2$ vectors. For each vector compute $S(v)=\sum_i v_iR_i$, then return $S(v)$ and $S(v)+W$ as distinct terminal conventions. Compute the ion masses using the same carrier rules and instrument eligibility masks as the structural method. An input consisting entirely of one residue class of count $n$ has $n-1$ proper vectors. Distinct residue identities represented by the same class do not create extra vectors.

Count or estimate $K$ before allocating the output. With $d$ classes, explicit vectors cost $O(dK)$ work and streamed rows need $O(d)$ local working space aside from the group/output index. Expose any configured resource cap and the predicted row count. Reject an oversized run or support documented exhaustive streaming. Silent truncation would bias candidate burden and recall.

## Structure-constrained single cleavage

1. Validate unique IDs, supported residue classes, connectedness, acyclicity, reducing root, edge direction and exactly one parent per nonroot. Verify $|E|=|V|-1$ along with connectivity. Reconcile the derived counts and neutral formula with any supplied composition.
2. Compute total residue counts $c$ and, with a traversal from leaves toward the root, the counts $d_e$ of every subtree rooted at a nonroot child. For edge $e$, the other component has counts $c-d_e$ and contains the original reducing root. The two components are disjoint, nonempty, connected and cover the parent. Retain sufficient topology to reconstruct both node sets.
3. Emit one B witness on the child side with neutral basis $S(d_e)$ and one Y witness on the reducing side with neutral basis $S(c-d_e)+W$. Add a proton independently to each basis. Verify elementwise neutral conservation on every edge. Each member of this alternative pair corresponds to a possible charge-retention assignment.
4. Index witnesses by ion identity, and index identities by exact theoretical `m/z`. Return multiplicity and the complete witness map. Grouping never deletes positional evidence. Exact equality is evaluated from the pinned integer-scaled mass ledger and rational charge division, or a mathematically equivalent canonical key. Never group masses by display rounding. Distinct masses with overlapping instrument windows are handled during matching.

The graph stage takes $O(d|V|)$ work and storage for counts under the bounded residue alphabet, before sorting and writing output. Returning all retained node lists naïvely can cost $O(|V|^2)$ in output bytes. A traversal interval plus a fixed traversal table and a side/complement flag is one lossless option. A singleton produces a valid precursor and no witnesses. Distinct edges with the same terminal composition still produce distinct witnesses. There are exactly $2(|V|-1)$ witness rows before grouping.

**Subset invariant.** Every witnessed B or Y is contained in the composition baseline at the same end convention, charge and mask. The distinct structural mass groups therefore form a subset of baseline groups. The numbers of raw witness rows and baseline rows count different things. Two structures can yield identical group sets. In particular, linkage and anomer changes with fixed node classes/connectivity are invisible to these masses. A smaller candidate list alone provides no evidence of better observed-spectrum prediction.

## Later comparison interface

Synthetic peak fixtures exercise deterministic matching. Application to a confirmatory experimental cohort requires an eligible independent dataset and separate owner approval.

Filter observed peaks by the locked protocol and generate the bipartite graph between eligible measured peaks and theoretical mass groups. Maximize cardinality, then minimize total absolute error in Th, then break exact ties by the lexicographically smallest sorted sequence of (group ID, peak ID) pairs. Retain all admissible edges and ambiguity information even when exactly one assignment is selected. A measured peak can count once for a comparison. Apply this same rule independently to each baseline/target/decoy list. Repeated measured centroids may share an `m/z` but retain their observed peak IDs and documented preprocessing.

The first implementation should reproduce [the frozen cases](REFERENCE_TEST_CASES.md), including a branch, a chain of equal precursor composition, two isobaric cut sites, invalid roots, carrier rejection and a one-to-one matching conflict. A separately run glypy comparison may catch convention mistakes. Passing a second program's output is insufficient if the independent elemental ledger disagrees. Preserve source attribution and versions for external comparisons. [glypy](https://doi.org/10.1021/acs.jproteome.9b00367) · [Independent validation contract](VALIDATION_PROTOCOL.md)

## Deferred predictions

For a later occurrence study, define the target at mass-group level as $P(D_g=1\mid G,a,Q)$, where $D_g$ denotes a qualified, detectable and adjudicated group under the measurement rule, $G$ the structure, $a$ the acquisition condition and $Q$ the processing/quality profile. An undetected peak can be censored by scan limits or sensitivity. Separate an occurrence estimate from relative abundance conditional on detection, or specify a binned whole-spectrum intensity target that explicitly includes zeros and normalization. Record the conditioning variables and training labels for each output. These questions require data and an approved experiment before any implementation. [GlycoGym direct spectrum task](https://www.mlsb.io/papers_2025/132.pdf)
