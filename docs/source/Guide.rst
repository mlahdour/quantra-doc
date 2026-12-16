User's Guide
============

This guide describes how QUANTRA is organised, how an input file is written, and how a calculation is run from the
command line or from the graphical interface.

1. Package structure
--------------------

.. code-block:: text

   QUANTRA/
   ├── pyproject.toml        package description: pip install -e . gives the quantra and quantra-gui commands
   ├── install_conda.sh      installation script (conda)
   ├── environment.yml       conda environment
   ├── requirements.txt      pip requirements
   ├── main.py               command line without installing: python3 main.py <input.py> [options]
   ├── gui.py                graphical interface: QUANTRA Code Editor
   ├── quantra/              the QUANTRA package
   │   ├── cli.py            the quantra command: quantra <input.py> [options]
   │   ├── gui_launcher.py   the quantra-gui command
   │   ├── input_reader.py   reads the Python input files
   │   ├── console.py        console output, run summary
   │   ├── study.py          S_N order x mesh studies
   │   ├── plotting.py ...   geometry, flux, power and PPF figures (2D and rotatable 3D views)
   │   └── solvers/
   │       ├── CPM1D.py, CPM2D.py, Slab.py, Cylinder.py, Sphere.py     collision probability method
   │       ├── SN2D.py, SN3D.py, dd_adapter.py, ddsn.py                discrete ordinates (diamond difference)
   │       ├── sn_kernel.py, sn_quadrature.py                          sweep kernels (Numba), quadratures
   │       ├── dense_*.py                                              Dense format: sweeps, GMRES, Anderson
   │       └── tt_*.py                                                 Tensor Train format: TT-SVD, TT sweep,
   │                                                                   TT-GMRES, low-rank angular flux
   ├── examples/             input files: 1D/ (slab, cylinder, sphere), 2D/ (C5G7), 3D/ (C5G7 unrodded, rodded A, B)
   ├── tests/                test suite (python3 -m pytest tests) and small test inputs
   ├── scripts/, tools/      helper scripts (rank scans, saved plots, OpenMC comparison)
   ├── docs/                 technical notes and this documentation (docs/source)
   ├── assets/               icons and logos of the interface
   └── output/               results (created by the runs)

2. Input files
--------------

QUANTRA input files are **Python files**. A file defines the problem and the solver reads it; the command-line options
override the settings it contains. The examples are in the ``examples/`` folder:

.. code-block:: text

   examples/
   ├── 1D/
   │   ├── slab/        CPM slab benchmarks (Sood et al. critical problems, C5G7 1D)
   │   ├── cylinder/    CPM cylinder benchmarks
   │   └── sphere/      CPM sphere benchmarks
   ├── 2D/c5g7_2d.py    S_N C5G7 2D quarter core with cylindrical pins
   └── 3D/
       ├── c5g7_3d.py           S_N C5G7 3D benchmark (unrodded) with cylindrical pins and axial layers
       ├── c5g7_3d_rodded_a.py  C5G7 3D extension, Rodded A configuration
       └── c5g7_3d_rodded_b.py  C5G7 3D extension, Rodded B configuration

2.1 One-dimensional CPM inputs
******************************

A 1D input has three parts: the materials, the geometry and the settings, packed by ``build_input``.

.. code-block:: python

   urrb = material(id=1, name="URRb",
                   total=[0.88721, 2.9727], nu_fission=[0.00209, 0.07391],
                   fission=[0.00209, 0.07391], chi=[1.0, 0.0],
                   scatter=[[0.838920, 0.04635],
                            [0.000767, 2.91830]])          # scatter[g_from][g_to]
   h2o  = material(id=2, name="H2O", ...)
   materials = [urrb, h2o]

   geometry = geometry(
       geometry_type="slab",                    # "slab", "cylinder" or "sphere"
       core=[1],
       assemblies=[{"id": 1, "assembly": [2, 1, 2]}],       # pin cells from left to right
       pin_cells=[{"id": 1, "name": "URRb", "width": [9.726784], "mat_fill": [1], "fine_mesh": [100]},
                  {"id": 2, "name": "H2O",  "width": [5.630757], "mat_fill": [2], "fine_mesh": [100]}],
       boundary=("Vacuum", "Vacuum"),            # or "Reflective"
   )

   settings = run_settings(title="URRb-H2Oa(5)-2-0-SL", reference_keff=1.0,
                           angular_discretizations=10, legendre_order=0,
                           max_iter=200, tolerance=1.0e-6)

   INPUT_DATA = build_input(materials=materials, geometry=geometry, settings=settings)

