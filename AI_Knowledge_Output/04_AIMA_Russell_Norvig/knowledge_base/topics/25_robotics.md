---
source: AIMA 2nd edition, Chapter 25 "Robotics" (book p.901–946; PDF p.930–975)
topics: [robotics, sensors, localization, motion planning, control]
last_processed: 2026-12-09
---

# Chương 25. Robotics — Robot học (AIMA 2e)

## Bản đồ tiết mục (Section map)

| Mục | Tiêu đề | Tóm tắt 1 dòng | Trang PDF |
|---|---|---|---|
| 25.1 | Introduction | Physical agents; three categories | 930–931 |
| 25.2 | Robot Hardware | Sensors and effectors | 932–935 |
| 25.2 ▸ | Sensors | Range, imaging, proprioceptive, force | 932–933 |
| 25.2 ▸ | Effectors | DOF, holonomy, locomotion | 933–935 |
| 25.3 | Robotic Perception | Filtering and models | 936–944 |
| 25.3 ▸ | Localization | Tracking, global, kidnapping | 937–941 |
| 25.3 ▸ | Mapping | SLAM, EKF covariance | 942–944 |
| 25.3 ▸ | Other types of perception | Odours, non-probabilistic variables | 944 |
| 25.4 | Planning to Move | Compliant motion; two families | 945–950 |
| 25.4 ▸ | Configuration space | Workspace versus joint space | 945–948 |
| 25.4 ▸ | Cell decomposition methods | Grids, mixed cells, subdivision | 948–950 |
| 25.4 ▸ | Skeletonization methods | Voronoi, roadmaps | 951 |
| 25.5 | Planning uncertain movements | MDP, POMDP, coastal navigation | 952–955 |
| 25.5 ▸ | Robust methods | Bounded error; fine motion | 953–955 |
| 25.6 | Moving | Inertia; forces, not positions | 955–960 |
| 25.6 ▸ | Dynamics and control | P, PD, PID control | 956–958 |
| 25.6 ▸ | Potential field control | Attractive and repellent fields | 958–959 |
| 25.6 ▸ | Reactive control | Hexapod AFSM; emergent behavior | 959–960 |
| 25.7 | Robotic Software Architectures | Reactive plus deliberative | 961–963 |
| 25.7 ▸ | Subsumption architecture | AFSMs, timers, messages | 961–962 |
| 25.7 ▸ | Three-layer architecture | Reactive, executive, deliberate | 962–963 |
| 25.7 ▸ | Robotic programming languages | Behavior language, GRL, RAPS, GOLOG, CES, ALisp | 963 |
| 25.8 | Application Domains | Eight domains | 964–966 |
| 25.9 | Summary | Recap of the chapter | 967–968 |
| — | Bibliographical notes | Čapek, Unimate, Shakey, RoboCup | 968–971 |
| — | Exercises 25.1–25.8 | MCL, kinematics, Voronoi | 971–975 |

*Bản trích không in số mục con; ▸ chỉ thứ tự xuất hiện.*

## Tóm tắt (Summary)

Robotics concerns agents that manipulate the physical world, so sensors and effectors matter as much as the program. The chapter runs from hardware through perception (localization, mapping, SLAM) to motion: planning in configuration space, planning under uncertainty, and executing motion with controllers, potential fields or reactive machines. It closes with layered architectures and application domains.

## Nội dung chi tiết

### 25.1 Introduction: physical agents (PDF 930–931)

Effectors — legs, wheels, joints, grippers — assert forces on the world; sensors — cameras, ultrasound, gyroscopes — perceive it; an actuator is only the control line. Manipulators, over a million installed worldwide, are anchored, while mobile robots span NAVLAB, UAVs, AUVs and Sojourner on Mars (1997), and humanoids such as Honda's P3 and Asimo are hybrids lacking anchor rigidity. Environments are partially observable, stochastic, dynamic and continuous, and crashes hurt, so prior knowledge is essential.

### 25.2 Robot hardware: sensors (PDF 932–933)

Passive sensors observe; active ones emit energy and read the reflection, at the cost of power and interference. Sonar suits AUVs but, with poor angular resolution, only near-range avoidance on land; laser scanners serve mobile robots, while tactile sensors and GPS cover the short and long ends — two dozen satellites, metres, millimetres with differential, but not indoors. Proprioceptive sensors give shaft-decoder joint angles and odometry, drifting as wheels slip; force and torque sensors, in three translational and three rotational directions, let a one-ton arm screw in a bulb unbroken.

### 25.2 Robot hardware: effectors (PDF 933–935)

One degree of freedom (DOF) per independent direction; a free AUV has six defining its kinematic pose, the dynamic state adding a rate for each. Six DOF place an object at a point with an orientation, as the Stanford Manipulator does with five revolute and one prismatic joint; a car has three effective but two controllable DOF, hence nonholonomic, unlike holonomic arms. Legs cross rough terrain but are slow on flat ground; electric motors dominate actuation.

