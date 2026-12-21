# Foundations of Autonomous Systems: Estimation, Dynamics & Control

A collection of Python simulations demonstrating the core mathematical building blocks of autonomous vehicles and robotics: sensor curve-fitting, physical state-space modeling, and closed-loop feedback control.

## Why These Models Matter in Autonomy

Every autonomous system (drones, self-driving cars, robotic arms) relies on a continuous loop of **Perception → Prediction → Control**. Each script in this repository isolates one stage of that pipeline:

| Script | Core Concept | Role in Autonomous Systems |
| :--- | :--- | :--- |
| `linear_least_squares.py` | **Parameter Estimation** | **Perception & Localization:** Fits smooth trajectories or lane boundaries ($f(x) = \beta x^2$) to noisy, discrete sensor measurements (e.g., LiDAR or GPS) using the normal equation. |
| `spring_mass_damper_open_loop.py` | **State-Space Dynamics** | **Physics & Prediction:** Models how a physical body reacts to forces over time ($\dot{x} = Ax$) using Euler numerical integration to predict future states without active intervention. |
| `spring_mass_damper_closed_loop.py` | **PD Feedback Control** | **Actuation & Stability:** Applies Proportional-Derivative gains ($K_p, K_d$) to actively stabilize an inherently unstable system and reject disturbances. |

## Repository Structure & Experiments

### 1. Linear Least Squares (`linear_least_squares.py`)
* **Method:** Solves $\beta = (X^T X)^{-1} X^T y$ using NumPy matrix operations.
* **Output:** Plots raw discrete data points against the estimated polynomial fit.

### 2. Open-Loop Spring-Mass-Damper (`spring_mass_damper_open_loop.py`)
* **Method:** Simulates a 2nd-order mechanical system over 40 seconds ($dt = 0.001\text{ s}$) via forward Euler integration.
* **Key Takeaway:** Demonstrates how negative stiffness ($k < 0$) leads to open-loop instability and how large time steps ($dt$) introduce numerical integration error.

### 3. Closed-Loop PD Control (`spring_mass_damper_closed_loop.py`)
* **Method:** Modifies the open-loop system matrix into a closed-loop matrix ($A_{cl}$) using feedback gains $K_p$ and $K_d$.
* **Key Takeaway:** Shows how controller gains directly alter effective stiffness and damping, illustrating the boundary between system stabilization and gain-induced instability.

## Getting Started

### Prerequisites
* Python 3.8+
* `numpy`
* `matplotlib`

### Installation & Execution
```bash
# Clone the repository
git clone https://github.com
cd autonomous-systems-foundations

# Install dependencies
pip install numpy matplotlib

# Run any simulation
python3 spring_mass_damper_closed_loop.py
```

## Academic References & Further Study
The concepts implemented here align with standard undergraduate and graduate curricula in Control Theory and Autonomous Robotics:
* **Underactuated Robotics (MIT 6.832)** – Covers state-space dynamics, numerical integration, and stabilizing unstable mechanical systems.
* **Feedback Systems (Åström & Murray)** – Covers open-loop vs. closed-loop modeling, state-space representation, and PD/PID tuning.
* **Probabilistic Robotics (Thrun, Burgard, & Fox)** – Covers least-squares estimation as the mathematical foundation for Kalman Filters and localization.