The hierarchy is ``core -> assembly ids -> pin-cell ids -> material ids``; ``fine_mesh`` gives the number of flat-source
regions of each zone.

2.2 Two-dimensional S\ :sub:`N` inputs
**************************************

2D inputs are written as plain variables (``examples/2D/c5g7_2d.py``): the settings, the pin cells, the assemblies and
the core drawn as maps seen from above, and the materials with each scattering matrix written as a matrix.

.. code-block:: python

   TITLE = "C5G7 2D benchmark"
   REFERENCE_KEFF = 1.18640          # OpenMC, +- 6 pcm
   FORMAT = "tt"                     # "dense", "tt" or "compare"
   QUADRATURE = "product"            # "level-symmetric", "legendre-chebyshev" or "product"
   SN_ORDER = 20                     # S_N order (product: azimuthal angles per quadrant)
   CELLS_PER_PIN = 8                 # n x n cells per pin
   MESH = "square"                   # "square": each pin as a square of the same area; "cylinder": volume fractions

   PITCH = 1.26                      # cm
   BOUNDARY = {"left": "Reflective", "right": "Vacuum", "bottom": "Reflective", "top": "Vacuum"}
   PIN_CELLS = {1: ("UO2", [0.54], [1, 7]), ..., 7: ("Moderator", [], [7])}   # id: (name, radii, materials in -> out)
   ASSEMBLIES = {1: UO2_ASSEMBLY, 2: MOX_ASSEMBLY, 3: WATER_ASSEMBLY}           # 17 x 17 maps of pin ids
   CORE = """
       3 3 3
       2 1 3
       1 2 3
   """
   MATERIALS = {1: {"name": "UO2", "total": [...], "nu_fission": [...], "fission": [...], "chi": [...],
                    "scatter": [[...], ...]}, ...}

Optional settings: ``TT_ANGULAR`` (``"auto"``: low-rank angular flux, the default; or ``"full"``),
``TT_ANGULAR_RANK`` (16), ``TT_EPS`` (1e-5), ``TT_MAX_RANK``, ``POLAR_ANGLES``, ``POSITIVITY_CHECK`` (``"stop"`` or
``"warn"``), ``TOL_K`` (1e-6), ``TOL_FLUX`` (1e-5), ``MAX_ITER`` (500), and ``PARAMETERS = {...}`` for any other
solver entry.

2.3 Three-dimensional S\ :sub:`N` inputs
****************************************

3D inputs are written as an ``INPUT_DATA`` dictionary (``examples/3D/c5g7_3d.py``). The settings at the top of the
file have the same meaning as in 2D, and the axial layers are listed from bottom to top:

.. code-block:: python

   SN_ORDER = 32                     # S_N order
   QUADRATURE = "legendre-chebyshev"
   TT_ANGULAR = "low-rank"           # TT format: low-rank angular flux (Peng & McClarren) or "full"
   TT_ANGULAR_RANK = 16              # rank per octant
   CELLS_PER_PIN = 4                 # n x n cells per pin
   POSITIVITY_CHECK = "stop"         # "warn" runs meshes that do not meet sigma_t h / |cos| <= 2
   AXIAL = [
       {"name": "Fuel",                  "height": 192.78, "cells": 18, "fill": "core"},
       {"name": "Upper water reflector", "height": 21.42,  "cells": 2,  "fill": "core", ...},
   ]

3. Running from the command line
--------------------------------

Once QUANTRA is installed (:doc:`Installation`), the ``quantra`` command runs an input file from any folder:

.. code-block:: bash

   quantra examples/1D/slab/PUa-1-0-SL.py
   quantra examples/2D/c5g7_2d.py --format compare --order 4 --cells 8
   quantra examples/3D/c5g7_3d.py --format tt --order 32 --tt-angular-rank 16

``python3 main.py <input.py>`` from the QUANTRA folder, or ``python -m quantra <input.py>``, does the same.

.. image:: _images/cli_run.png
   :width: 80%
   :alt: QUANTRA on the command line

Useful options (``quantra --help`` lists all of them):

