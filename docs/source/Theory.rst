Theory
======

This section describes the methods of QUANTRA: the Collision Probability Method (CPM) and the discrete ordinates
method (S\ :sub:`N`), each in the Dense format and in the Tensor Train (TT) format. Both formats solve the same
discrete equations, so any difference between them comes from the TT rounding tolerance alone.

All solvers compute the fundamental mode of the multigroup k-eigenvalue problem

.. math::

   \vec{\Omega}\cdot\nabla\psi^g + \Sigma_t^g\,\psi^g
   = \frac{1}{4\pi}\sum_{g'}\Sigma_s^{g'\to g}\phi^{g'}
   + \frac{\chi^g}{4\pi k_{eff}}\sum_{g'}\nu\Sigma_f^{g'}\phi^{g'} .

Collision Probability Method
-----------------------------

The Collision Probability Method (CPM) solves the integral form of the neutron transport equation on flat-source regions. QUANTRA uses it for 1D slab, cylinder and sphere geometries and for 2D square pin cells with concentric circles. It offers an elegant approach to handle complex geometries within the framework of integral transport theory.

Basic Equations
~~~~~~~~~~~~~~~~

The CPM begins with the integral form of the neutron transport equation:

.. math::

   \phi^g(\vec{r},\vec{\Omega}) = \int_0^\infty ds e^{-\tau^g(s)} Q^g(\vec{r}-s\vec{\Omega},\vec{\Omega})

where :math:`\tau^g(s)` is the optical path length:

.. math::

   \tau^g(s) = \int_0^s \Sigma^g(\vec{r}-s'\vec{\Omega})ds'

The scalar flux :math:`\phi^g(\vec{r})` is obtained by integrating the angular flux over all directions :math:`\vec{\Omega}`:

.. math::

   \phi^g(\vec{r}) = \int_\Omega d^2\vec{\Omega}\phi^g(\vec{r},\vec{\Omega})

Isotropic Approximation
~~~~~~~~~~~~~~~~~~~~~~~~

In most applications of the collision probability method, the fission source, flux, and scattering source are assumed to be isotropic, leading to:

.. math::

   \phi^g(\vec{r},\vec{\Omega}) = \frac{1}{4\pi}\phi^g(\vec{r})

   Q^g(\vec{r},\vec{\Omega}) = \frac{1}{4\pi}Q^g(\vec{r})

Numerical Implementation
------------------------

Dense Format
~~~~~~~~~~~~

The collision probability method leads to a matrix system in the form:

.. math::

   \left(A - \frac{1}{k_{eff}}B\right)\Phi = 0

where A is the transport and scattering matrix, B is the fission production matrix, and Φ is the flux vector.

Tensor Train Format (TT-CPM)
----------------------------

QUANTRA stores the CPM operators in the Tensor Train (TT) format. This format significantly reduces storage complexity from O(n^d) to O(dnr^2), where r is the maximum TT-rank and d is the problem dimension.

Basic TT Representation
~~~~~~~~~~~~~~~~~~~~~~~~

In TT format, a tensor T is represented as:

.. math::

   T(i_1,\ldots,i_m) = G_1(i_1)\cdots G_m(i_m)

where

- :math:`i_k` denotes the mode-k index ranging from 1 to :math:`n_k`
- :math:`G_k(i_k)` is a :math:`r_{k-1} \times r_k` matrix
- Boundary conditions require :math:`r_0 = r_m = 1`
- The values :math:`r_k, k = 1,\ldots,m` are termed interior ranks

Matrix Operators in TT Format
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

The main operators in the CPM system are transformed into TT format as follows:

1. Transport Matrix:

.. math::

   A^{TT}(i_1,\ldots,i_m,j_1,\ldots,j_m) = G^A_1(i_1,j_1)\cdots G^A_m(i_m,j_m)

2. Fission Production Matrix:

.. math::

   B^{TT}(i_1,\ldots,i_m,j_1,\ldots,j_m) = G^B_1(i_1,j_1)\cdots G^B_m(i_m,j_m)

3. Neutron Flux Vector:

.. math::

   \Phi^{TT}(i_1,\ldots,i_m) = G^\Phi_1(i_1)\cdots G^\Phi_m(i_m)

Each core is represented as a tensor with specific dimensions:

.. math::

   G^A_k \in \mathbb{C}^{r^A_{k-1}\times n_k\times n_k\times r^A_k}

   G^B_k \in \mathbb{C}^{r^B_{k-1}\times n_k\times n_k\times r^B_k}

   G^\Phi_k \in \mathbb{C}^{r^\Phi_{k-1}\times n_k\times r^\Phi_k}

Additional Operator Conversions
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Other important operators converted to tensor train format include:

1. Identity Tensor Train:

   - :math:`I^{TT}`: Identity operator in tensor train format

2. Collision Probability Tensor Train:

   - :math:`P^{TT}`: Collision probability operator in tensor train format

3. Scattering Tensor Trains:

   - :math:`S_0^{TT}`: Diagonal scattering operator
   - :math:`L^{TT}`: Lower scattering operator
   - :math:`U^{TT}`: Upper scattering operator

4. Fission Tensor Train:

   - :math:`F^{TT}`: Fission operator in tensor train format

Matrix Construction in Tensor Train Format
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

The construction of operators in tensor train format follows these steps:

1. Compute the reduced scattering collision probability:

.. math::

   W^{TT} = [I^{TT} - P^{TT}S_0^{TT}]^{-1}P^{TT}

2. Construct the transport and fission operators:

.. math::

   A^{TT} = I^{TT} - (W^{TT} \cdot L^{TT}) - (W^{TT} \cdot U^{TT})

   B^{TT} = W^{TT} \cdot F^{TT}

3. Form the eigenvalue problem in tensor train format:

.. math::

   \left(A^{TT} - \frac{1}{k_{eff}}B^{TT}\right)\Phi^{TT} = 0

Solution
~~~~~~~~

The eigenvalue problem is solved by the inverse power method. In the Dense format the operator :math:`A` is factorised
once by sparse LU and reused at every iteration. In the TT format the linear system of every iteration is solved in TT
form by **TT-GMRES** (default), **TT-ALS** (one-site alternating least squares with residual enrichment) or
**TT-MALS** (two-site modified ALS, rank-adaptive); see ``--tt-linear``.

2D pin cells
~~~~~~~~~~~~

For 2D square pin cells with concentric circles, the collision probabilities are computed by Gauss-Jacobi tracking
(Hébert's SYBT2D) with Bickley-Naylor functions and Stamm'ler normalisation, with white reflection or vacuum on the
sides.

Discrete Ordinates (S\ :sub:`N`)
----------------------------------

Diamond difference
~~~~~~~~~~~~~~~~~~

The angular variable is discretised on a quadrature set :math:`\{\vec{\Omega}_n, w_n\}` and space on Cartesian cells
(2D and 3D lattices of pin cells, with :math:`n \times n` cells per pin). For a direction
:math:`\vec{\Omega}_n = (\mu_n, \eta_n, \xi_n)` and a cell of sides :math:`\Delta x, \Delta y, \Delta z`, the cell
balance and the diamond-difference closure give the cell-centre flux from the incoming face fluxes:

.. math::

   \psi_c = \frac{q_c + \frac{2|\mu|}{\Delta x}\psi_{x,in} + \frac{2|\eta|}{\Delta y}\psi_{y,in}
   + \frac{2|\xi|}{\Delta z}\psi_{z,in}}
   {\Sigma_t + \frac{2|\mu|}{\Delta x} + \frac{2|\eta|}{\Delta y} + \frac{2|\xi|}{\Delta z}},
   \qquad \psi_{out} = 2\psi_c - \psi_{in}.

The outgoing flux stays non-negative only if :math:`\Sigma_t h / |\cos| \le 2` on every axis; QUANTRA checks this
condition before a run (see the :doc:`Guide`).

Quadratures
~~~~~~~~~~~

* **level-symmetric** sets, S\ :sub:`2` to S\ :sub:`20`;
* **product** sets: azimuthal angles per quadrant × polar angles per hemisphere;
* **Legendre-Chebyshev** sets (Peng and McClarren): :math:`N/2` azimuthal × :math:`N/2` polar angles per octant,
  any even order (S\ :sub:`32`: 2,048 directions in 3D; S\ :sub:`100`: 20,000).

Dense format: sweeps, GMRES and power iteration
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

The Dense format is matrix-free: no transport operator is stored. A **transport sweep** solves
:math:`L\psi = q` direction by direction in the order of the flow; the directions of one quadrant (2D) or octant
(3D) are swept together in blocks by Numba kernels running on all threads. Within each group the scalar flux
satisfies :math:`(I - D L^{-1} M S)\phi = D L^{-1} q`, which is solved by **GMRES** with one sweep per iteration; the
reflective boundary fluxes are part of the Krylov unknowns. The outer **power iteration** on the fission source is
accelerated by **Anderson** mixing.

For verification, the 2D Dense format can also assemble the transport operators as sparse matrices and factorise them
(the assembled-operator reference); this is only practical for small problems.

Tensor Train format for S\ :sub:`N`
-------------------------------------

In the TT format the scalar flux of each group is a tensor train over
(``[axial plane,] pin row, pin column, cells in the pin``):

.. math::

   \Phi_g(z, i_y, i_x, \ell) = C_1(z)\,C_2(i_y)\,C_3(i_x)\,C_4(\ell),

whose ranks are set by one tolerance :math:`\varepsilon` (``--tt-flux-eps``, default :math:`10^{-5}`). Repeated pins
and assemblies and smooth axial shapes make these ranks small: for the C5G7 3D scalar flux (4 × 4 cells per pin,
20 planes) the 5.8 million values become 0.64 million at :math:`\varepsilon = 10^{-5}` (9.2 × smaller).

* **TT sweep + TT-GMRES:** the within-group problem is solved by GMRES whose Krylov vectors are tensor trains; each
  operator application is a transport sweep followed by TT-SVD rounding.
* **Power iteration** with Anderson acceleration on a TT history.

Low-rank angular flux (Peng and McClarren)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

The default angular treatment of the TT format (``--tt-angular auto``) follows Peng and McClarren, *A sweep-based
low-rank method for the discrete ordinate transport equation*. The angular flux of each octant is kept in the
low-rank form

.. math::

   \Psi_o \approx X_o\,S_o\,V_o^T, \qquad \text{rank } r \text{ (``--tt-angular-rank``, default 16)},

where :math:`X_o` holds spatial modes and :math:`V_o` angular modes. One iteration has two steps:

* **K-step:** a block sweep on the :math:`r` modes (:math:`r \times r` blocks per cell) gives :math:`K = \Psi V`;
  its cost does not grow with the quadrature order. QUANTRA runs it on tiles of cells swept in parallel (column tiles
  in 3D).
* **L-step (exact):** a full sweep of every direction, projected on the spatial basis, gives :math:`L = \Psi^T X`
  without storing :math:`\Psi`; the new angular basis is :math:`V = \mathrm{orth}(L)`.

At full rank the method reproduces the full S\ :sub:`N` sweep to round-off; at reduced rank, k-effective converges to
the full S\ :sub:`N` value as the rank grows.

References
----------

* A. Hébert, *Applied Reactor Physics*, Presses Internationales Polytechnique (2009).
* I. V. Oseledets, "Tensor-Train Decomposition", *SIAM J. Sci. Comput.* 33 (2011) 2295–2317.
  `doi:10.1137/090752286 <https://doi.org/10.1137/090752286>`_
* Z. Peng, R. G. McClarren, "A sweep-based low-rank method for the discrete ordinate transport equation",
  *J. Comput. Phys.* 473 (2023) 111748. `doi:10.1016/j.jcp.2022.111748 <https://doi.org/10.1016/j.jcp.2022.111748>`_
* E. E. Lewis, W. F. Miller, *Computational Methods of Neutron Transport*, Wiley (1984).
* M. Lahdour et al., "A tensor train collision probability method for neutron transport equation",
  *Progress in Nuclear Energy* 200 (2026) 106506. `doi:10.1016/j.pnucene.2026.106506 <https://doi.org/10.1016/j.pnucene.2026.106506>`_
