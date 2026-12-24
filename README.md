# Autonomous Systems Foundations

Python scripts I wrote in Spyder covering investigated basics of estimation, dynamics, and control for autonomous systems. 
The triple goals of this project were to: (1) understand closed-loop principles & how PID algorithms work by constructing & visualizing one of their prominent applications, (2) reinforce calculus + physics knowledge from classes, and (3) practice modeling via Spyder & interpreting graphical outputs. 

## What's contained in this repo...

* **linear_least_squares.py**: Regression!! Fits a quadratic curve to a few data points using the normal equation. Aka: how robots take sensor data (which may include some inaccuracies) & interpret it as a specific mathematical function whose path can now be predicted.

<img width="358" height="259" alt="image" src="https://github.com/user-attachments/assets/61659e9b-5cd0-42a2-a2ee-eabbda33de9d" />

* **spring_mass_damper_open_loop.py**: Simulates a basic spring-mass-damper system over 40 seconds using state-space matrices and Euler integration, to reflect how a physical system will move on its own without a  controller.

<img width="1298" height="423" alt="image" src="https://github.com/user-attachments/assets/6f84e3d6-c9fc-4d41-bcbd-2d8d3b5449af" />


* **spring_mass_damper_closed_loop.py**: Addition of a PD controller (it uses $K_p$ and $K_d$ gains) to the spring-mass-damper system allows active control of its position and velocity.

<img width="1243" height="418" alt="image" src="https://github.com/user-attachments/assets/6577ef98-c308-4c2f-95d8-cde301e2f317" />


## Notes from playing w/ different parameters

* *Time step (dt):* If dt is set too high, we are assuming that the rates of change stay constant for longer than they actually do, causing the curve to become oddly jagged. Keeping it at `0.001` seems to work best.
* *Spring stiffness (k):* Setting k to a negative number makes the spring push the mass away instead of pulling it back, which makes the system unstable. (From AP Physics 1 & [Science Direct Spring Constant Guide](https://www.sciencedirect.com/topics/computer-science/spring-constant), we need the spring constant to be positive so Hooke's law, F = -kx, will exert a force in the opposite direction to displacement.)
* *Gains (Kp, Kd):* Modifying the controller gains changes the stability/divergence of the system if the gains cancel out the damping and stiffness of the spirng. (Reference for further questions: [Maple Systems PID Guide](https://maplesystems.com/pid-proportional-integral-derivative-gains/))

## How to run

I wrote and ran these in Spyder using numpy and matplotlib.

1. Open any of the scripts in Spyder.
2. Hit F5 (or the Run button) to execute.
3. The graphs will show up in Spyder's "Plots" pane. *(Note: if you run these outside of Spyder in a normal terminal, you'll probably need to add `plt.show()` at the end of the file to see the graphs!)*