### 25.3 Robotic perception: filtering and localization (PDF 936–941)

Filtering computes $P(X_{t+1}\mid z_{1:t+1},a_{1:t})$ by integration, from a motion model and a sensor model. Localization comes as tracking, global localization, or the kidnapping problem: pose is $(x_t,y_t,\theta_t)$ and actions are translational and rotational velocities. Landmark models sense range and bearing, range-scan models fixed beams needing no landmark identification. Monte Carlo localization is particle filtering — sample, weight by range likelihood, resample. Kalman filters keep one Gaussian, closed only under linear models, so the EKF linearizes about the mean; unidentifiable landmarks make the posterior multimodal — data association.

### 25.3 Mapping and other perception (PDF 942–944)

SLAM infers $P(X_{t+1},M\mid z_{1:t+1},a_{1:t})$ over pose and an unknown-sized map. EKF-SLAM keeps a Gaussian whose mean has dimension $2n+3$ and covariance $(2n+3)^2$; time and memory are quadratic in $n$. Because one Gaussian holds every correlation, re-observing one landmark shrinks the uncertainty of the pose and all others. Robots also estimate temperature and odours this way, and some use variables without physical meaning.

### 25.4 Configuration space (PDF 945–948)

Planning works in configuration space — location, orientation, joint angles — because paths there are continuous. A two-joint arm can be written in workspace by elbow and gripper coordinates, which suits collision checking but admits unattainable points from the rigid forearm. Joint angles are better: kinematics maps them out easily, but inverse kinematics is hard and seldom unique — zero to two solutions for a two-link arm, infinitely many for most industrial robots. A plain vertical obstacle becomes a nonlinear, concave shape bearing the gripper's outline.

### 25.4 Cell decomposition methods (PDF 948–950)

Cell decomposition splits free space into cells within which a path is trivial, turning planning into graph search. In a regular grid, cell values hold the shortest-path cost to the goal, computed by value iteration. Cells grow exponentially with dimension, and mixed cells make the planner unsound if traversed or incomplete if excluded; recursive subdivision repairs this, given a bound on the narrowest passageway. Grid paths also hug obstacles, so a potential cost growing with distance to the nearest obstacle is added.

### 25.4 Skeletonization methods (PDF 951)

Skeletonization collapses free space to a one-dimensional skeleton. The Voronoi graph is the set of points equidistant to two or more obstacles: the robot moves straight to it, follows it to the point nearest the target, then leaves straight. Paths maximize clearance but are not shortest and extend poorly to higher dimensions. Probabilistic roadmaps use 400 random free configurations, joined when a straight line between them stays free; the method is only probabilistically complete, but failure probability can be bounded.

### 25.5 Planning uncertain movements (PDF 952–955)

Most robots extract the most likely state and plan deterministically, which fails once uncertainty is large. With uncertain transitions only, an MDP yields an optimal policy — a navigation function following the value function's gradient. Partial observability gives a POMDP whose policy takes the whole belief state as input, enabling information-gathering actions, but exact techniques do not exist for continuous spaces; coastal navigation, hugging known landmarks, is the practical heuristic. Robust methods assume bounded, unquantified error instead: fine-motion planning emits guarded motions — a command plus a termination predicate, typically a compliant motion that slides on contact. With a velocity uncertainty cone, a plan moves first to one side of a narrow hole, then slides in, so all trajectories terminate at the bottom barring surface irregularities.

### 25.6 Moving: dynamics and control (PDF 956–958)

Inertia forbids arbitrary paths except at arbitrarily slow speed, and robots exert forces rather than specify positions. A dynamic model adds velocities and uses differential equations; planning with it would perform better, but the curse of dimensionality keeps kinematic planners, a controller closing the gap. A P controller sets $a_t=K_p(y(t)-x_t)$; with $K_p=1$ the arm vibrates violently from inertia, and $K_p=0.1$ only slows the oscillation, since without friction it is a spring law. A derivative term gives the PD controller ($K_p=0.3$, $K_D=0.8$ gave a smooth path); adding an integral term removes systematic error at the price of oscillation risk.

### 25.6 Potential field and reactive control (PDF 958–960)

Potential fields generate motion directly, an attractive force to the goal plus a repellent field giving one global minimum at the target, computable in real time by gradient descent — far cheaper than planning, which is exponential in the DOF. But local minima trap the robot, so fields are local control needing global planning; they ignore velocity and fail at speed. Where models are unobtainable, as for a hexapod with twelve DOF, reactive control serves: a cyclic leg pattern keeping three opposite legs down, plus retracting and lifting a blocked swing higher. Behaviour emerging from a simple controller meeting a complex environment is emergent behavior.

