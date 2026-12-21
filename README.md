# Autonomous Systems Foundations: Estimation & Control Simulations

Python simulations exploring the mathematical foundations of autonomous systems—specifically curve fitting for sensor data, open-loop physical dynamics, and closed-loop feedback control. Written and tested in the **Spyder IDE**.

## How This Connects to Autonomous Systems

Autonomous vehicles and robots rely on a continuous loop of estimating their environment, predicting physical motion, and applying corrective control:

* **Linear Least Squares (`linear_least_squares.py`):** Models how autonomous systems take noisy, discrete data points (like LiDAR or GPS readings) and fit a smooth mathematical curve ($f(x) = \beta x^2$) to estimate paths or boundaries.
* **Open-Loop Spring-Mass-Damper (`spring_mass_damper_open_loop.py`):** Simulates how a physical system behaves on its own over time using a state-space matrix ($\dot{x} = Ax$) and step-by-step numerical integration—similar to how a vehicle predicts its trajectory without active steering or braking.
* **Closed-Loop Spring-Mass-Damper (`spring_mass_damper_closed_loop.py`):** Introduces a Proportional-Derivative (PD) controller ($K_p, K_d$) to actively stabilize the system, mirroring how drones and self-driving cars use feedback loops to stay on target.

## Observations & Experiments

While testing and tweaking the parameters in Spyder, these scripts demonstrate a few key behaviors:

* **Numerical Integration Step Size (`dt`):** Using a small time step (`dt = 0.001`) produces smooth state curves over 40 seconds, whereas making `dt` too large causes the Euler approximation to lose accuracy and oscillate wildly.
* **Physical Stiffness & Damping (`k`, `c`):** A negative spring constant ($k < 0$) reverses the restoring force, pushing the mass away from equilibrium rather than pulling it back.
* **Controller Gain Tuning (`Kp`, `Kd`):** Feedback gains directly modify the effective stiffness and damping of the closed-loop system matrix ($A_{cl}$), determining whether the system settles smoothly or becomes unstable.

## Running the Code in Spyder

1. **Dependencies:** Ensure `numpy` and `matplotlib` are installed in your Python environment (included by default in Anaconda/Spyder).
2. **Execution:** Open any of the `.py` files in **Spyder** and press `F5` (or click **Run**).
3. **Viewing Plots:** Plots will render directly in Spyder's **Plots** pane (or as interactive pop-up windows depending on your graphics backend settings).

*If running from a standard terminal instead of Spyder, add `plt.show()` at the bottom of each script to display the figures.*
