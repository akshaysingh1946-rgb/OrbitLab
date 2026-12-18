# OrbitLab

**A Python-based orbital mechanics simulator for modelling and analysing spacecraft motion around Earth.**

OrbitLab is a scientific computing project that simulates spacecraft trajectories under Earth's gravitational influence. It uses numerical integration to calculate motion and provides tools to analyse orbital characteristics, energy, and collision events.

The project is built using Python, NumPy, SciPy, and Matplotlib.
## Features

- **Orbital Simulation:** Simulates spacecraft motion under Earth's gravitational field using SciPy's numerical integration.
- **Gravitational Physics:** Calculates gravitational acceleration using Newton's law of universal gravitation.
- **Orbital Analysis:** Calculates eccentricity, semi-major axis, perigee, and apogee.
- **Energy Analysis:** Calculates kinetic, potential, total, and specific orbital energy.
- **Orbit Classification:** Identifies circular, elliptical, parabolic, and hyperbolic trajectories.
- **Collision Detection:** Detects spacecraft collision with Earth and records impact conditions.
- **Trajectory Visualization:** Plots spacecraft trajectories using Matplotlib.
- **Automated Testing:** Includes pytest-based tests for physics, simulation, and orbital analysis.

## Technologies Used

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| NumPy | Numerical computations and vector operations |
| SciPy | Numerical integration using `solve_ivp` |
| Matplotlib | Orbital trajectory visualization |
| Pytest | Automated testing |
| Git & GitHub | Version control and project hosting |

## Installation

### 1. Clone the repository

```bash
git clone https://github.com/akshaysingh1946-rgb/OrbitLab.git
cd OrbitLab
```

### 2. Create a virtual environment

```bash
python -m venv .venv
```

### 3. Activate the virtual environment

**Windows PowerShell:**

```powershell
.venv\Scripts\Activate.ps1
```

### 4. Install dependencies

```bash
python -m pip install -r requirements.txt
```

## Usage

Run the simulator from the project root directory:

```bash
python main.py
```

The program will prompt you to enter:

- Spacecraft name and mass
- Initial position (X, Y, Z)
- Initial velocity (VX, VY, VZ)
- Simulation duration
- Simulation time step

After the simulation, OrbitLab displays the spacecraft's final state, orbital parameters, energy analysis, collision status, and orbital classification.

A trajectory plot is also generated to visualize the spacecraft's motion.

## Physics and Mathematical Model

OrbitLab models spacecraft motion using Newtonian two-body gravitational dynamics, assuming Earth is a spherical body and neglecting atmospheric drag and other perturbing forces.

### 1. Gravitational Acceleration

The gravitational acceleration acting on a spacecraft is:

\[
\vec{a}=-\frac{\mu}{r^3}\vec{r}
\]

Where:
- \(\mu\) is Earth's gravitational parameter.
- \(r\) is the distance from Earth's centre.
- \(\vec{r}\) is the spacecraft's position vector.

### 2. Equations of Motion

The spacecraft's motion is described by:

\[
\frac{d\vec{r}}{dt}=\vec{v}
\]

\[
\frac{d\vec{v}}{dt}=-\frac{\mu}{r^3}\vec{r}
\]

These equations are numerically integrated using SciPy's `solve_ivp`.

### 3. Orbital Parameters

OrbitLab calculates several orbital characteristics, including:

- Eccentricity
- Semi-major axis
- Perigee and apogee
- Specific orbital energy
- Orbital classification

The simulator classifies trajectories as circular, elliptical, parabolic, or hyperbolic.


## Testing

OrbitLab includes automated tests using Pytest to verify the correctness of its physics calculations, orbital simulations, and analysis functions.

To run the test suite:

```bash
python -m pytest -v
```

### Current Test Coverage

- Gravitational acceleration calculations
- Invalid position handling
- Successful orbital simulation
- Earth collision detection
- Circular orbit eccentricity
- Semi-major axis calculation
- Hyperbolic orbit classification
- Elliptical orbit classification

All 8 tests currently pass.

## Project Structure

```text
OrbitLab/
│
├── src/
│   ├── __init__.py
│   ├── environment.py
│   ├── spacecraft.py
│   ├── physics.py
│   ├── simulation.py
│   ├── analysis.py
│   ├── visualization.py
│   └── config.py
│
├── tests/
│   ├── test_physics.py
│   ├── test_simulation.py
│   └── test_analysis.py
│
├── main.py
├── requirements.txt
├── README.md
└── .gitignore
```
