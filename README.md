# Fe-sillenite-vacancy-DFT

[![DOI](https://zenodo.org/badge/github/1486100814.svg)](https://doi.org/10.5281/zenodo.24903103)

Input and output files, relaxed structures and analysis scripts for

> N. Paran, *Why the tetrahedral bismuth in iron sillenite is trivalent: oxygen-vacancy site preference and lone-pair activation in Bi<sub>25</sub>FeO<sub>39</sub> from first principles*, J. Solid State Chem. (under revision, manuscript JSSC-26-2217).

Author: Nejdet Paran, Department of Physics, Faculty of Science, Erciyes University, 38039 Kayseri, Türkiye · ORCID [0000-0003-0317-0438](https://orcid.org/0000-0003-0317-0438)

Dataset DOI (release v1.0, cited in the article): [10.5281/zenodo.24903104](https://doi.org/10.5281/zenodo.24903104); all versions: [10.5281/zenodo.24903103](https://doi.org/10.5281/zenodo.24903103).

The calculations were performed at TUBITAK ULAKBIM, High Performance and Grid Computing Center (TRUBA resources).

## Software

- Quantum ESPRESSO 7.2 (pw.x, projwfc.x, pp.x), PBE functional
- LOBSTER 6.0.0 (crystal orbital Hamilton populations)
- Python 3 (NumPy, Matplotlib) for analysis and figures; the figure scripts were run in Google Colab

## Pseudopotentials (not included; download from the original sources)

| Set | Files | Source |
|---|---|---|
| SG15 ONCV 1.0 (production: energies, geometries, ELF, gaps) | `Bi_ONCV_PBE-1.0.upf`, `Fe_ONCV_PBE-1.0.upf`, `O_ONCV_PBE-1.0.upf` | http://www.quantum-simulation.org/potentials/sg15_oncv/ |
| pslibrary 1.0.0 PAW (orbital projections, Hubbard U, COHP) | `Bi.pbe-dn-kjpaw_psl.1.0.0.UPF`, `Fe.pbe-spn-kjpaw_psl.1.0.0.UPF`, `O.pbe-n-kjpaw_psl.1.0.0.UPF` | https://github.com/dalcorso/pslibrary |
| PseudoDojo (harder Bi for the ELF test, Table 4) | renamed locally to `Bi_PD.upf` (ONCVPSP v0.4.1, PBE, scalar-relativistic) | http://www.pseudo-dojo.org/ |

The inputs contain the absolute `pseudo_dir` of the original cluster (`/arf/scratch/nparan/...`); set it to your own directory before running.

## Layout

```
calculations/   Quantum ESPRESSO / LOBSTER inputs, outputs and SLURM job scripts (original directory names)
structures/     starting structure (Materials Project mp-759730) and relaxed structures (XSF; VESTA file of Fig. 1a: Bi25FeO40_Green_v2.vesta)
data/figure_data/sekil_v2/   processed data behind Figs. 1, 2 and 4 (npz, dat, xsf)
scripts/analysis/            post-processing scripts (bond-valence sums, ELF profiles, PDOS integration, formation energies, ...)
scripts/figures/             one script per figure (Google Colab cells) and the TOC graphic
```

Files larger than 1 MB (mostly pw.x and projwfc.x outputs) are compressed with gzip; restore with `gunzip *.gz`. Wavefunctions, charge densities, ELF cube files and the LOBSTER projection matrices are not included because of their size; they can be regenerated from the inputs.

| Directory | Content |
|---|---|
| `calculations/01_ecut` | convergence tests: wavefunction cutoff (`ec*`), charge-density cutoff (`rho*`), k-point mesh (`k*`) — Sec. 2.2 |
| `calculations/03_saf_relax` | stoichiometric Bi<sub>25</sub>FeO<sub>40</sub>: fixed-cell relaxation (`safrel`), variable-cell relaxations (`safvc1`, `safvc2`), k-mesh checks, ELF |
| `calculations/04_site_ABC` | vacancy configurations B (`siteB2`), A (`siteA`, re-relaxation from a perturbed geometry `siteA_r1`) and C (`siteC3b`; two-stage SCF `siteC3a`/`siteC3b`); ELF post-processing |
| `calculations/05_ozellik` | non-self-consistent 4 × 4 × 4 calculations for gaps (`dosSaf`, `dosB`), Löwdin populations (`lw_O39`, `lw_O40`), ELF of the reference geometries |
| `calculations/06_referans` | reference phases: O<sub>2</sub>, A7 Bi, bcc Fe, α-Bi<sub>2</sub>O<sub>3</sub>, α-Fe<sub>2</sub>O<sub>3</sub> (two AFM orderings and FM) |
| `calculations/07_paw_pdos` | first PAW projected densities of states (stoichiometric model and B) |
| `calculations/08_paw_U` | PAW single points at the ONCV geometries for U = 0, 4, 6 eV (`uS*`, `uB*`, `uA*`, `uC*`), projwfc outputs, PDOS summaries, edge PDOS CSV files of the stoichiometric model |
| `calculations/09_rev1/H1` | PAW single points of B for U = 0, 2, 4, 6 eV and of the stoichiometric model for U = 2 eV; edge PDOS CSV files |
| `calculations/09_rev1/H2` | variable-cell relaxations of B for U = 0, 2, 4, 6 eV (`vcB*`) and of the stoichiometric model for U = 0 (`vcS0`) |
| `calculations/09_rev1/H3` | vacancy configurations D1, D2 and C′ (`siteD1`, `siteD2`, `siteCp`) |
| `calculations/09_rev1/H4` | LOBSTER pCOHP for the stoichiometric model (`saf`) and configurations A, B, C: nscf inputs/outputs, `lobsterin`, `lobsterout`, `ICOHPLIST`, `COHPCAR`, `CHARGE` |
| `calculations/10_pdtest` | ELF test with the PseudoDojo Bi pseudopotential (stoichiometric model, A, B, C) |

## Where each result comes from

| Result in the paper | Files |
|---|---|
| Convergence tests (Sec. 2.2) | `calculations/01_ecut/*`; `scripts/analysis/oku_conv.py` |
| Table 1 (six oxygen sites) | `calculations/09_rev1/site_tablo.py`, `calculations/05_ozellik/Bi25FeO40_CIF.pos`, `structures/mp-759730_Bi25FeO40_P23_start.cif` |
| Table 2, Table 4 and Sec. 2.7 (bond-valence sums, cutoff test) | `scripts/analysis/bvs.py`; `calculations/09_rev1/bvs_kes.py`, `bvs_kes.log` |
| Table 3 (site energies, ONCV) | `calculations/03_saf_relax/safrel.out.gz`, `calculations/04_site_ABC/siteB2.out.gz`, `siteA.out.gz`, `siteC3b.out.gz`, `calculations/09_rev1/H3/siteD1.out.gz`, `siteD2.out.gz`, `siteCp.out.gz`; `calculations/09_rev1/sonuc_h3.py` |
| Table 3 (PAW, U = 0, 4, 6 eV) | `calculations/08_paw_U/u{A,B,C}{0,4,6}.out`, `u_ozet.log`, `u_ozet6.log`; `scripts/analysis/u_ozet.py` |
| Table 4 (orbital weights, Löwdin populations, ELF maxima) | `calculations/08_paw_U/proj_u*0.out.gz`, `pdos_u*0/pdos_ozet.dat`; `scripts/analysis/pdos_topla.py`, `pdos_vbm.py`, `pdos_pencere.py`, `elf_profil.py`, `elf_nokta.py`; PseudoDojo: `calculations/10_pdtest`, `scripts/analysis/pd_tablo.dat`, `pd2_tablo.dat` |
| Table 5 (dependence on U) | `calculations/09_rev1/H1`, `calculations/09_rev1/H2`, `calculations/08_paw_U/uS*`; `calculations/09_rev1/sonuc_h2.py`, `H1/h1_pdos_ozet.py`, `pdos_ozet.py`, `rev1_sonuc_041226.log` |
| Table 6, Fig. 6 (formation energies), hull (Sec. 3.5) | `scripts/analysis/eform.py`; `calculations/06_referans` |
| Table 4 (COHP rows, LOBSTER charges), Fig. 5 | `calculations/09_rev1/H4/*/ICOHPLIST.lobster`, `COHPCAR.lobster.gz`, `CHARGE.lobster`; `calculations/09_rev1/gen_h4.py`, `h4_detay.log`; `scripts/figures/fig5_cohp.py` |
| Gaps by electron counting, N↑/N↓ | `calculations/05_ozellik/dosSaf.out`, `dosB.out`; `scripts/analysis/sayim_gap.py`; `calculations/09_rev1/kenar.py`, `kenar_08.log` |
| Bi displacement and Bi–O / Fe–O distances, comparison with the neutron structure | `scripts/analysis/kafes_bi.py`, `radaev_geo.py`, `bitet.py`, `site_tespit.py` |
| Framework Bi<sup>3+</sup> ELF control (Sec. 3.1) | `scripts/analysis/elf_tarama.py` (with `yama_tarama.py`), `tr2_tablo.dat`, `tr2.log`, `yon_kafes.py`, `yon_kafes.log` |
| Fig. 1 | `structures/`, `data/figure_data/sekil_v2/*_relax.xsf`; `scripts/figures/fig1_structure.py` |
| Fig. 2 | `data/figure_data/sekil_v2/fig2a_*.npz` (from `scripts/analysis/fig2a_kesit.py`), `fig4b_elf.dat` (from `fig4b_veri.py`); `scripts/figures/fig2_elf.py` |
| Fig. 3 | `calculations/09_rev1/H1/h1_pdos_U*.csv`, `H1/pdos_uS2.csv`, `calculations/08_paw_U/pdos_uS{0,4,6}.csv`; `scripts/figures/fig3_pdos_vs_U.py` |
| Fig. 4 | `data/figure_data/sekil_v2/fig5b_u*0.dat` (from `scripts/analysis/fig5b_veri.py`); `scripts/figures/fig4_bitet_pdos.py` |
| TOC graphic | `scripts/figures/toc_graphic.py` |

## Notes on file names

Many file and script names are Turkish: *saf* = stoichiometric Bi<sub>25</sub>FeO<sub>40</sub>; *site* = vacancy configuration; *kenar* = band edge; *özet/ozet* = summary; *sonuç/sonuc* = result; *kafes* = framework; *topla* = sum/integrate; *pencere* = energy window; *referans* = reference phases; *özellik/ozellik* = properties; *yön/yon* = direction. Configuration labels follow the paper: A (Fe tetrahedron), B (Bi tetrahedron), C, C′ (`Cp`), D1, D2 (framework).

The figure scripts mount Google Drive and look for the data under `Research/DFT/Bi25FeO39/`; outside Colab they read the root from the environment variable `YEREL`.

## License

Data and documentation: [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Scripts: MIT (see `scripts/LICENSE`).