.. list-table::
   :header-rows: 1
   :widths: 30 15 55

   * - Option
     - Applies to
     - Meaning
   * - ``--format dense|tt|compare``
     - all
     - Dense format, Tensor Train format, or both with a comparison table
   * - ``--workers N``
     - all
     - CPU budget (default: all visible CPUs); the Dense and TT formats use the same threads
   * - ``--max-iterations N``
     - all
     - maximum outer iterations
   * - ``--plots`` / ``--no-plots``
     - all
     - save the result figures
   * - ``--outdir DIR``
     - all
     - output folder (default ``output``)
   * - ``--tt-linear gmres|als|mals``
     - CPM
     - TT linear solver of each power iteration
   * - ``--tt-rank``, ``--tt-tolerance``
     - CPM
     - TT rank cap and rounding tolerance
   * - ``--order N``
     - S\ :sub:`N`
     - S\ :sub:`N` order: 2 ... 20 (level-symmetric), any even order (Legendre-Chebyshev, e.g. 32, 100), azimuthal
       angles per quadrant (product)
   * - ``--quadrature``
     - S\ :sub:`N`
     - ``level-symmetric``, ``product`` or ``legendre-chebyshev``
   * - ``--cells n``
     - S\ :sub:`N`
     - n × n Cartesian cells per pin
   * - ``--mesh square|cylinder``
     - S\ :sub:`N`
     - pins as equal-area squares (no mixed cells) or circles by volume fractions
   * - ``--tt-flux-eps``
     - S\ :sub:`N` TT
     - TT tolerance of the flux (default 1e-5)
   * - ``--tt-angular``, ``--tt-angular-rank``
     - S\ :sub:`N` TT
     - low-rank angular flux and its rank per octant (default 16)
   * - ``--ignore-positivity``
     - S\ :sub:`N`
     - solve even if the mesh violates :math:`\sigma_t h / |\mu| \le 2` (see below)
   * - ``--study``, ``--study-orders``, ``--study-meshes``
     - 2D/3D S\ :sub:`N`
     - discretisation study over S\ :sub:`N` orders and a mesh ladder
   * - ``--geometry-only``
     - 2D/3D S\ :sub:`N`
     - save the geometry and mesh picture without solving

.. admonition:: Positivity check of the diamond difference
   :class: warning

   The diamond-difference scheme keeps the angular flux of a cell non-negative only if
   :math:`\sigma_t h / |\cos| \le 2` along every axis and direction (in 3D: :math:`dx` with :math:`|\mu|`,
   :math:`dy` with :math:`|\eta|`, :math:`dz` with :math:`|\xi|`). When a mesh violates it, QUANTRA prints a red
   warning and makes no calculation. Use a finer mesh or a lower S\ :sub:`N` order, or run anyway with
   ``--ignore-positivity`` (``POSITIVITY_CHECK = "warn"`` in the input). The axial cells of the C5G7 3D model
   (about 10.7 cm) always need ``"warn"``.

4. Running from the graphical interface
---------------------------------------

Start the QUANTRA Code Editor from the QUANTRA icon in the applications menu or the dock (see
:ref:`desktop-launcher`), or from any folder with:

.. code-block:: bash

   quantra-gui                       # or, from the QUANTRA folder: python3 gui.py

.. image:: _images/gui_editor.png
   :width: 100%
   :alt: QUANTRA Code Editor 3.0.0 running the C5G7 3D benchmark in the Dense vs TT mode, with the live progress
         in the status bar

The window has four parts:

* the **sidebar**, with the file tree (the ``examples/`` folder opens at start), the **Simulation & Visualization**
  panel and the partner logos;
* the **editor**, with one tab per open file (input files, ``README.md``, solver logs);
* the **terminal**, a real terminal that runs in the ``quantra`` conda environment and shows the solver output;
* the **status bar**, with the selected input file on the left and the progress of the running calculation on the
  right.

4.1 Running a calculation
*************************

1. Click an input file in the file tree, or switch to its tab: the active tab sets the input used by **Solve**, the
   discretisation study and the plot buttons. The panel shows it above the Solve button (**Input:** ``c5g7_3d.py``).
   A file that is already open is shown in its tab, not opened a second time.
2. Choose the calculation mode, **Dense**, **Tensor Train** or **Dense vs TT**, the number of CPUs and the maximum
   number of iterations. When an input allows only one format (a square 2D mesh: Dense only), an orange note under
   the plot buttons says why.
3. Press **Solve k-effective** (button, green run icon, or **F5**). **Stop** (red icon, or **Shift+F5**) ends the
   calculation.
4. **Discretisation study…** opens a dialog for a study over several S\ :sub:`N` orders, each on a ladder of
   spatial meshes.

While a calculation runs, the right side of the status bar shows its progress, updated every second:

.. code-block:: text

   ●  Running c5g7_3d.py  |  Tensor Train (2 of 2)  |  it 20, k = 1.185737  |  01:15  |  RAM 1.2 GB (peak 1.4 GB)

