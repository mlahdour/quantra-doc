Examples
========

The input files of these examples are in the ``examples/`` folder of the repository. The results below were obtained
with QUANTRA v3.0.0; runtimes depend on the machine (2 cores for the small runs shown here).

1. One-dimensional CPM benchmarks
---------------------------------

The 1D examples are the critical benchmarks of Sood et al.,
`Analytical Benchmark Test Set for Criticality Code Verification <https://doi.org/10.1016/S0149-1970(02)00098-7>`_,
in slab, cylinder and sphere geometries (``examples/1D/slab``, ``examples/1D/cylinder``, ``examples/1D/sphere``).

1.1 Slab: URRb-H2Oa(5)-2-0-SL
*****************************

A two-group slab of URRb fuel between two water reflectors, with vacuum boundaries
(``examples/1D/slab/URRb-H2Oa(5)-2-0-SL.py``, input shown in the :doc:`Guide`).

.. image:: _images/URRb-H2Oa(5)-2-0-SL.png
   :width: 70%
   :alt: URRb-H2Oa(5)-2-0-SL geometry

Run both formats and the comparison:

.. code-block:: bash

   quantra "examples/1D/slab/URRb-H2Oa(5)-2-0-SL.py" --format compare --plots

.. code-block:: text

   Dense vs TT
     Speedup    : 0.788x (Dense time / TT time)
     Memory     : 2.13x (Dense peak / TT peak)
     Delta k    : +0.00 pcm (TT - Dense); flux L2 difference 1.9e-10

                                                     Run Summary
   ╭───────────┬─────────────┬───────┬────────────┬─────────┬─────────┬─────────┬─────────┬─────────┬────────────╮
   │ Method    │ k-effective │ Error │ Iterations │ Build s │ Solve s │ Total s │ Storage │ Peak MB │ Parameters │
   │           │             │   pcm │            │         │         │         │      MB │         │            │
   ├───────────┼─────────────┼───────┼────────────┼─────────┼─────────┼─────────┼─────────┼─────────┼────────────┤
   │ Dense IPM │    0.999426 │ -57.4 │          8 │   1.002 │   0.008 │   1.010 │   11.92 │    6.17 │    241 200 │
   │ TT IPM    │    0.999426 │ -57.4 │          8 │   0.994 │   0.288 │   1.282 │    8.64 │    2.89 │    360 620 │
   ╰───────────┴─────────────┴───────┴────────────┴─────────┴─────────┴─────────┴─────────┴─────────┴────────────╯

The Dense and TT fluxes are on top of each other (difference :math:`1.9 \times 10^{-10}`):

.. image:: _images/slab_flux.png
   :width: 100%
   :alt: URRb-H2Oa(5)-2-0-SL scalar flux

1.2 Cylinder: PUb-H2O(10)-1-0-CY
********************************

A one-group plutonium cylinder with a water reflector (``examples/1D/cylinder/PUb-H2O(10)-1-0-CY.py``):

.. image:: _images/PUb-H2O(10)-1-0-CY.png
   :width: 60%
   :alt: PUb-H2O(10)-1-0-CY geometry

.. code-block:: bash

   quantra "examples/1D/cylinder/PUb-H2O(10)-1-0-CY.py" --format compare

1.3 Sphere: PU-2-0-SP
*********************

A two-group bare plutonium sphere (``examples/1D/sphere/PU-2-0-SP.py``):

.. code-block:: text

   │ Dense IPM │    0.999617 │ -38.3 │         16 │   0.671 │   0.003 │   0.675 │    1.38 │    0.74 │     50 400 │
   │ TT IPM    │    0.999617 │ -38.3 │         16 │   0.672 │   0.095 │   0.766 │    0.96 │    0.33 │     40 220 │

1.4 All 1D benchmarks
*********************

Over twelve slab, cylinder and sphere benchmarks, the TT-CPM solver gives the same k-effective as the dense CPM
solver, up to 541 × faster and with up to 918 × less peak memory (Lahdour et al., *Progress in Nuclear Energy* 2026,
`doi:10.1016/j.pnucene.2026.106506 <https://doi.org/10.1016/j.pnucene.2026.106506>`_).

2. C5G7 2D benchmark (S\ :sub:`N`)
----------------------------------

The OECD/NEA C5G7 benchmark (NEA/NSC/DOC(2003)16): a quarter core of 2 × 2 UO\ :sub:`2`/MOX assemblies of
17 × 17 pins with a water reflector, seven energy groups, reflective boundaries on the left and bottom
(``examples/2D/c5g7_2d.py``). The reference k-effective is 1.18640 (OpenMC, ± 6 pcm).

.. image:: _images/c5g7_2d_geometry.png
   :width: 100%
   :alt: C5G7 2D geometry and pin mesh

The geometry picture (left) and the cells of one pin (right) are saved without solving by:

.. code-block:: bash

   quantra examples/2D/c5g7_2d.py --geometry-only

A small run in both formats (S\ :sub:`4` product set, 4 × 4 cells per pin, 41,616 cells; this coarse mesh needs
``--ignore-positivity``):

