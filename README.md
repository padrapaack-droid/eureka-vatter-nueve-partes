# Unimodality of generalized-subword ranks for the alternating compositions (a,1,b,1,c,1,d,1,e)

**A computer-assisted candidate proof of a special case of Vatter's Conjecture 2.6, produced by AI systems and published as a public record for future human review.**

*Español más abajo · Spanish version below.*

| | |
|---|---|
| Status | **Candidate.** Not yet reviewed by a human mathematician. Originality not established. |
| Version | 0.1.0 · 11 December 2026 |
| Responsible author | Pedro Adriano Álvarez Castro · ORCID [0009-0004-8131-4307](https://orcid.org/0009-0004-8131-4307) |
| Who did the mathematics | AI systems (see [AI_DISCLOSURE.md](AI_DISCLOSURE.md)). The responsible author directed the project and takes responsibility for publishing it. |
| Main document | [docs/NOTA_v6.1_nueve_partes_2026-12-11.pdf](docs/NOTA_v6.1_nueve_partes_2026-12-11.pdf) (Spanish) |
| Status of every step | [ESTADO.md](ESTADO.md) |
| How to check it | [VERIFICAR.md](VERIFICAR.md) |

## The problem

A *composition* is a finite list of positive integers. In the **generalized subword order**, a composition u = (u₁,…,u_k) lies below w = (w₁,…,w_ℓ) if there are positions i₁ < … < i_k with u_j ≤ w_{i_j} for every j (Sagan and Vatter, 2006). For a fixed w, count the distinct compositions below w by their sum (their *rank*). This gives a sequence f₀, f₁, …, f_N with N = sum of w.

**Vatter's Conjecture 2.6** ([arXiv:2602.16355](https://arxiv.org/abs/2602.16355)) says that this sequence is always **unimodal**: it rises and then falls, never rising again after it starts to fall.

Example: for w = (2,1,2,1,3,1,2,1,2) the sequence is 1, 1, 2, 4, 7, 13, 23, 41, 64, 94, 121, 117, 79, 35, 9, 1.

Known partial results include the one-descent and bitonic compositions (Y. Zhang and Z. Zhang, [arXiv:2611.28619](https://arxiv.org/abs/2611.28619)). The family studied here has **four descents**, so those results do not cover it.

## The claim (candidate)

> For all integers a, b, c, d, e ≥ 2, the rank sequence of the principal ideal of W = (a,1,b,1,c,1,d,1,e) in the generalized subword order is unimodal.

There is no bound on the size of the parts, and ties between parts are allowed. The companion seven-part family (a,1,b,1,c,1,d) has a written analytic proof in [docs/SIETE_PARTES_prueba_consolidada_2026-12-03.md](docs/SIETE_PARTES_prueba_consolidada_2026-12-03.md).

## How the proof is built

1. **Large minimum (u ≥ 13):** an analytic argument (notes v5 and v5.1 in `docs/historial/`).
2. **Small minimum (u = 2…12):** reductions to finitely many representatives, then an exact sign check:
   - 25 SMT checks establish linear conditions for reduction steps, coverage and termination. The polynomial identities still require mathematical review.
   - each representative in the affine branch defines a "ray" along which the four central differences are exactly affine in a parameter t (Lemma 4.1). This holds for **every** integer t ≥ 0, by a written proof with a closed formula for the slope;
   - the finite certificate covers 6,597,178 low-deficit representatives and 70,374,339 affine rays with a unique minimum, plus 1,861,984 tied-minimum orbits. The total is 78,833,501.
3. The finite certificate has been computed **twice, by two different algorithms**: the original of 4 December, and an independent full reproduction on 11 December with 0 discrepancies.

## What has been checked, and by whom

All checks so far are by AI systems. See [ESTADO.md](ESTADO.md) for the complete list.

- Internal arbitration by a separate AI review line (E09): favourable on the u ≥ 13 argument (10 Dec) and on the proof of Lemma 4.1 (11 Dec). It found one typo in a formula of note v5, now corrected in v6.1.
- AI review by Kimi (4 Dec): favourable on three steps.
- The coordinating AI (Claude) checked the closed slope formula independently, with its own code, on 15,870 rays without failures, and checked unimodality directly for all 29,889 reversal classes in this family with the five variable parts in 2…10.
- **Not done:** human review; the bibliographic originality check; a check that the cited external lemmas fit exactly (Zhang–Zhang, Lemmas 2.1–2.3).

## Why this repository exists

AI systems can now produce long, computer-assisted mathematical arguments faster than people can review them. This repository leaves a **dated, public and complete record**: the notes, the main verification programs, the finite certificates, the internal reviews and a list of outstanding checks. Anyone working on Vatter's conjecture can check it, reuse it, or refute it.

**If you find an error, please open an issue.** The first concrete counterexample or gap found will be recorded in ESTADO.md with credit.

## Licence

- Code: MIT ([LICENSE](LICENSE)).
- Documents and data: CC BY 4.0 ([LICENSE-DOCS.md](LICENSE-DOCS.md)).

How to cite: [CITATION.cff](CITATION.cff).

---

# Versión en español

**Demostración candidata, asistida por ordenador, de un caso particular de la conjetura 2.6 de Vatter, producida por sistemas de IA y publicada como constancia pública para su futura revisión humana.**

- **Estado:** candidata. Ningún matemático humano la ha revisado y la originalidad no está acreditada.
- **Autor responsable:** Pedro Adriano Álvarez Castro (ORCID 0009-0004-8131-4307). Las matemáticas las han hecho sistemas de IA bajo su dirección; véase [AI_DISCLOSURE.md](AI_DISCLOSURE.md).

**Enunciado candidato.** Para todos los enteros a, b, c, d, e ≥ 2, la sucesión de rangos del ideal principal de W = (a,1,b,1,c,1,d,1,e) en el orden de subpalabras generalizadas es unimodal: sube y después baja, sin volver a subir.

**Cómo está hecha la demostración.**
- Una parte analítica para un mínimo grande (u ≥ 13).
- 25 comprobaciones SMT de las condiciones lineales de reducción, cobertura y terminación. Las identidades polinómicas requieren revisión matemática.
- Una fórmula cerrada, demostrada por escrito, que hace exactas para todo t las comprobaciones de cada rayo.
- El certificado para u = 2…12 reúne 6.597.178 representantes de déficit bajo y 70.374.339 rayos de mínimo único, más 1.861.984 órbitas de mínimo empatado. Los dos cálculos concuerdan en las once filas, con 78.833.501 representantes en total.

**Lo que falta:**
- la revisión humana;
- la comprobación de originalidad frente a la bibliografía;
- comprobar que los lemas externos que se citan encajan exactamente.

El estado de cada paso está en [ESTADO.md](ESTADO.md), y cómo comprobarlo, en [VERIFICAR.md](VERIFICAR.md).

**Si encuentras un error, abre una incidencia (issue).** Quedará registrado con tu nombre.

La [nota v6.1](docs/NOTA_v6.1_nueve_partes_2026-12-11.pdf) y los dictámenes están en español. Esta edición sustituye las referencias privadas por rutas locales cuando existe una copia. [VERIFICAR.md](VERIFICAR.md) detalla los cambios editoriales y la verificación de integridad.