that is, the input, the format being solved (in Dense vs TT mode, which of the two), the outer iteration and the
latest k-effective, the elapsed time and the memory of the calculation. In a discretisation study it also counts
the finished cases. At the end, the same place keeps a summary of the last run (status, time, k-effective of each
format and peak memory).

4.2 Plotting the results
************************

After the run, the **Geometry**, **Scalar Flux**, **Power** and **PPF** buttons (also in the **View** menu) plot the
results of the selected input, in a 2D or 3D view. Each figure opens in its own window. The 3D views can be rotated
with the mouse; in Dense vs TT mode the Dense and TT results are drawn side by side and turn together. In the scalar
flux window, the ← and → arrows of the toolbar (or of the keyboard) step through the energy groups. The toolbar also
pans, zooms and saves the figure. The figures are shown in :doc:`Examples`.

4.3 Past runs and comparison
****************************

**Past runs and comparison…** (button in the panel, **Run** menu, or **Ctrl+H**) lists the past calculations, newest
first: date, input, type (Solve, Dense vs TT, study case), case, format, k-effective, error against the
``REFERENCE_KEFF`` of the input in pcm, TT − Dense difference, iterations, solve time, peak memory, number of cells and
status. The list can be sorted by any column and filtered (all runs, the selected input, Solve runs or study cases).

* Select a run and press **Scalar Flux**, **Power**, **PPF** or **Geometry** (or double-click it) to plot it again;
  select the Dense and the TT row of the same run to plot them side by side.
* Select two runs and press **Compare the two selected runs**: a table gives both k-effective values and their
  difference in pcm, and the ratios of solve time, peak memory and stored data.
* **Open solver log** opens the log of the selected run in a tab.

Every finished run is kept in ``output/run_history.jsonl``. A later run of the same input and format replaces the
saved fields, so the plots are available for the latest run of each input and format; the numbers of the older runs
stay in the list.

4.4 Menus, toolbar and shortcuts
********************************

.. list-table::
   :header-rows: 1
   :widths: 15 85

   * - Menu
     - Entries
   * - File
     - New (Ctrl+N), Open (Ctrl+O), Save (Ctrl+S), Save As (Ctrl+Shift+S), Open Output Folder, Exit (Ctrl+Q)
   * - Edit
     - Undo, Redo, Cut, Copy, Paste, Find (Ctrl+F), Find Next (F3)
   * - Run
     - Solve k-effective (F5), Discretisation Study, Past Runs and Comparison (Ctrl+H), Stop (Shift+F5)
   * - View
     - Geometry, Scalar Flux, Power, PPF; Editor Theme (Dark or Light); Show Toolbar
   * - Terminal
     - Copy Full Terminal Log (Ctrl+Shift+L), Clear Terminal Output
   * - Help
     - Online Documentation (F1), Tutorial Video, About QUANTRA

The toolbar groups the frequent actions: New, Open, Save | Solve, Stop | Plot the scalar flux, Open the output
folder | Undo, Redo, Find | Documentation. Each tooltip gives the shortcut.

The editor colours Python, YAML and Markdown files, keeps long lines on one line (scroll sideways), and has a dark
theme by default; **View → Editor Theme** switches to a light theme, and the choice is kept for the next session.

The interface runs the same solver as the ``quantra`` command, so a run from the interface and a run from the command
line give the same numbers.

5. Output
---------

Results are written to the ``output`` folder (or ``--outdir``):

.. list-table::
   :header-rows: 1
   :widths: 40 60

   * - File
     - Content
   * - ``<input>_flux_dense.npz``, ``<input>_flux_tt.npz``
     - scalar flux, power, pin power and PPF, mesh, k-effective, iteration history, timings and memory
   * - ``<input>_summary.json``
     - run summary of each format
   * - ``<input>_comparison.csv``
     - Dense versus TT comparison (compare mode)
   * - ``<input>_solver.log``
     - full solver log
   * - ``<input>_results.png``, ``<input>_geometry.png``
     - figures (with ``--plots`` or ``--geometry-only``)
   * - ``<input>_study.csv``, ``.json``, ``.png``
     - order × mesh study
   * - ``run_history.jsonl``
     - every finished run (graphical interface): the list of **Past runs and comparison**
   * - ``quantra_terminal.log``, ``quantra_gui.log``
     - output of the runs started from the interface, and messages of the interface itself

At the end of a run the console prints a **Run Summary** with, for each format, k-effective, the error against the
reference in pcm, the iterations, the build and solve times, the storage and the peak memory.
