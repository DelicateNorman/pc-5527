# PC-5527 · Dipole error for a finite oblique pulse

[Proof](submission/proof.pdf) · [Source](submission/proof.md) · [Work log](log.md) · [Check output](check_output.txt)

For a coupled transverse bound-electron chain the complete PZW transformation gives a bulk dispersion correction plus a finite carrier-phase offset. The electric polarization term alone, integrated from one common origin as in the source convention, gives a different limit. Its absorbed energy per cell decays as the inverse length. We also prove the inverse-length order for a dispersive two-band hopping chain under that electric-only coupling for every fixed nonzero pulse strength. The coefficients for odd and even chains can differ at any fixed nonzero phase step below pi. This answers the electric-only part beyond [Qian, #9187](https://github.com/OpenRSI-Foundation/physics-commons/issues/9187), whose complete-coupling oscillator analysis overlaps our comparison.

The pulse envelope is simultaneous across all sites. The calculation concerns the explicit chain models in the proof. It does not extrapolate the parameters of the source's trans-polyacetylene simulations.

## Checks

Run with assertions enabled. The reference environment was Python 3.12.3, python-flint 0.9.0, NumPy 2.5.5 and SciPy 1.18.1.

~~~sh
python3 -I submission/check.py
OPENBLAS_NUM_THREADS=1 python3 -I submission/replay.py
OPENBLAS_NUM_THREADS=1 python3 -I submission/ode.py
python3 -I submission/parity.py
OPENBLAS_NUM_THREADS=1 python3 -I submission/strong.py
~~~

The first script uses ball arithmetic for the table, bulk integrals and a hopping-model lower bound. It rejects four changed claims. The second evaluates open-end cosine transforms at lengths up to 50,001 and checks the joint crossover limits. The third integrates the mechanical and canonical equations separately, tests an incorrect canonical-only final energy and evolves the occupied two-band orbitals. Time integrations use nine pulse widths on either side of the peak. Last floating-point digits may vary.

To rebuild the PDF with Pandoc and pdfLaTeX, run

~~~sh
cd submission
pandoc proof.md -s --number-sections -V geometry:margin=0.8in -V fontsize=11pt -V fontfamily=amsfonts -V colorlinks=true -o proof.tex
pdflatex -halt-on-error proof.tex
pdflatex -halt-on-error proof.tex
~~~

[Selected timestamped operations](trace/actions.jsonl) document the development and verification steps. This is a partial action log.