### 25.7 Robotic software architectures (PDF 961–963)

Reactive control is sensor-driven and suits millisecond decisions but rarely solves global problems; deliberate control handles those, so most systems are hybrids. The subsumption architecture (Brooks, 1986) composes augmented finite state machines (AFSMs) whose nodes test sensors, arcs emit messages and timers clock transitions, building bottom-up from legs to gait to avoidance. It escapes an eighteen-dimensional configuration space but suits only local tasks. The three-layer architecture is the popular hybrid: reactive (millisecond), executive (about a second, sequencing via-points and hosting localization), deliberate (about a minute, planning with models); languages include the behavior language, GRL, RAPS, GOLOG, CES and ALisp.

### 25.8 Application domains (PDF 964–966)

Industry and agriculture: welding, painting, assembly; a Carnegie Mellon project stripped ship paint about 50 times faster than people. Transportation: delivery helicopters, automatic wheelchairs, straddle carriers, and indoor gofers such as Helpmate in dozens of hospitals, many needing inductive loops, beacons or GPS. Hazardous work: Chernobyl and Three Mile Island cleanup, search after the World Trade Center collapse, bomb disposal, minefield clearance — mostly teleoperated. Exploration, health care, personal services, entertainment and human augmentation follow, from Mars rovers to surgical robots.

### 25.9 Summary, historical notes, exercises (PDF 967–975)

The summary restates the chapter's main points, from sensors and effectors through filtering, configuration-space planning, PID execution, potential fields and three-layer architectures. The notes trace "robot" to Čapek's 1921 *R.U.R.*, the word coined by his brother Josef in 1917; Asimov used "robotics" in 1950; Unimate was sold to General Motors in 1961 and PUMA followed in 1978, with about a million robots now operating, over half in Japan. Exercises cover MCL bias and implementation, inverse kinematics, Voronoi computation, maze controllers, a hexapod gait AFSM, and a robot built from four blindfolded humans.

## Số liệu & dữ kiện

| Item | Value | Trang PDF |
|---|---|---|
| Industrial manipulators | over 1 million worldwide | 930 |
| GPS | two dozen satellites; differential gives mm | 933 |
| DOF | AUV 6; Stanford arm 5R+1P; car 3/2 | 933–934 |
| Hexapod | 12 leg DOF; 18 with pose | 960, 962 |
| EKF-SLAM | mean $2n+3$, covariance $(2n+3)^2$ | 942–943 |
| Roadmap | 400 random points | 951 |
| Gains | $K_p=1$; $K_p=0.1$; $K_p=0.3$, $K_D=0.8$ | 956–958 |
| Layer cycles | milliseconds; ~1 s; ~minutes | 962–963 |
| RoboCup | 1995; 2050 humanoid goal | 969–970 |

## Ngoại lệ & cảnh báo (Exceptions & warnings)

- Sonar suits only near-range avoidance; GPS fails indoors and under water; odometry drifts as wheels slip.
- Gaussian beliefs need linear models; EKF linearization is local; unidentifiable landmarks give multimodal posteriors.
- SLAM cost is quadratic in landmarks and the map size is unknown a priori.
- Mixed cells make grid planning unsound or incomplete; roadmaps are only probabilistically complete.
- Exact POMDP solution is unavailable in continuous spaces; robust plans optimize the worst case.
- A P controller oscillates without friction; the integral term risks oscillation.
- Potential fields have local minima; subsumption cannot integrate data over time.
- `[KHÔNG RÕ: tiêu đề "25.1" không hiện trong bản trích; khối chữ đầu chương bị OCR trộn từ khoá in hoa]`.
- `[KHÔNG RÕ: công thức (25.1), mô hình landmark/range-scan và phương trình P/PD/PID mất ký hiệu]`.

## Nguồn gốc (Provenance)

- Nguồn: `raw/book/chapters/25_robotics.md`, AIMA 2nd edition PDF, trang PDF 930–975 = trang sách 901–946 (trang sách = N − 29).
- Running header: §25.2 (p.903), §25.3 (p.907), §25.4 (p.917), §25.5 (p.923), §25.6 (p.927), §25.7 (p.933), §25.8 (p.935), §25.9 (p.939); phần mở đầu không in số mục.
- Hình 25.1–25.26: phần cứng, sensing, SLAM, planning, control, bài tập.
- Chân trang: actuator vs effector (p.901); "kinematic" từ tiếng Hy Lạp (p.904); dung beetle p.37 (p.933).

## Chủ đề liên quan

- [24_perception.md](24_perception.md) — computer vision feeding robotic imaging sensors.
- [12_planning_real_world.md](12_planning_real_world.md) — conformant planning, the extreme robust method.
- [17_making_complex_decisions.md](17_making_complex_decisions.md) — MDP, POMDP and policies behind §§25.4–25.6.
