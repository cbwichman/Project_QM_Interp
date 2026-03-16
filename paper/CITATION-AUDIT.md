# Citation Audit: Quantum Mechanics Interpretations

## 1. Citation Resolution
All `\cite{}` keys used in the `.tex` files have been checked against `references.bib`.

| Key | File(s) | Status |
| :--- | :--- | :--- |
| `Maudlin1995` | `axioms.tex`, `introduction.tex` | Resolved |
| `Zurek2003` | `decoherence.tex` | Resolved |

**Result:** All active citations are correctly resolved in the bibliography.

## 2. Foundational Reference Verification
The following foundational references were checked for presence in the bibliography and active citation in the manuscript.

| Reference | BibTeX Key | In `.bib` | Cited in Manuscript |
| :--- | :--- | :--- | :--- |
| Maudlin (1995) | `Maudlin1995` | Yes | Yes |
| Everett (1957) | `Everett1957` | Yes | **No** |
| Bell (1964) | `Bell1964` | Yes | **No** |
| GRW (1986) | `Ghirardi1986` | Yes | **No** |
| Bohm (1952) | `Bohm1952` | Yes | **No** |
| Zurek (2003) | `Zurek2003` | Yes | Yes |

## 3. Completeness Audit
The following audit findings highlight gaps in the current citation coverage:

- **Missing Foundational Citations:** While `Everett1957`, `Bell1964`, `Ghirardi1986`, and `Bohm1952` are present in `references.bib`, they are not cited anywhere in the `.tex` files.
- **Section-specific Gaps:**
    - `bell.tex`: Mentions Bell's inequalities, CHSH violations, Bohmian mechanics, GRW, and Everett but contains **zero citations**.
    - `ranking.tex`: Discusses all four interpretations without any supporting citations.
    - `axioms.tex`: Specifically describes Bohmian and Everettian interpretations without citing the original papers.
    - `introduction.tex`: Mentions major interpretations without citing foundational sources.

## 4. Recommendations
- Add `\cite{Everett1957}` to the Everettian subsection in `axioms.tex` and `ranking.tex`.
- Add `\cite{Bohm1952}` to the Bohmian subsection in `axioms.tex` and `ranking.tex`.
- Add `\cite{Ghirardi1986}` to the GRW subsection in `axioms.tex` and `ranking.tex`.
- Add `\cite{Bell1964}` to the Bell consistency section in `bell.tex`.
- Ensure all technical claims regarding the CHSH violation and non-locality are supported by these foundational citations.
