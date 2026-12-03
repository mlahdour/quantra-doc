Welcome to QUANTRA's documentation
==================================

**QUANTRA** (QUantum Algorithm for Neutron TRAnsport) is a Python 3 code for multigroup neutron transport
benchmark calculations in one, two and three dimensions. Every solver is available in two formats that can be run
side by side:

* the **Dense format**, which stores every array in full and is the reference, and
* the **Tensor Train (TT) format**, a quantum-inspired low-rank format (the matrix product state of many-body
  quantum physics) in which operators and fluxes are stored as chains of small cores, with one tolerance that
  controls the accuracy.

QUANTRA solves the k-eigenvalue problem with two transport methods:

* the **Collision Probability Method (CPM)** for 1D slab, cylinder and sphere geometries and 2D pin cells, with the
  TT-CPM solver (TT-GMRES, TT-ALS or TT-MALS inside the inverse power method), and
* the **discrete ordinates method (S**\ :sub:`N`\ **)** with diamond differences for 2D and 3D Cartesian lattices of
  pin cells (C5G7), with matrix-free transport sweeps and GMRES in the Dense format, and the TT sweep, TT-GMRES and
  the low-rank angular method of Peng and McClarren in the TT format.

.. image:: _images/quantra_showcase.gif
   :width: 100%
   :alt: QUANTRA in action on the C5G7 3D benchmark: the QUANTRA Code Editor and the command line running Dense
         and TT side by side, with the 3D geometry, the radial and axial geometry, the scalar flux over the energy
         groups, the pin power and the power peaking factor

QUANTRA installs as a command, like OpenMC (:doc:`Installation`). It can be used from the **command line**
(``quantra input.py``), for scripts, batch jobs and HPC clusters, or from the **graphical interface**
(``quantra-gui``), the QUANTRA Code Editor written with
`PySide6 <https://pypi.org/project/PySide6/>`_, which edits inputs, runs the Dense format, the TT format or both,
launches S\ :sub:`N` order × mesh studies, and plots the geometry, scalar flux, power and power peaking factor.

.. image:: _images/gui_editor.png
   :width: 100%
   :alt: QUANTRA Code Editor running the C5G7 3D benchmark in the Dense vs TT mode

.. admonition:: Source code and tutorial video
   :class: note

   * Source code: `github.com/mlahdour/QUANTRA <https://github.com/mlahdour/QUANTRA>`_
   * Tutorial video: :doc:`Tutorial` (install, run from the command line and the GUI, read the results)

**QUANTRA's main features are:**

* free and open-source software with a research and educational purpose;
* steady-state multigroup k-eigenvalue transport in 1D, 2D and 3D (isotropic scattering; linearly anisotropic
  scattering in CPM through the transport correction);
* CPM in 1D (slab, cylinder, sphere; Sood et al. analytical benchmarks) and for 2D pin cells;
* S\ :sub:`N` with diamond differences on 2D and 3D Cartesian lattices with cylindrical pins (C5G7 2D and 3D);
* Dense and Tensor Train formats, and a comparison mode that reports k-effective, flux difference, runtime and
  peak memory of both;
* level-symmetric, product and Legendre-Chebyshev quadratures (any even order, S32 and S100);
* Python input files, a command-line interface and a graphical interface;
* computed results: :math:`k_{eff}`, scalar flux, power, pin power peaking factor, iteration history, runtime and
  memory.

The code, including the graphical user interface, is developed and maintained by Dr.
`Mohamed LAHDOUR <https://www.ku.ac.ae/college-people/dr-mohamed-lahdour>`_, Dr.
`Khurrum Saleem Chaudri <https://www.ku.ac.ae/college-people/khurrum-saleem-chaudri>`_,
`Mohammad Alrwashdeh <https://www.ku.ac.ae/college-people/mohammad-alrwashdeh>`_ and Prof.
`Saeed A. Alameri <https://www.ku.ac.ae/college-people/saeed-alameri>`_ of the
`Department of Mechanical and Nuclear Engineering <https://www.ku.ac.ae/academics/college-of-engineering/department/department-of-mechanical-and-nuclear-engineering>`_
and the `Emirates Nuclear Technology Center (ENTC) <https://www.ku.ac.ae/research-field/emirates-nuclear-technology-center-entc>`_,
Khalifa University of Science and Technology, Abu Dhabi, United Arab Emirates, in collaboration with the
Technology Innovation Institute (TII), with funding from Khalifa University and the Emirates Nuclear Energy Company
(ENEC).

.. admonition:: Recommended publication for citing
   :class: tip

   M. Lahdour, K. S. Chaudri, A. Alhajri, T. O. Maciel, A. Cammi, M. K. Riahi, N. J. M. Faraj, A. N. Alkhoori,
   M. Alrwashdeh, L. Aolita, S. A. Alameri, "A tensor train collision probability method for neutron transport
   equation", *Progress in Nuclear Energy* 200 (2026) 106506.
   `doi:10.1016/j.pnucene.2026.106506 <https://doi.org/10.1016/j.pnucene.2026.106506>`_

.. toctree::
   :maxdepth: 2
   :caption: Contents:

   Installation
   Guide
   Tutorial
   Theory
   Examples
   License
   Publications
   Help
   developers
