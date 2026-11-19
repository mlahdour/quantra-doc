Quick Install Guide
===================

This guide gives the steps to install **QUANTRA** on a computer or an HPC cluster. QUANTRA needs Python 3.10 or
newer with NumPy, SciPy, Numba, threadpoolctl and Matplotlib; the graphical interface also needs PySide6 and jedi.
The instructions have been tested on Ubuntu 22.04 and 24.04.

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

   bash install_conda.sh          # creates the "quantra" environment and checks it
   conda activate quantra

The script ends with a short solve that must give :math:`k_{eff} = 2/7`. Options:

.. list-table::
   :header-rows: 1
   :widths: 30 70

   * - Option
     - Meaning
   * - ``-n NAME``
     - environment name (default ``quantra``)
   * - ``--no-gui``
     - clusters and headless machines: no PySide6 and jedi
   * - ``--mkl``
     - Intel/AMD x86_64: MKL BLAS and PARDISO for the assembled sparse solver
   * - ``--force``
     - delete and recreate an existing environment

On Windows, or without the script:

.. code-block:: bash

   conda env create -f environment.yml
   conda activate quantra

3. Install with pip
*******************

.. code-block:: bash

   python3 -m pip install -r requirements.txt

On a cluster without a display, PySide6 and jedi can be left out: the command line does not need them.

4. Check the installation
*************************

.. code-block:: bash

   python3 main.py examples/1D/slab/PUa-1-0-SL.py      # 1D CPM benchmark, a few seconds
   python3 -m pytest tests                              # test suite

5. Start QUANTRA
****************

.. code-block:: bash

   python3 gui.py                                      # graphical interface
   python3 main.py examples/2D/c5g7_2d.py --help       # command line, all options

.. note::

   Numba compiles the transport kernels the first time they are used and keeps them in a cache, so the first run of
   a new problem type is a few seconds slower.
