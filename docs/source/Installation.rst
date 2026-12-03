Quick Install Guide
===================

This guide gives the steps to install **QUANTRA** on a computer or an HPC cluster. Like OpenMC, QUANTRA installs as a
command: once installed, ``quantra input.py`` runs a calculation from any folder and ``quantra-gui`` opens the
graphical interface. QUANTRA needs Python 3.10 or newer with NumPy, SciPy, Numba, threadpoolctl and Matplotlib; the
graphical interface also needs PySide6 and jedi. The instructions have been tested on Ubuntu 22.04 and 24.04.

1. Get the source code
**********************

.. code-block:: bash

   git clone https://github.com/mlahdour/QUANTRA.git
   cd QUANTRA

The repository is private: ask the development team for access (see :doc:`Help`). A release archive
(``Source code (zip)``) can also be downloaded from the
`Releases page <https://github.com/mlahdour/QUANTRA/releases>`_.

2. Install with conda (recommended)
***********************************

With Anaconda, Miniconda or Miniforge, from the QUANTRA folder:

.. code-block:: bash

   bash install_conda.sh          # creates the "quantra" environment, installs the quantra command and checks it
   conda activate quantra

The script creates the environment from the conda-forge channel (with ``mamba`` when it is available), installs the
``quantra`` and ``quantra-gui`` commands, and ends with a two-second solve that must give
:math:`k_{eff} = 2/7 = 0.285714`. Options:

.. list-table::
   :header-rows: 1
   :widths: 30 70

   * - Option
     - Meaning
   * - ``-n NAME``
     - environment name (default ``quantra``)
   * - ``-p VERSION``
     - Python version (default 3.11)
   * - ``--no-gui``
     - clusters and headless machines: no PySide6 and jedi
   * - ``--mkl``
     - Intel/AMD x86_64: MKL BLAS and PARDISO (``pypardiso``) for the assembled sparse solver
   * - ``--no-tests``
     - do not install pytest
   * - ``--force``
     - delete and recreate an existing environment

On Windows, or without the script:

.. code-block:: bash

   conda env create -f environment.yml
   conda activate quantra
   pip install -e .

3. Install with pip
*******************

In a Python 3.10+ environment (a virtual environment is recommended), from the QUANTRA folder:

.. code-block:: bash

   pip install -e ".[gui]"        # QUANTRA, its dependencies and the graphical interface
   pip install -e .               # command line only (clusters, no display)

``-e`` (editable) links the ``quantra`` command to this folder: a change in the code takes effect at once, without
installing again. To remove the command: ``pip uninstall quantra``.

4. Check the installation
*************************

.. code-block:: bash

   quantra --help                                   # all options
   quantra examples/1D/slab/PUa-1-0-SL.py           # 1D CPM benchmark, a few seconds
   python -m pytest tests                           # test suite (long)

5. Start QUANTRA
****************

From any folder:

.. code-block:: bash

   quantra-gui                                      # graphical interface (QUANTRA Code Editor)
   quantra examples/3D/c5g7_3d.py --format compare  # command line: Dense and TT with a comparison

The results go to ``output/`` in the folder where the command runs (``--outdir`` to change it). From the QUANTRA folder,
``python3 main.py input.py`` and ``python3 gui.py`` still work without installing the command.

.. note::

   Numba compiles the transport kernels the first time they are used and keeps them in a cache, so the first run of
   a new problem type is a few seconds slower.