.. code-block:: bash

   quantra examples/2D/c5g7_2d.py --format compare --order 4 --cells 4 --ignore-positivity --plots

.. code-block:: text

   SN2D Dense | C5G7 2D benchmark
     Quadrature : product, 4 azimuthal x 1 polar per quadrant, 16 directions
     Mesh       : 204 x 204 = 41,616 cells, 4 x 4 per pin, 7 groups, pins as equal-area squares
     Solver     : matrix-free sweep + GMRES, Anderson(3)
     ...
   SN2D Tensor Train | C5G7 2D benchmark
     Solver     : TT sweep + TT-GMRES, Anderson(3), TT eps 1e-05
     ...
   Dense vs TT
     Delta k    : +0.59 pcm (TT - Dense); flux L2 difference 5.8e-05

   │ Dense SN │    1.185197 │ -101.4 │         17 │   0.004 │   3.437 │   3.441 │   16.78 │   90.29 │          - │
   │ TT SN    │    1.185203 │ -100.9 │         14 │   0.003 │   7.772 │   7.776 │    9.35 │   54.14 │          - │

The error against the reference comes from the coarse angular and spatial meshes of this small run; it falls with
the S\ :sub:`N` order and the number of cells per pin (``--study``).

Scalar flux of the seven groups (Dense format; the TT flux is the same to :math:`6 \times 10^{-5}`):

.. image:: _images/c5g7_2d_flux.png
   :width: 100%
   :alt: C5G7 2D scalar flux

Fission power density and pin power peaking factor:

.. image:: _images/c5g7_2d_power.png
   :width: 60%
   :alt: C5G7 2D power

.. image:: _images/c5g7_2d_ppf.png
   :width: 100%
   :alt: C5G7 2D pin power peaking factor

On fine meshes (up to 16 × 16 cells per pin) the TT format stays within 2.4 pcm of the Dense format, and uses
111.7 × less peak memory and runs 17.8 × faster than the 2D solver with assembled operators.

3. C5G7 3D benchmark (S\ :sub:`N`)
----------------------------------

The 3D C5G7 core (NEA/NSC/DOC(2005)16): 192.78 cm of fuel and a 21.42 cm upper water reflector, with the same
assemblies as in 2D (``examples/3D/c5g7_3d.py``). The reference k-effective of this model is 1.18367 (OpenMC, ± 6 pcm).
The guide tubes and fission chambers run through the upper reflector.

.. image:: _images/c5g7_3d_geometry.png
   :width: 60%
   :alt: C5G7 3D geometry

The radial map (a), the cells of one pin (b) and the axial x–z cut (c):

.. image:: _images/c5g7_3d_geometry_cuts.png
   :width: 100%
   :alt: C5G7 3D geometry: radial map, pin-cell mesh and axial cut

.. code-block:: bash

   quantra examples/3D/c5g7_3d.py --geometry-only
   quantra examples/3D/c5g7_3d.py --format compare

The run below uses the settings of the example file, Dense vs TT on 12 CPUs, from the graphical interface. The two
formats give :math:`k_{eff} = 1.185946` (Dense) and 1.185928 (TT), 1.8 pcm apart. The error against the reference
comes from the coarse default discretisation of the example; it falls with ``--order`` and ``--cells``.

Scalar flux, shown here for the thermal group 7 (the ← and → toolbar arrows step through the seven groups):

.. image:: _images/c5g7_3d_flux.png
   :width: 100%
   :alt: C5G7 3D scalar flux of group 7, Dense and TT solvers

Pin power, normalised to a maximum of 1:

.. image:: _images/c5g7_3d_power.png
   :width: 100%
   :alt: C5G7 3D pin power, Dense and TT solvers

Pin power peaking factor:

.. image:: _images/c5g7_3d_ppf.png
   :width: 100%
   :alt: C5G7 3D pin power peaking factor, Dense and TT solvers

At S\ :sub:`32` (Legendre-Chebyshev, 2,048 directions) with 4 × 4 cells per pin and 20 axial layers
(832,320 cells), the Dense format gives :math:`k_{eff} = 1.184593` and the TT format 1.184569 (−2.4 pcm); the TT
format needs 43.7 × less peak memory and runs 2.7 × faster.

.. note::

   The axial cells of this model (about 10.7 cm) do not meet the diamond-difference positivity condition on the
   z axis, so the example sets ``POSITIVITY_CHECK = "warn"`` (or run with ``--ignore-positivity``).

4. C5G7 3D extension: rodded configurations
-------------------------------------------

The extension of the 3D benchmark inserts control rods into the guide tubes from the top
(``examples/3D/c5g7_3d_rodded_a.py`` and ``examples/3D/c5g7_3d_rodded_b.py``). The reference k-effective is
1.12794 for Rodded A and 1.07756 for Rodded B (OpenMC, ± 6 pcm).

.. code-block:: bash

   quantra examples/3D/c5g7_3d_rodded_b.py --format compare
