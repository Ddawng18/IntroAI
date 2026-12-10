---
source: AIMA 2nd edition PDF
pdf_pages: 930-975
book_pages: 901-946
section: Chapter 25. Robotics (book p.901)
---

# Chapter 25. Robotics (book p.901)

> Trích xuất thô từ PDF gốc, trang PDF 930–975 (trang sách 901–946). Mỗi khối `## [trang N]` là một trang PDF.

## [trang 930]

In which agents are endowed with physical eflectors with which to do rnischiet 
ROBOTS 
EFFECTOR 
SENSOR 
MANIPULATOR 
MOBILE ROBOT 
UAV 
AUV 
PLANETARY ROVER 
Robots are physical agents that perform tasks by manipulating the physical world. 'To do so, 
they are equipped with effectors such as legs, wheels, joints, artd grippers. Effectors have 
a single purpose: to assert physical forces on the environment.' Robots are also equipped 
with sensors, which allow them to perceive their enviromment. Present day robotics employs 
a diverse set of sensors, including cameras and ultraso~~nd to measure the environment, and 
gyroscopes and accelerometers to measure the robot's own motion. 
Most of today's robots fall into one of three primary categories. Manipulators, or robot 
arms, are physically anchored to their workplace, for examlple in a factory assembly line 
or on the International Space Station. Manipulator motion usually involves an entire chain 
d controllable joints, enabling such robots to place their effectors in any position within 
the workplace. Manipulators are by far the most common iype of industrial robots, with 
over a million units installed worldwide. Some mobile manipulators are used in hospitals to 
assist surgeons. Few car manufacturers could survxve without robotic manipulators, and some 
manipulators have even been used to generate original artwork. 
The second category is the mobile robot. Mobile robots move about their environment 
using wheels, legs, or similar mechanisms. They have been put to use delivering food in 
hospitals, moving containers at loading docks, and similar tasks. Earlier we encountered an 
example of a mobile robot: the NAVLAB unmanned lalnd velhicle (ULV) capable of driver- 
less autonomous highway navigation. Other types of mobile robots include unmanned air 
vehicles (UAV), commonly used for surveillance, crop-spraying, and military operations, au- 
tonomous underwater vehicles (AUV), used in deep sea exploration, and planetary rovers, 
such as the Sojourner robot shown in Figure 25.l(a). 
In Chapter 2 we talked about actuators, not effectors. An actuator is a control line that communicates a 
command to an effector; the effector is the physical device itself.

## [trang 931]

902 Chapter 25. Robotics 
Figure 25.1 (a) NASA's Sojourner, a mobile robot that explored the surface of Mars in 
July 1997. (b) Honda's P3 and Asimo humanoid robots. 
The third type is a hybrid: a mobile robot equipped with manipulators. These include 
HUMANOID ROBOT the humanoid robot, whose physical design mimics the human torso. Figure 25.l(b) shows 
two such humanoid robots, both manufactured by Honda Corp. in Japan. Hybrids can apply 
their effectors further afield than anchored manipulators can, but their task is made harder 
because they don't have the rigidity that the anchor provides. 
The field of robotics also includes prosthetic devices (artificial limbs, ears, and eyes 
for humans), intelligent environments (such as an entire house that is equipped with sensors 
and effectors), and multibody systems, wherein robotic action is achieved through swarms of 
small cooperating robots. 
Real robots usually must cope with environments that are partially observable, stochas- 
tic, dynamic, and continuous. Some, but not all, robot environments are sequential and mul- 
tiagent as well. Partial observability and stochasticity are the result of dealing with a large, 
complex world. The robot cannot see around corners, and motion commands are subject to 
uncertainty due to gears slipping, friction, etc. Also, the real world stubbornly refuses to op- 
erate faster than real time. In a simulated environment, it is possible to use simple algorithms 
(such as the Q-learning algorithm described in Chapter 21) to learn in a few CPU hours from 
millions of trials. In a real environment, it might take years to run these trials. Furthermore, 
real crashes really hurt, unlike simulated ones. Practical robotic systems need to embody 
prior knowledge about the robot, its physical environment, and the tasks that the robot will 
perform so that the robot can learn quickly and perform safely.

## [trang 932]

Section 25.2. Robot Hardware 903 
So far in this book, we have taken the agent 
architecture-senlsors, effectors, and processors- 
as given, and we have concentrated on the agent program. The success of real robots depends 
at least as much on the design of sensors and effectors  that are appropriate for the task. 
Sensors 
PASSIVE SENSOR Sensors are the perceptual interface between robots and their environments. Passive sensors, 
such as cameras, are true observers of the environment: they capture signals that are generated 
ACTIVESENSOR by (other sources in 
the environment. Active sensors, such as sonar, send energy into the 
environment. They rely on the fact that this energy is reflected back to the sensor. Active 
sensors tend to provide more information than passive sensors, but at the expense of increased 
power consumption and with a danger of interference wlhen multiple active sensors are used at 
the same time. Whether active or passive, sensors can be divided into three types, depending 
on whether they record distances to objects, entire images of the environment, or properties 
of the robot itself. 
RANGE FINDER Many mobile robots make use of range finders, which are sensors that measure the 
SONAR SENSOR distance to nearby objects. One common type is the sonar sensor, also known as an ultrasonic 
transducer. Sonar sensors emit directional sound waves, which are reflected by objects, with 
some of the sound making it back into the sensor. The time: and intensity of this returning 
signal thus carry information about the distance to nearlby objects. Underwater sonar sensors 
are the technology of choice for AUVs. On land, sonar sensor;; are mainly used for near-range 
(a> (b) 
- 
Figure 25.2 (a) The SICK LMS laser range scanner; a popular range sensor for mobile 
robots. (b) Range scan obtained with a horizontally mounted sensor, projected onto a two- 
dimensional environment map.

## [trang 933]

Chapter 25. Robotics 
TACTILE SENSORS 
GLOBAL 
POSITIONING 
SYSTEM 
DIFFERENTIAL GPS 
IMAGING SENSOR 
PROPRIOCEPTIVE 
SENSOR 
SHAFT DECODER 
ODOMETRY 
INERTIAL SENSOR 
FORCE SENSOR 
TORQUE SENSOR 
DEGREE OF 
FREEDOM 
KINEMATIC STATE 
POSE 
DYNAMIC STATE 
collision avoidance, due to their limited angular resolution. Alternatives to sonar include 
radar (used primarily by aircraft) and laser. A laser range finder is shown in Figure 25.2. 
Some range sensors measure very short or very long distances. Close-range sensors 
include tactile sensors such as whiskers, bump panels, and touch-sensitive skin. At the other 
end of the spectrum is the Global Positioning System (GPS), which measures the distance 
to satellites that emit pulsed signals. At present, there are two dozen satellites in orbit, each 
transmitting signals on two different frequencies. GPS receivers can recover the distance to 
these satellites by analyzing phase shifts. By triangulating signals from multiple satellites, 
GPS receivers can determine their absolute location on Earth to within a few meters. Dif- 
ferential GPS involves a second ground receiver with known location, providing millimeter 
accuracy under ideal conditions. Unfortunately, GPS does not work indoors or underwater. 
The second important class of sensors is imaging sensors-the cameras that provide 
us with images of the environment and, using the computer vision techniques of Chapter 24, 
models and features of the environment. Stereo vision is particularly important in robotics, 
because it can capture depth information; although its future is somewhat uncertain as new 
active technologies for range imaging are being developed successfully. 
The third important class is proprioceptive sensors, which inform the robot of its own 
state. To measure the exact configuration of a robotic joint, motors are often equipped with 
shaft decoders that count the revolution of motors in small increments. On robot arms, 
shaft decoders can provide accurate information over any period of time. On mobile robots, 
shaft decoders that report wheel revolutions can be used for odometry-the measurement of 
distance travelled. Unfortunately, wheels tend to drift and slip, so odometry is accurate only 
over short distances. External forces, such as the current for AUVs and the wind for UAVs, 
increase positional uncertainty. Inertial sensors, such as gyroscopes, can help but cannot by 
themselves prevent the inevitable accumulation of position uncertainty. 
Other important aspects of robot state are measured by force and torque sensors. These 
are indispensable when robots handle fragile objects or objects whose exact shape and loca- 
tion is unknown. Imagine a one ton robotic manipulator screwing in a light bulb. It would be 
all too easy to apply too much force and break the bulb. Force sensors allow the robot to sense 
how hard it is gripping the bulb, and torque sensors allow it to sense how hard it is turning. 
Good sensors can measure forces in three translational and three rotational directions. 
Effectors 
Effectors are the means by which robots move and change the shape of their bodies. To 
understand the design of effectors, it will help first to talk about motion and shape in the ab- 
stract, using the concept of a degree of freedom (DOF). We count one degree of freedom for 
each independent direction in which a robot, or one of its effectors, can move. For example, 
a rigid free-moving robot such as an AUV has six degrees of freedom, three for its (x, y, z) 
location in space and three for its angular orientation, known as yaw, roll, and pitch. These 
six degrees define the kinematic state2 or pose of the robot. The dynamic state of a robot 
includes one additional dimension for the rate of change of each kinematic dimension. 
"Kinematic" is from the Greek word for motion, as is "cinema."

## [trang 934]

Section 25.2. Robot Hardware 905 
For nonrigid bodies, there are additional degrees of freedom within the robot itself. For 
example, in a human arm, the elbow has one degree of freedom-it can flex in one direction- 
and the wrist has three degrees of freedom-it can move up and down, side to side, and can 
also rotate. Robot joints also have 1,2, or 3 degrees of freedom each. Six degrees of freedom 
are required to place an object, such as a hand, at a particular point in a particular orientation. 
REVOLUTEJOINT The arm in Figure 25.3(a) has exactly six degrees of freedom, created by five revoliute joints 
PRISMATICJOINT that generate rotational motion and one prismatic joint that generates sliding motion. You 
can verify that the human arm as a whole has more than six degrees of freedom by a simple 
experiment: put your hand on the table, and notice that you still have the freedom to rotate 
your elbow without changing the configuration of your hand. Manipulators that have more 
degrees of freedom than required to place an end effector at a target location are easier to 
control than robots with only the minimum number of DOFs. 
(a) (b) 
Figure 25.3 (a) The Stanford Manipulator, an early robot arm with five revolute joiints (R) 
and one prismatic joint (P), for a total of six degrees of freedom. (b) Motion of a nonholo- 
nomic four-wheeled vehicle with front-wheel steering. 
For mobile robots, the DOFs are not necessarily the same as the number of actiuated ele- 
ments. Consider, for example, your average car: it can move forward or backward, ,and it can 
turn, giving it two DOFs. In contrast, a car's kinematic configuration is three-dimensional: 
on an open flat surface, one can easily maneuver a car to any (x, y) point, in any orientation. 
EFFECTIVEDOF (See Figure 25.3(b).) Thus, the car has 3 effective degrees of freedom but 2 controllable 
CONTROLLABLEDOF degrees of freedom. We say a robot is nonholonomic if it has more effective DOFs than 
NONHOLONOMIC controllable DOFs and holonomic if the two numbers are the same. Holonomic robots are 
easier to control-it would be much easier to park a car that could move sideways as well 
as forward and backward-but holonomic robots are 
als~o mechanically more complex. Most 
robot arms are holonomic, and most mobile robots are nonholonomic. 
For mobile robots, there exists a range of mechanisms for locomotion, including wheels, 
DIFFERENTIALDRIVE tracks, and legs. Differential drive robots possess two independently actuated wheels (or 
tracks), one on each side, as on a military tank. If both wheels move at the same velocity, 
the robot moves on a straight line. If they move in opposite directions, the robot turns on the 
SYNCHRODRIVE spot. An alternative is the synchro drive, in which each wheel can move and turn around 
its own axis. This could easily lead to chaos, if not for the constraint that all wheels always

## [trang 935]

906 Chapter 25. Robotics 
(a) (b) 
Figure 25.4 (a) One of Marc Raibert's legged robots in motion. (b) Sony AIBO robots 
playing soccer. (@ 2001, The RoboCup Federation.) 
point in the same direction and move at the same speed. Both differential and synchro drives 
are nonholonomic. Some more expensive robots use holonomic drives, which usually involve 
three or more wheels that can be oriented and moved independently. 
Legs, unlike wheels, can handle very rough terrain. However, legs are notoriously 
slow on flat surfaces, and they are mechanically difficult to build. Robotics researchers have 
tried designs ranging from one leg up to dozens of legs. Legged robots have been made to 
walk, run, and even hop-as we see with the legged robot in Figure 25.4(a). This robot is 
DYNAMICALLY 
STABLE dynamically stable, meaning that it can remain upright while hopping around. A robot that 
STATICALLY STABLE can remain upright without moving its legs is called statically stable. A robot is statically 
stable if its center of gravity is above the polygon spanned by its legs. 
Other types of mobile robot use vastly different mechanisms for moving about. Air- 
borne vehicles usually use propellers or turbines. Robotic blimps rely on thermal effects to 
keep themselves aloft. Autonomous underwater vehicles often use thrusters, similar to those 
used on submarines. 
Sensors and effectors alone do not make a robot. A complete robot also needs a source 
ELECTRICMOTOR of power to drive its effectors. The electric motor is the most popular mechanism for both 
PNEUMATIC 
ACTUATION manipulator actuation and locomotion, but pneumatic actuation using compressed gas and 
HYDRAULIC 
ACTUATION hydraulic actuation using pressurized fluids also have their application niches. Most robots 
also have some means of digital communication such as a wireless network. Finally, there 
has to be a body frame to hang all the bits and pieces on and a soldering iron for emergencies.

## [trang 936]

Section 25.3. Robotic Perception 907 
Perception is the process by which robots map sensor rneasurements into internal represen- 
tations of the environment. Perception is difficult because in general the sensors 
,are noisy, 
and the environment is partially observable, unpredictable, and often dynamic. As a rule of 
thumb, good internal representations have three properties: they contain enough information 
for the robot to make the right decisions, they are structured so that they can be updated ef- 
ficiently, and they are natural in the sense that internal variables correspond to natural state 
variables in the physical world. 
In Chapter 15, we saw that Kalman filters, HMMs, and dynamic Bayes nets can repre- 
sent the transition and sensor models of a partially observable environment, and we described 
both exact and approximate algorithms for updating the belief state-the posterior probabil- 
ity distribution over the environment state variables. Several dynamic Bayes net rr~odels for 
this process were shown in Chapter 15. For robotics problems, we usually include the robot's 
own past actions as observed variables in the model, as in the network shown in Figure 17.9. 
Figure 25.5 shows the notation used in this chapter: Xt is the state of the environment (in- 
cluding the robot) at time t, Zt is the observation received at time t, and 
At is the action taken 
after the observation is received. 
Figure 25.5 Robot perception can be viewed as temporal inference from sequences of 
actions and measurements, as illustrated by this dynamic Bayes network. 
The task of filtering, or updating the belief state, is essentially the same as in Chap- 
ter 15. The task is to compute the new belief state, 
P(Xt+l 
 I 
 zl,t+l, 
al,t), from the current 
belief state P(Xt ( 
 zl,t, apt-1) and the new observation 
zt+l. The principal differences are 
that (1) we condition explicitly on the actions as well as the observations, and (2) we must 
now deal with continuous rather than discrete variables. 'Thus, we modify the recursive filter- 
ing equation (15.3) to use integration rather than summation:

## [trang 937]

908 Chapter 25. Robotics 
The equation states that the posterior over the state variables X at time t + 1 is calculated 
recursively from the corresponding estimate one time step earlier. This calculation involves 
the previous action at and the current sensor measurement 
 zt+l. For example, if our goal is 
to develop a soccer-playing robot, Xt+l might be the location of the soccer ball relative to 
the robot. The posterior P(Xt 
I zpt, 
al,t-l) is a probability distribution over all states that 
captures what we know from past sensor measurements and controls. Equation (25.1) tells us 
how to recursively estimate this location, by incrementally folding in sensor measurements 
(e.g., camera images) and robot motion commands. The probability 
P(Xt+l 
I xt, at) is called 
MOTION MODEL the transition model or motion model, and 
P(zt+l ( 
 Xt+l) is the sensor model. 
LOCALIZATION Localization is a generic example of robot perception. It is the problem of determining where 
things are. Localization is one of the most pervasive perception problems in robotics, because 
knowledge about where things are is at the core of any successful physical interaction. For 
example, robot manipulators must know the location of objects they manipulate. Navigating 
robots must know where they are in order to find their way to goal locations. 
The localization problem comes in three flavors of increasing difficulty. If the initial 
TRACKING pose of the object to be localized is known, localization is a tracking problem. Traclung 
GLOBAL 
LOCALIZATION problems are characterized by bounded uncertainty. More difficult is the global localization 
problem, in which the initial location of the object is entirely unknown. Global localization 
problems turn into tracking problems once the object of interest has been localized, but they 
also involve phases where the robot has to manage very broad uncertainties. Finally, we can 
be mean to our robot and "kidnap" the object it is attempting to localize. Localization under 
KIDNAPPING 
PROBLEM such devious conditions is known as the kidnapping problem. Kidnapping is often used to 
test the robustness of a localization technique under extreme conditions. 
To keep things simple, let us assume that the robot moves slowly in a plane and that it is 
given an exact map of the environment. (An example of such a map appears in Figure 25.8.) 
The pose of such a mobile robot is defined by its two Cartesian coordinates with values J: and 
y and its heading with value 6, as illustrated in Figure 25.6(a). (Notice that we exclude the 
corresponding velocities, so this is a kinematic rather than a dynamic model.) If we arrange 
those three values in a vector, then any particular state is given by Xt = (xt, yt, 
~t)~. 
In the kinematic approximation, each action consists of the "instantaneous" specifica- 
tion of two velocities-a translational velocity vt and a rotational velocity wt. For small time 
intervals At, a crude deterministic model of the motion of such robots is given by 
f vt At cos Bt \ 
The notation 
 x refers to a deterministic state prediction. Of course, physical robots are 
somewhat unpredictable. This is commonly modeled by a Gaussian distribution with mean 
f (Xt, vt, wt) and covariance C,. (See Appendix A for a mathematical definition.)

## [trang 938]

Section 25.3. Robotic Perception 909 
(4 (b) 
Figure 25.6 (a) A simplified kinematic model of a mobile robot. The robot is shovvn as a 
circle with a mark showing the forward direction. Positions and orientations at t and t + 1 
are shown, with the updates given by vtAt and wtAt respectively. Also shown is a landmark 
at (xi, 
yi) observed at time t. (b) The range-sca
n 
sensor model. Two possible robot poses are 
shown for a given range scan (zl, zz, z3, 24). It is much more likely that the pose on the left 
generated the range scan than the pose on the right. 
Next, we need a sensor model. We will consider two kinds of sensor model. The first as- 
sumes that the sensors detect stable, recognizable features of the environment called land- 
LANDMARKS marks. For each landmark, the range and bearing are reported. Suppose the robot's state is 
xt = (xt, yt, 
19~)~ and it senses a landmark whose location is known to be (xi, 
yi)T. Without 
noise, the range and bearing can be calculated by simple geometry. (See Figure 25.6(a).) The 
exact prediction of the observed range and bearing would be 
z = h) = ( 
' (xt 
- 
xi)2 + (yt 
- 
arctan - Ot 
Again, noise distorts our measurements. To keep things simple, one might assume Gaussian 
noise with covariance 'C, 
A somewhat different sensor model is often appropriate for range scanners of the 
kind shown 
in Figure 25.2. Such sensors produce a vector of range values zt = (zl, . . . , 
zM)T, each of 
whose bearings is fixed relative to the robot. Given a pose xt, let 
Zj be the exact range along 
the jth beam direction from xt to the nearest obstacle. As before, this will be corrupted by 
Gaussian noise. Typically, we assume that the errors for the different beam directions are 
independent and identically distributed, so we have 
M 
p(zt 1 
 .,) 
= , 
n 
.-(.-2j)/2u2. 
j=1 
Figure 25.6(b) shows an example of a four-beam range scan and two possible robot poses, 
one of which is reasonably likely to have produced the observed scan and one of which is not.

## [trang 939]

910 Chapter 25. Robotics 
function MONTE-CARLO- LOCALIZATION(^, z, N, model, map) returns a set of samples 
inputs: a, the previous robot motion command 
z, a range scan with M readings zl, . . . , z~ 
N, the number of samples to be maintained 
model, a probabilistic environment model with pose prior P(Xo), 
motion model P(X1 
1x0, Ao), and range sensor noise model P(Z~ 2) 
map, a 2D map of the environment 
static: S, a vector of samples of size N, initially generated from P(Xo) 
local variables: W, a vector of weights of size N 
for i = 1 to N do 
S[i] + sample from P(X1 
1x0 = S[i] , A. = a) 
W[i] +- 1 
forj =1 to Mdo 
2 +- 
 EXACT-RANGE(J', S[i], map) 
W[i]+ W[i] . P(Z= 
zj12= 5) 
S c- 
WEIGHTED-SAMPLE-WITH-REPLACEMENT(N, S, W) 
return S 
Figure 25.7 A Monte Carlo localization algorithm using a range scan sensor model with 
independent noise. 
Comparing the range scan model to the landmark model, we see that the range scan model 
has the advantage that there is no need to identify a landmark before the range scan can be 
interpreted; indeed, in Figure 25.6(b), the robot faces a featureless wall. On the other hand, 
if there is a visible, identifiable landmark, it can provide immediate localization. 
Chapter 15 described the Kalman filter, which represents the belief state as a single 
multivariate Gaussian, and the particle filter, which represents the belief state by a collection 
of particles that correspond to states. Most modern localization algorithms use one of two 
representations of the robot's belief P(Xt 
I zpt, 
MONTE CARL0 
LOCALIZATION Localization using particle filtering is called Monte Carlo localization, or MCL. The 
MCL algorithm is essentially identical to the particle-filtering algorithm of Figure 15.15. All 
we need to do is supply the appropriate motion model and sensor model. Figure 25.7 shows 
one version using the range scan model. The operation of the algorithm is illustrated in 
Figure 25.8 as the robot finds out where it is inside an office building. In the first image, the 
particles are uniformly distributed based on the prior, indicating global uncertainty about the 
robot's position. In the second image, the first set of measurements arrives and the particles 
form clusters in the areas of high posterior belief. In the third, enough measurements are 
available to push all the particles to a single location. 
The Kalman filter is the other major way to localize. A Kalman filter represents the 
posterior P(Xt 
I 
 zpt, 
al:tpl) by a Gaussian. The mean of this Gaussian will be denoted p, and 
its covariance Xt. The main problem with Gaussian beliefs is that they are only closed under 
linear motion models f and linear measurement models h. For nonlinear f or h, the result of

## [trang 940]

Section 25.3. Robotic Perception 91 1 
(c) 
Figure 25.8 Monte Carlo localization, a particle-filter algorithm for mobile robot local- 
ization. Top: initial, global uncertainty. Middle: 
 approximately bimodal uncertainty after 
navigating in the (symmetric) corridor. Bottom: unimodal uncertainty after entering a dis- 
tinctive office.

## [trang 941]

912 Chapter 25. Robotics 
(a) (b) 
Figure 25.9 One-dimensional illustration of a linearized motion model: (a) The function 
f, and the projection of a mean p, and a covariance interval (based on ICt) into time t + 1. 
(b) The linearized version is the tangent of f at p,. The projection of the mean p, is correct. 
However, the projected covariance 
gt+l differs from 
robot 
landmark 
- 
Figure 25.10 Example of localization using the extended Kalman filter. The robot moves 
on a straight line. As it progresses, its uncertainty increases gradually, as illustrated by the 
error ellipses. When it observes a landmark with known position, the uncertainty is reduced. 
updating a filter is usually not Gaussian. Thus, localization algorithms using the Kalman filter 
LINEARIZATION linearize the motion and sensor models. Linearization is a local approximation of a nonlinear 
function by a linear function. Figure 25.9 illustrates the concept of linearization for a (one- 
dimensional) robot motion model. On the left, it depicts a nonlinear motion model f (xt, at) 
(the control 
at is omitted in this graph since it plays no role in the linearization). On the right, 
this function is approximated by a linear function 
f"(xt, at). This linear function is tangent to 
f at the point p,, the mean of our state estimate at time t. Such a linearization is called (first 
TAYLOREXPANSION degree) Taylor expansion. A Kalman Filter that linearizes f and h via Taylor expansion 
is called extended Kalman filter (or EKF). Figure 25.10 shows a sequence of estimates 
of a robot running an extended Kalman filter localization algorithm. As the robot moves, 
the uncertainty in its location estimate increases, as shown by the error ellipses. Its error 
decreases as it senses the range and bearing to a landmark with known location. The error 
finally increases again as the robot loses sight of the landmark. EKF algorithms work well if 
landmarks are easily identified. Otherwise, the posterior distribution may be multimodal, as 
in Figure 25.8(b). The problem of needing to know the identity of landmarks is an instance 
of the data association problem discussed at the end of Chapter 15.

## [trang 942]

Section 25.3. Robotic Perception 913 
Mapping 
So far, we discussed the problem of localizing a single object. In robotics, one often seeks to 
localize many objects. The classical example of such a problem is that of robotic mapping. 
Imagine a robot that is not given a map of its environment. Rather, it has to construct such a 
map by itself. Clearly, humankind has developed amazing skills in mapping places as big as 
our entire planet. So a natural problem in robotics is to devise algorithms that enable robots 
to do the same. 
In the literature, the robot mapping problem is often referred to as simultaneous local- 
SIMULTANEOUS 
LOCALIZATIONAND ization and mapping, abbreviated as SLAM. Not only must the robot construct a map, it 
MAPPING 
must do so without knowing where it is. SLAM is one of the core problems in robotics. We 
will consider the version in which the environment is fixed. This is quite difficult enough; it 
gets much worse when the environment is allowed to change while the robot moves around. 
From a statistical perspective, mapping is a Bayesian inference problem, just like lo- 
calization. If we denote the map by M and the robot pose at time t by Xt as before, we can 
rewrite Equation (25.1) to include the entire map in the posterior: 
P(Xt+l, 
M 1 
 Zl:t+l, 
a1:t) 
= 
 ~P(zt+~ 
1 
 &+I, M) 
/ 
P(Xt+l 
 1 xt, at) P(xt, 
M 
 1 
 z~t, 
a~:t-I) dxt . 
This equation actually conveys some good news: the conditional distributions needed for 
incorporating actions and measurements are essentially the same as in the robot localization 
problem. The main caveat is that the new state space-the space of all robot poses and all 
maps-has many more dimensions. Just imagine you want to represent an entire building 
in a photo-realistic way. This will probably require hundreds of millions of numbers. Each 
number will be a random variable and contributes to the enormously high dimension of the 
state space. What makes this problem even harder is 
that fact that the robot may not even 
know in advance how large its environment is. Thus, the dimensionality of M lhas to be 
adjusted dynamically during mapping. 
Probably the most widely used method for the SLAM problem is the EKE It 
is usually 
combined with a landmark sensing model and requires that the landmarks are all distinguish- 
able. In the previous section, the posterior estimate was represented by a Gaussian with mean 
p, and covariance Xt. In the EKF approach to the SLAM problem, the posterior is again 
Gaussian, but now the mean pt is a much larger .vector. It comprises not only the robot pose 
but also the location of all features (or landmarks) in the map. If there are n such features, 
this vector will be of dimension 2n + 3 (it takes two values to specify a landmark location 
and three to specify 
the robot pose). Consequently, the matrix Xt is of dimension (2n + 3) 
by (2n + 3). It possesses the following structure: 
Here Xxx is the robot pose covariance, which we already encountered in the context of lo- 
calization. CxM is a matrix of size 3 by 2n that expresses the correlation between features 
in the map and robot coordinates. Finally, XMM is a matrix of size 2n by 2n that specifies

## [trang 943]

the covariance of features in the map, including all pairwise correlations. The memory re- 
quirements for EKFs are therefore quadratic in n, the number of features in the map, and the 
updating time is also quadratic in n. 
Before delving into mathematical detail, let us study the EKF solution graphically. Fig- 
914 Chapter 25. Robotics 
- 
- 
- 
- 
- 
- + - - -@ - - 
8 
. 
------+--- 
@--&--Q-- 
. 
 I 
(a> (b) 
h 
t3 
(c> 
 (4 
Figure 25.11 EKF applied to the robot mapping problem. The robot's path is a dotted line, 
and its estimations of its own position are shaded ellipses. Eight distinguishable landmarks of 
unknown location are shown as small dots, and their location estimations are shown as white 
ellipses. In (a)-(c) the robot's positional uncertainty is increasing, as is its uncertainty about 
the landmarks it encounters. stages during which the robot encounters new landmarks, which 
are mapped with increasing uncertainty. In (d) the robot senses the first landmark again, and 
the uncertainty of all landmarks decreases, thanks to the fact that the estimates are correlated.

## [trang 944]

Section 25.3. Robotic Perception 915 
ure 25.1 1 shows a robot in an environment with eight landmarks, arranged in two rows of 
four landmarks each. Initially, the robot has no idea where the landmarks are located. We 
will suppose that each landmark is a different color, and the robot can reliably det~ect which 
is which. The robot starts at a well-defined location towards the left, but it gradually loses 
certainty as to where it is. This is indicated by the error ellipses in Figure 25.1 l(a), whose 
width increases as the robot moves forward. As the robot moves, it senses the range and 
bearing to nearby landmarks, and these observations lead to estimates of the location of these 
landmarks. Naturally, the uncertainty in these landmark estimation is closely tied 
]to the un- 
certainty in the robot's localization. Figures 25.1 1(b) and (c) illustrate the robot's belief as it 
moves further and further through its environment. 
An important detail of all these estimates-which is not at all obvious from 
cur graph- 
ical depiction-is the fact that we are maintaining a single Gaussian over all estimates. The 
error ellipses in Figure 25.11 are merely projections of this Gaussian into the subspaces of 
robot and landmark coordinates. This multivariate Gaussian posterior maintains correlations 
between all estimates. This observation becomes important for understanding what happens 
in Figure 25.1 l(d). Here the robot observes a previously mapped landmark. As a result, its 
own uncertainty shrinks tremendously. So does the uncertainty of all other landms~rks. This 
is a consequence of the fact that the robot estimate and the landmark estimates are highly cor- 
related in the posterior Gaussian. Finding out knowledge about one variable (here the robot 
pose) automatically reduces the uncertainty in all others. 
The EKF algorithm for mapping resembles the EKF localization algorithm in the previ- 
ous section. The key difference here arises from the added landmark variables in the posterior. 
The motion model for landmarks is trivial: they don't move. The function f, therefore, is the 
identity function for those variables. The measurement function is essentially the same as 
before. The only difference is that the Jacobian Ht in the EKF update equation is taken not 
only with respect to the robot pose, but also with respect to the landmark location1 that was 
observed at time t. The resulting EKF equations are even1 more horrifying than the ones stated 
before, for which reason we will simply omit them here. 
However, there is another difficulty that we have silently ignored so far: the fact that 
the size of the map M is not known in advance. Hence, the number of elements in the final 
estimate pt and Ct is unknown as well. It has to be determined dynamically as the robot 
discovers new landmarks. The solution to this problem is quite straightforward: as the robot 
discovers a new landmark, it simply adds a new element to the posterior. By initializing the 
variance of this new element to a very large value, the resulting posterior is the same as if the 
robot had known of the existence of the landmark in advance. 
Other types of perception 
Not all of robot perception is about localization and mapping. Robots also perceive the tem- 
perature, odors, acoustic signals, and so on. Many of these quantities can be estimated prob- 
abilistically, just as in localization and mapping. All that is required for such estimators 
are conditional probability distributions that characterize the evolution of state variables over 
time, and other distributions that describe the relation of measurements to state variables.

## [trang 945]

916 Chapter 25. Robotics 
However, not all working perception systems in robotics rely on probabilistic represen- 
tations. In fact, while the internal state in all our examples had a clear physical interpretation, 
this does not necessarily have to be the case. For example, picture a legged robot that at- 
tempts to lift a leg over an obstacle. Suppose this robot uses a rule by which it initially moves 
the leg at a low height, but then lifts it higher and higher if the previous height resulted in a 
collision with this obstacle. Would we say that the commanded leg height is a representation 
of some physical quantity in the world? Maybe, in that it relates to the height and steepness 
of an obstacle. However, we can also think of the leg height as an auxiliary variable of the 
robot controller, devoid of direct physical meaning. Such representations are not uncommon 
in robotics, and for certain problems they work well. 
The trend in robotics is clearly towards representations with well-defined semantics. 
Probabilistic techniques outperform other approaches in many hard perceptual problems such 
as localization and mapping. However, statistical techniques are sometimes too cumbersome, 
and simpler solutions may be just as effective in practice. To help decide which approach to 
take, experience working with real physical robots is the best teacher. 
PO'NTTO-POINT MOTION In robotics, decisions ultimately involve motion of effectors. The point-to-point motion 
problem is to deliver the robot or its end-effector to a designated target location. A greater 
COMPLIANTMOTION challenge is the compliant motion problem, in which a robot moves while being in physical 
contact with an obstacle. An example of compliant motion is a robot manipulator that screws 
in a light bulb, or a robot that pushes a box across a table top. 
We begin by finding a suitable representation in which motion planning problems can 
be described and solved. It turns out that the configuration space-the space of robot states 
defined by location, orientation, and joint angles-is a better place to work than the original 
PATHPLANNING 3D space. The path planning problem is to find a path from one configuration to another 
in configuration space. We have already encountered various versions of the path planning 
problem throughout this book; in robotics, the primary characteristic of path planning is that 
it involves continuous spaces. The literature on robot path planning distinguishes a range 
of different techniques specifically aimed at finding paths in high-dimensional continuous 
spaces. The major families of approaches are known as cell decomposition and skeletoniza- 
tion. Each reduces the continuous path-planning problem to a discrete graph search problem 
by identifying some canonical states and paths within the free space. Throughout this section, 
we assume that motion is deterministic and that localization of the robot is exact. Subsequent 
sections will relax these assumptions. 
Configuration space 
The first step towards a solution to the robot motion problem is to devise an appropriate 
problem representation. We will start with a simple representation for a simple problem. 
Consider the robot arm shown in Figure 25.12(a). It has two joints that move independently.

## [trang 946]

Section 25.4. Planning to Move 917 
Moving the joints alters the (x, y) coordinates of the elbow and the gripper. (The ann cannot 
move in the x direction.) This suggests that the robot's configuration can be described by a 
four-dimensional coordinate: (x,, ye) for the location of the elbow relative to the environment 
and (x,, y,) for the location of the gripper. Clearly, these four coordinates characterize the 
WORKSPACE full state of the robot. They constitute what is known as workspace representation, since the 
coordinates of the robot are specified in the same coordinate system as the objects it seeks to 
manipulate (or to avoid). Workspace representations are well-suited for collision checking, 
especially if the robot and all objects are represented by simple polygonal models. 
The problem with the workspace representation is that not all workspace coordinates 
are actually attainable, even in the absence of obstacles. This is because of the linkage con- 
LINKAGE straints on the space of attainable workspace coordinates. For example, the elbow position 
(x,, ye) and the gripper position (x,, y,) are always a fixed distance apart, because they are 
joined by a rigid forearm. A robot motion planner defined over workspace coordinates faces 
the challenge of generating paths that adhere to these constraints. This is particularly tricky 
because the state space is continuous and the constraints are nonlinear. 
CONFIGURATION 
SPACE It turns out to be easier to plan with a configuration space representation. Instead of 
representing the state of the robot by the Cartesian coordinates of its elements, we represent 
the state by a configuration of the robot's joints. Our example robot possesses two joints. 
Hence, we can represent its state with the two angles cp, and cpe for the shoulder joint and 
elbow joint, respectively. In the absence of any obstacles, a robot could freely take on any 
value in configuration space. In particular, when planning a path one could simply connect 
the present and the target configuration by a straight line. In following this path, the robot 
would then change its joints at a constant velocity, until a target location is reached. 
Unfortunately, configuration spaces have their 
own problems. The task of a robot is 
usually expressed in workspace coordinates, not in configuration space coordinates. For ex- 
ample, we might want a robot to move its end-effector to a certain coordinate in workspace, 
possibly with a specification of its orientation as well. This raises the question as to how 
to map such workspace coordinates into configuration space. In general the inverse of this 
problem, transforming configuration space coordinates into workspace coordinates, is sim- 
ple: it involves a series of quite obvious coordinate transformations. These transformations 
are linear for prismatic joints and trigonometric for revolute joints. This chain of coordi- 
nate transformation is known as kinematics, a term we already encountered when dliscussion 
mobile robots. 
The inverse problem of calculating the configuration of a robot whose effector location 
INVERSE 
KINEMATICS is specified in workspace coordinates is known as inverse kinematics. Calculating the inverse 
kinematics is generally hard, especially for robots with many DOFs. In particular, the solution 
is seldom unique. For our example robot arm, there are 1.wo distinct configurations for which 
the gripper takes on the same workspace coordinates as in the figure. 
In general, this two-link robot arm has between zero and two inverse kinematic solutions 
for any set of workspace coordinates. Most industrial robots have infinitely many solutions. 
To see how this is possible, simply imagine we added a third revolute joint to our example 
robot, one whose rotational axis is parallel to the {ones of the existing joint. In such a case, we 
can keep the location (but not the orientation!) of the gripper fixed and still freely rotate its

## [trang 947]

918 Chapter 25. Robotics 
(a) (b) 
Figure 25.12 (a) Workspace representation of a robot arm with 2 DOFs. The workspace 
is a box with a flat obstacle hanging from the ceiling. (b) Configuration space of the same 
robot. Only white regions in the space are configurations that are free of collisions. The dot 
in this diagram corresponds to the configuration of the robot shown on the left. 
internal joints, for most configurations of the robot. With a few more joints (how many?) we 
can achieve the same effect while keeping the orientation constant as well. We have already 
seen an example of this in the "experiment" of placing your hand on the desk and moving 
your elbow. The kinematic constraint of your hand position is insufficient to determine the 
configuration of your elbow. In other words, the inverse kinematics of your shoulder-arm 
assembly possesses an infinite number of solutions. 
The second problem with configuration space representations arises from the obsta- 
cles that may exist in the robot's workspace. Our example in Figure 25.12(a) shows several 
such obstacles, including a free hanging obstacle that protrudes into the center of the robot's 
workspace. In workspace, such obstacles take on simple geometric forms-especially in 
most robotics textbooks, which tend to focus on polygonal obstacles. But how do they look 
in configuration space? 
Figure 25.12(b) shows the configuration space for our example robot, under the specific 
obstacle configuration shown in Figure 25.12(a). The configuration space can be decomposed 
into two subspaces: the space of all configurations that a robot may attain, commonly called 
FREE SPACE free space, and the space of unattainable configurations, called occupied space. The white 
OCCUPIEDSPACE area in Figure 25.12(b) corresponds to the free space. All other regions correspond to occu- 
pied space. The different shading of the occupied space corresponds to the different objects 
in the robot's workspace; the black region surrounding the entire free space corresponds to 
configurations in which the robot collides with itself. It is easy to see that extreme values of 
the shoulder or elbow angles cause such a violation. The two oval-shaped regions on both

## [trang 948]

Section 25.4. Planning to Move 919 
CELL 
DECOMPOSITION 
Figure 25.13 Three robot configurations, shown in workspace and configuration space 
1 
sides of the robot correspond to the table on which the robot is mounted. Similarly, the third 
oval region corresponds to the left wall. Finally, the matst interesting object in configuration 
space is the simple vertical obstacle impeding the robot's workspace. This object has a funny 
shape: it is highly nonlinear and at places even concave. With a little bit of imagination the 
reader will recognize the shape of the gripper at the upper left end. We encourage the reader 
to pause for a moment and study this important diagram. The shape of this obstacle is not at 
all obvious! The dot inside Figure 25.12(b) marks the configuration of the robot, as shown in 
Figure 25.12(a). Figure 25.13 depicts three additional configurations, both in workspace and 
in configuration space. In configuration "conf-1," the gripper encloses the vertical obstacle. 
In general, even if the robot's workspace is represented by flat polygons, the shape of 
the free space can be very complicated. In practice, therefore, one usually probes a configu- 
ration space instead of constructing it explicitly. A planner may generate a configuration and 
then test to see if it is in free space by applying the robot kinematics and then checking for 
collisions in workspace coordinates. 
Cell decomposition methods 
Our first approach to path planning uses cell decomposition-that is, it decomposes the 
free space into a finite number of contiguous regions, called cells. These regions have the 
important property that the path planning problem within a single region can be solved by 
simple means (e.g., moving along a straight line). The path planning problem then becomes a 
discrete graph search problem, very much like the search problems introduced in Chapter 3. 
The simplest cell decomposition consists of a regularly spaced grid. Figure 25.14(a) 
shows a square grid decomposition of the space and a solution path that is optimal for this

## [trang 949]

920 Chapter 25. Robotics 
(a> (b) 
Figure 25.14 (a) Value function and path found for a discrete grid cell approximation of 
the configuration space. (b) The same path visualized in workspace coordinates. Notice how 
the robot bends its elbow to avoid a collision with the vertical obstacle. 
grid size. We have also used grayscale shading to indicate the value of each free-space grid 
cell-i.e., the cost of the shortest path from that cell to the goal. (These values can be com- 
puted by a deterministic form of the VALUE-ITERATION algorithm given in Figure 17.4.) 
Figure 25.14(b) shows the corresponding work space trajectory for the arm. 
Such a decomposition has the advantage that it is extremely simple to implement, but it 
also suffers from two limitations. First, it is only workable for low-dimensional configuration 
spaces, as the number of grid cells increases exponentially with d, the number of dimensions. 
Second, there is the problem of what to do with cells that are "mixed-that is, neither entirely 
within free space nor entirely within occupied space. A solution path that includes such a cell 
may not be a real solution, because there may be no way to cross the cell in the desired 
direction in a straight line. This would make the path planner unsound. On the other hand, if 
we insist that only completely free cells may be used, the planner will be incomplete, because 
it might be the case that the only paths to the goal may go through mixed cells-especially if 
the cell size is comparable to that of the passageways and clearances in the space. 
There are two ways to fix the cell decomposition method to avoid these problems. The 
first is to allow further subdivision of the mixed cells-perhaps using cells of half the original 
size. This can be continued recursively until a path is found that lies entirely within free cells. 
(Of course, the method only works if there is a way to decide if a given cell is a mixed cell, 
which is easy only if the configuration space boundaries have relatively simple mathematical 
descriptions.) This method is complete provided there is a bound on the smallest passageway 
through which a solution must pass. Although it focuses most of the computational effort on 
the tricky areas within the configuration space, it still fails to scale well to high-dimensional

## [trang 950]

Section 25.4. Planning to Move 92 1 
(a> (b) 
Figure 25.15 (a) A repelling potential field pushes the robot away from obstacles. (b) 
Path found by simultaneously minimizing path length arid the potential. 
problems because each recursive splitting of a cell creates 
 2d smaller cells. A second way 
EXACT 
DECoMPoslTloN CELL to obtain a complete algorithm is to insist on an exact cell decomposition of the free space. 
This method must allow cells to be irregularly shaped where they meet the boundaries of free 
space, but the shapes must still be "simple" in the sense that it should be easy to compute a 
traversal of any free cell. This technique requires some quite advanced geometric ideas, so 
we shall not pursue it further here. 
Examining the solution path shown in Figure 25.14(a), we can see additional difficulties 
that will have to be resolved. First, notice that the path contains arbitrarily sharp comers; a 
robot moving at any finite speed could not execute such a path. Second, notice that the path 
goes very close to the obstacle. Anyone who has driven a car knows that a parking lot stall 
with one millimeter of clearance on either side is not really a parking space at all; for the same 
reason, we would prefer solution paths that are robust with respect to small motion errors. 
We would like to maximize the clearance from obstacles while minimizing the path 
POTENTIALFIELD length. This can be achieved by introducing a potential field. A potential field is a function 
defined over state space, whose value grows with the distance to the closest obstacle. Fig- 
ure 25.15(a) shows such a potential field-the darker a configuration state, the closer it is to 
an obstacle. When used in path planning, this potential field becomes an additional cost term 
in the optimization. This induces an interesting trade-off. On the one hand, the robot seeks to 
minimize path length to the goal. On the other, it tries to stay away from obstacles by virtue 
of minimizing the potential function. With the appropriate weight between both objectives, a 
resulting path may look like the one shown in Figure 25.15(b). This figure also displays the 
value function derived from the combined cost function, again calculated by value iteration. 
Clearly, the resulting path is longer, but it is also safer.

## [trang 951]

922 Chapter 25. Robotics 
Skeletonization methods 
SKELETONIZATION The second major family of path-planning algorithms is based on the idea of skeletonization. 
These algorithms reduce the robot's free space to a one-dimensional representation, for which 
the planning problem is easier. This lower-dimensional representation is called a skeleton of 
the configuration space. 
VORONOI GRAPH Figure 25.16 shows an example skeletonization: it is a Voronoi graph of the free 
space-the set of all points that are equidistant to two or more obstacles. To do path plan- 
ning with a Voronoi graph, the robot first changes its present configuration to a point on the 
Voronoi graph. It is easy to show that this can always be achieved by a straight-line motion 
in configuration space. Second, the robot follows the Voronoi graph until it reaches the point 
nearest to the target configuration. Finally, the robot leaves the Voronoi graph and moves to 
the target. Again, this final step involves straight-line motion in configuration space. 
In this way, the original path-planning problem is reduced to finding a path on the 
Voronoi diagram, which is generally one-dimensional (except in certain non-generic cases) 
and has finitely many points where three or more one-dimensional curves intersect. Thus, 
finding the shortest path along the Voronoi graph is a discrete graph search problem of the 
kind discussed in Chapters 3 and 4. Following the Voronoi graph may not give us the shortest 
path, but the resulting paths tend to maximize clearance. Disadvantages of Voronoi graph 
techniques are that they are difficult to apply to higher dimensional configuration spaces, and 
that they tend to induce unnecessarily large detours when the configuration space is wide 
open. Furthermore, computing the Voronoi diagram can be difficult, specifically in configu- 
ration space, where the shape of obstacles can be complex. 
(a> (b) 
Figure 25.16 (a) The Voronoi diagram is the set of points equidistant to two or more 
obstacles in configuration space. (b) A probabilistic roadmap, composed of 400 randomly 
chosen points in free space.

## [trang 952]

Section 25.5. Planning uncertain movements 923 
PROBABILISTIC 
ROADMAP An alternative to the Voronoi diagrams is the probabilistic roadmap, a skeletoniza- 
tion approach that offers more possible routes, and thus deals better with wide open spaces. 
Figure 25.16(b) shows an example of a probabilistic roadmap. The graph is created by ran- 
domly generating a large number of configurations, and discarding those that do not fall into 
free space. Then, we join any two nodes by an arc if it is "easy" to reach one node from the 
other-for example, by a straight line in free space. The riesult of all this is a randomized graph 
in the robot's free space. If we add the robot's start and target configurations to this graph, 
path planning amounts to a discrete graph search. Theoretically, this approach is incomplete, 
because a bad choice of random points may leave us without any paths from start to target. 
It is possible to bound the probability of failure in terms of the number of points generated 
and certain geometric properties of the configuration space. It is also possibly to direct the 
generation of sample points towards the areas where a partial search suggests that a good 
path may be found, working bidirectionally from both the start and the goal positions. With 
these improvements, probabilistic roadmap planning tends to scale better to high-dimensional 
configuration spaces than most alternative path planning techniques. 
25.5 PLANNING UNCERTAIN MOVEMENTS 
None of the robot motion planning algorithms discussed thus far addresses a key characteris- 
tic of robotics problems: 
  uncertain^. In robotics, uncertainty arises from partial observability 
of the environment and from the stochastic (or unmodeled) effects of the robot's actions. Er- 
rors can also arise from the use of approximation algorithms such as particle filtering, which 
does not provide the robot with an exact belief state even if the stochastic nature of the envi- 
ronment is modeled perfectly. 
Most of today's robots use deterministic algorithms for decision malung, such as the 
various path planning algorithms discussed thus far. To do so, it is common practice to ex- 
MOSTLIKELY STATE tract the most likely state from the state distribution produced by the localization algorithm. 
The advantage of this approach is purely computational. Planning paths through configu- 
ration space is already a challenging problem; it would be worse if we had to work with 
a full probability distribution over states. Ignoring uncertainty in this way works when the 
uncertainty is small. 
Unfortunately, ignoring the uncertainty does not always work. In some problems the 
robot's uncertainty is simply too large. For example, how can we use a deterministic path 
planner to control a mobile robot that has no clue where it is? In general, if the robot's true 
state is not the one identified by the maximum likelihood rule, the resulting control will be 
suboptimal. Depending on the magnitude of the error this can lead to all sorts of unwanted 
effects, such as collisions with obstacles. 
The field of robotics has adopted a range of techniques for accommodating uncertainty. 
Some are derived from the algorithms given in Chapter 17 for decision making under uncer- 
tainty. If the robot only faces uncertainty in its state transition, but its state is fully observable, 
the problem is best modeled as a Markov Decision process, or MDP. The solution of an MDP

## [trang 953]

924 Chapter 25. Robotics 
is an optimal policy, which tells the robot what to do in every possible state. In this way, 
it can handle all sorts of motion errors, whereas a single-path solution from a deterministic 
planner would be much less robust. In robotics, policies are usually called navigation func- 
NAVIGATION 
FUNCTIONS tions. The value function shown in Figure 25.14(a) can be converted into such a navigation 
function simply by following the gradient. 
Just as in Chapter 17, partial observability makes the problem much harder. The result- 
ing robot control problem is a partially observable MDP, or POMDP. In such situations, 
the robot usually maintains an internal belief state, like the ones discussed in Section 25.3. 
The solution to a POMDP is a policy defined over the robot's belief state. Put differently, 
the input to the policy is an entire probability distribution. This enables the robot to base its 
decision not only on what it knows, but also on what it does not know. For example, if it 
is uncertain about a critical state variable, it can rationally invoke an information gathering 
INFORMATION action. This is impossible in the MDP framework, since MDPs assume full observability. 
Unfortunately, techniques that solve POMDPs exactly are inapplicable to robotics-there are 
no known techniques for continuous spaces. Discretization usually produces POMDPs that 
are far too large for known techniques to handle. All we can do at present is to try to keep the 
COASTAL 
NAVIGATION pose uncertainty to a minimum; for example, the coastal navigation heuristic requires the 
robot to stay near known landmarks to decrease its pose uncertainty. This, in turn, gradually 
decreases the uncertainty in the mapping of new landmarks that are nearby, which then allows 
the robot to explore more territory. 
Robust methods 
ROBUST Uncertainty can also be handled using so-called robust methods rather than probabilistic 
methods. A robust method is one that assumes a bounded amount of uncertainty in each 
aspect of a problem, but does not assign probabilities to values within the allowed interval. 
A robust solution is one that works no matter what actual values occur, provided they are 
within the assumed interval. An extreme form of robust method is the conformant planning 
approach given in Chapter 12-it produces plans that work with no state information at all. 
FINE-MOTION 
PLANNING Here, we look at a robust method that is used for fine-motion planning (or FMP) in 
robotic assembly tasks. Fine motion planning involves moving a robot arm in very close 
proximity to a static environment object. The main difficulty with fine-motion planning is 
that the required motions and the relevant features of the environment are very small. At such 
small scales, the robot is unable to measure or control its position accurately and may also be 
uncertain of the shape of the environment itself; we will assume that these uncertainties are 
all bounded. The solutions to FMP problems will typically be conditional plans or policies 
that make use of sensor feedback during execution and are guaranteed to work in all situations 
consistent with the assumed uncertainty bounds. 
A fine-motion plan consists of a series of guarded motions. Each guarded motion con- 
sists of (1) a motion command and (2) a termination condition, which is a predicate on the 
robot's sensor values, and returns true to indicate the end of the guarded move. The mo- 
tion commands are typically compliant motions that allow the robot to slide if the motion 
command would cause collision with an obstacle. As an example, Figure 25.17 shows a

## [trang 954]

Section 25.5. Planning uncertain movements 925 
Figure 25.17 A two-dimensional environment, velocity uncertainty cone, and envelope of 
possible robot motions. The intended velocity is v, but with uncertainty the actual velocity 
could be anywhere in C,, resulting in a final configuration somewhere in the motion envelope, 
which means we wouldn't know if we hit the hole or not. 
two-dimensional configuration space with a narrow vertical hole. It could be the configura- 
tion space for insertion of a rectangular peg into a hole that is slightly larger. Th~e motion 
commands are constant velocities. The termination conditions are contact with a surface. To 
model uncertainty in control, we assume that instead of moving in the commanded direction, 
the robot's actual motion lies in the cone C, about it. The figure shows what would happen if 
we commanded a velocity straight down from the start region s. Because of the uncertainty 
in velocity, the robot could move anywhere in the conical envelope, possibly going into the 
hole, but more likely landing to one side of it. Because the robot would not then know which 
side of the hole it was on, it would not know which way to move. 
A more sensible strategy is shown in Figures 25.18 and 25.19. In Figure 25.18, the 
robot deliberately moves to one side of the hole. The motion command is shown in the figure, 
and the termination test is contact with any surface. In Figure 25.19, a motion command is 
given that causes the robot to slide along the surface and into the hole. This assumes we 
use a compliant motion command. Because all possible velocities in the motion envelope 
are to the right, the robot will slide to the right whenever it is in contact with a horizontal 
surface. It will slide down the right-hand vertical edge of the hole when it touches it, because 
all possible velocities are down relative to a vertical surface. It will keep moving until it 
reaches the bottom of the hole, because that is its termination condition. In spite of the 
control uncertainty, all possible trajectories of the robot terminate in contact with the bottom 
of the hole-that is, unless surface irregularities cause the robot to stick in one place. 
As one might imagine, the problem of constructing fine-motion plans is not trivial; in 
fact, it is a good deal harder than planning with exact motions. One can either choose a 
fixed number of discrete values for each motion or use the environment geometry to choose 
directions that give qualitatively different behavior. A fine-motion planner takes as input the 
configuration-space description, the angle of the velocity uncertainty cone, and a specification 
of what sensing is possible for termination (surface contact in this case). It should produce a 
multistep conditional plan or policy that is guaranteed to succeed, if such a plan exists. 
Our example assumes that the planner has an exact model of the environment, but it is 
possible to allow for bounded error in this model as follows. If the error can be described in

## [trang 955]

926 Chapter 25. Robotics 
Figure 25.18 The first motion command and the resulting envelope of possible robot mo- 
tions. No matter what the error, we know the final configuration will be to the left of the 
hole. 
( Figure 25.19 The second motion command and the envelope of possible motions. Even 
with error, we will eventually get into the hole. 
terms of parameters, those parameters can be added as degrees of freedom to the configuration 
space. In the last example, if the depth and width of the hole were uncertain, we could add 
them as two degrees of freedom to the configuration space. It is impossible to move the 
robot in these directions in the configuration space or to sense its position directly. But 
both those restrictions can be incorporated when describing this problem as an FMP problem 
by appropriately specifying control and sensor uncertainties. This gives a complex, four- 
dimensional planning problem, but exactly the same planning techniques can be applied. 
Notice that unlike the decision-theoretic methods in Chapter 17, this kind of robust approach 
results in plans designed for the worst-case outcome, rather than maximizing the expected 
quality of the plan. Worst-case plans are only optimal in the decision-theoretic sense if failure 
during execution is much worse than any of the other costs involved in execution. 
So far, we have talked about how to plan motions, but not about how to move. Our plans- 
particularly those produced by deterministic path planners-assume that the robot can simply 
follow any path that the algorithm produces. In the real world, of course, this is not the case.

## [trang 956]

Section 25.6. Moving 927 
(a) (b) (c) 
Figure 25.20 Robot arm control using (a) proportional control with gain factor 1.0, (b) 
proportional control with gain factor 0.1, and (c) PD control with gain factors 0.3 for the 
proportional and 0.8 for the differential component. In all cases the robot arm tries to follow 
the path shown in gray. 
 1 
Robots have inertia and cannot execute arbitrary paths except at arbitrarily slow speeds. In 
most cases, the robot gets to exert forces rather than specify positions. This section discusses 
methods for calculating these forces. 
Dynamics and control 
Section 25.2 introduced the notion of dynamic state, which extends the kinematic state of a 
robot by modeling a robot's velocities. For example, in addition to the angle of a robot joint, 
the dynamic state also captures the rate of change of the angle. The transition model for a 
dynamic state representation includes the effect sf forces on this rate of change. Such models 
DIFFERENTIAL 
EQUATIONS are typically expressed via differential equations, which are equations that relate a quantity 
(e.g., a kinematic state) to the change of the quantity over time (e.g., velocity). In principle, 
we could have chosen to plan robot motion using dynamic models, instead of our kinematic 
models. Such a methodology would lead to superior robot performance, if we could generate 
the plans. However, the dynamic state is more complex than the kinematic space, and the 
curse of dimensionality would render motion planning problems intractable for all but the 
most simple robots. For this reason, practical robot system often rely on simpler kinematic 
path planners. 
A common technique to compensate for the limitations of kinematic plans is to use a 
CONTROLLER separate mechanism, a controller, for keeping the robot on track. Controllers are techniques 
for generating robot controls in real time using feedback from the environment, so as to 
achieve a control objective. If the objective is to keep the robot on a preplanned path, it is 
REFERENCE 
CONTROLLER often referred to as a reference controller and the path is called a reference path. Controllers 
REFERENCE PATH that optimize a global cost function are known as optimal controllers. Optimal policies for 
OPTIMAL MDPs are, in effect, optimal controllers. 
On the surface, the problem of keeping a robot on a pre-specified path appears to be 
relatively straightforward. In practice, however, even this seemingly simple problem has its

## [trang 957]

928 Chapter 25. Robotics 
pitfalls. Figure 25.20(a) illustrates what can go wrong. Shown there is the path of a robot that 
attempts to follow a kinematic path. Whenever a deviation occurs-whether due to noise or 
to constraints on the forces the robot can apply-the robot provides an opposing force whose 
magnitude is proportional to this deviation. Intuitively, this might appear plausible, since 
deviations should be compensated by a counter-force to keep the robot on track. However, 
as Figure 25.20(a) illustrates, our controller causes the robot to vibrate rather violently. The 
vibration is the result of a natural inertia of the robot arm: once driven back to its reference 
position the robot then overshoots, which induces a symmetric error with opposite sign. As 
Figure 25.20(a) illustrates, such overshooting may continue along an entire trajectory, and the 
resulting robot motion is far from desirable. Clearly, there is a need for better control. 
To arrive at a better controller, let us formally describe the type of controller that pro- 
duced the overshooting. Controllers that provide force in negative proportion to the observed 
PCONTROLLER error are known as P controllers. The letter P stands for proportional, indicating that the 
actual control is proportional to the error of the robot manipulator. More formally, let y(t) be 
the reference path, parameterized by time index t. The control at generated by a P controller 
has the following form: 
GAIN PARAMETER Here xt is the state of the robot at time t. Kp is a so-called gain parameter of the controller 
that regulates how strongly the controller corrects for deviations between the actual state xt 
and the desired one y(t). In our example, Kp = 1. At first glance, one might think that 
choosing a smaller value for Kp remedies the problem. Unfortunately, this is not the case. 
Figure 25.20(b) shows a trajectory for Kp = 
.I, still exhibiting oscillatory behavior. Lower 
values of the gain parameter may simply slow down the oscillation, but do not solve the 
problem. In fact, in the absence of friction, the P controller is essentially a spring law; so it 
will oscillate indefinitely around a fixed target location. 
Traditionally, problems of this type fall into the realm of control theory, a field of 
increasing importance to researchers in AI. Decades of research in this field have led to a large 
number of controllers that are superior to the simple control law given above. In particular, a 
STABLE reference controller is said to be stable if small perturbations lead to a bounded error between 
STRICTLY STABLE the robot and the reference signal. It is said to be strictly stable if it is able to return to its 
reference path upon such perturbations. Clearly, our P controller appears to be stable but not 
strictly stable, since it fails to return to its reference trajectory. 
The simplest controller that achieves strict stability in our domain is known as a PD 
PDCONTROLLER controller. The letter 'P' stands again for proportional, and 'D' stands for derivative. PD 
controllers are described by the following equation: 
As this equation suggests, PD controllers extend P controllers by a differential component, 
which adds to the value of at a term that is proportional to the first derivative of the error 
y(t) - xt over time. What is the effect of such a term? In general, a derivative term dampens 
the system that is being controlled. To see, consider a situation where the error (y(t) - xt) 
is changing rapidly over time, as is the case for our P controller above. The derivative of this

## [trang 958]

Section 25.6. Moving 929 
error will then counteract the proportional term, which \will reduce the overall response to the 
perturbation. However, if same error persists and does not change, the derivative will vanish 
and the proportional term dominates the choice of control. 
Figure 25.20(c) shows the result of applying this PD controller to our robot arm, using 
as gain parameters Kp = .3 and KD = .8. Clearly, the resulting path is much smoother, and 
does not exhibit any obvious oscillations. As this example suggests, a differential term can 
make a controller stable that otherwise is not. 
In practice, PD controllers also possess failure modes. In particular, PD controllers may 
fail to regulate an error down to zero, even in the absence of external 
perturbatior~s. This is 
not obvious from our robot example, but sometimes an over-proportional feedback is required 
to drive an error down to zero. The solution to this problem lies in adding a third term to the 
control law, based on the integrated error over time: 
Here KI is yet another gain parameter. The term J(y(t) - xt)dt calculates the integral of the 
error over time. The effect of this term is that long-lasting deviations between the reference 
signal and the actual state are corrected. If, for example, 
x-b is smaller than y(t) 
for a long 
period of time, this integral will grow until the resulting control at forces this error to shrink. 
Integral terms, then, ensure that a controller does not exhibit systematic error, at the expenses 
of increased danger of oscillatory behavior. A controller with all three terms is called a PID 
PIDCONTROLLER controller. PID controllers are widely used in industry, for a variety of control problems. 
Potential field control 
We introduced potential fields as an additional cost f~~nction in robot motion planning, but 
they can also be used for generating robot motion directly, dispensing with the path planning 
phase altogether. To achieve this, we have to define an attractive force that pulls the robot 
towards its goal configuration and a repellent potential field that pushes the robot away from 
obstacles. Such a potential field is shown in Figure 25.21. Its single global minimum is 
the target configuration, and the value is the sum of the distance to this target configuration 
and the proximity to obstacles. No planning was involved in generating the potential field 
shown in the figure. Because of this, potential fields are well-suited to real-time control. Fig- 
ure 25.21 shows two trajectories of a robot that performs hill climbing in the potential field, 
under two different initial configurations. In many applications, the potential field can be cal- 
culated efficiently for any given configuration. Moreover, optimizing the potential amounts 
to calculating the gradient of the potential for the present robot configuration. These calcula- 
tions are usually extremely efficient, especially when compared to path planning algorithms, 
all of which are exponential in the dimensionality of the configuration space (the DOFs). 
The fact that the potential field approach manages to find a path to the goal in such 
an efficient manner, even over long distances in configuration space, raises the question as to 
whether there is a need for planning in robotics at all. Are potential field techniques sufficient, 
or were we just lucky in our example? The answer is that we were indeed lucky. Potential 
fields have many local minima that can trap the robot. In this example, the robot approaches

## [trang 959]

930 Chapter 25. Robotics 
Figure 25.21 Potential field control. The robot ascends a potential field composed of 
repelling forces asserted from the obstacles, and an attracting force that corresponds to the 
target configuration. (a) Successful path. (b) Local optimum. 
the obstacle by simply rotating its shoulder joint, until it gets stuck on the wrong side of the 
obstacle. The potential field is not rich enough to make the robot bend its elbow so that the 
arm fits under the obstacle. In other words, potential field techniques are great for local robot 
control but they still require global planning. Another important drawback with potential 
fields is that the forces they generate depend only on the obstacle and robot positions, not on 
the robot's velocity. Thus, potential field control is really a kinematic method and may fail if 
the robot is moving quickly. 
Reactive control 
So far we have consider control decisions that require some model of the environment for 
constructing either a reference path or a potential field. There are some difficulties with this 
approach. First, models that are sufficiently accurate are often difficult to obtain, especially in 
complex or remote environments, such as the surface of Mars. Second, even in cases where 
we can devise a model with sufficient accuracy, computational difficulties and localization 
error might render these techniques impractical. In some cases, a reflex agent design-so- 
REACTIVE CONTROL called reactive control-is more appropriate. 
HEXAPOD One such example is the six-legged robot, or hexapod shown in Figure 25.22(a), with 
the task of walking through rough terrain. The robot's sensors are grossly inadequate to obtain 
models of the terrain at sufficient accuracy for any of the path planning techniques described 
in the previous section to work. Moreover, even if we added sufficiently accurate sensors, 
the twelve degrees of freedom (two for each leg) would render the resulting path planning 
problem computationally intractable.

## [trang 960]

Section 25.6. Moving 93 1 
retract, lift higher 
set down 
(a> (b) 
Figure 25.22 (a) A hexapod robot (b) An augmented finite state machine (AFSM) for the 
control of a single leg. Notice that this AFSM reacts to sensor feedback: if a leg is stuck 
during the forward swinging phase, it will be lifted increasingly higher. 
EMERGENT 
BEHAVIOR 
It is possible, nonetheless, to specify a controller directly without an explicit environ- 
mental model. (We have already seen this with the PD controller, which was able to keep a 
complex robot arm on target without an explicit model of the robot dynamics; it did, how- 
ever, require a reference path generated from a kinematic model.) For the example of our 
legged robot, specifying a control law turns out to be surprisingly simple at the right level of 
abstraction. A viable control law might make each leg move in cycles, so that for some of the 
time it touches the ground, and for the remaining time it moves in the air. All six legs should 
be coordinated so that three of them (on opposite ends) are always on the ground to provide 
physical support. Such a control pattern is easily programmed and works great on flat terrain. 
On rugged terrain, obstacles may prevent legs from swinging forward. This problem can be 
overcome by a remarkably simple control rule: when a leg's forward motion is blocked, sim- 
ply retract it, lift it higher; and try again. The resulting controller is shown in Figure 25.22(b) 
as a finite state machine; it constitutes a reflex agent with state, where the internal state is 
represented by the index of the current machine state (sl through s4). 
Variants of this simple feedback-driven controller has been found to generate a remark- 
ably robust walking pattern, capable of maneuvering the robot over rugged terrain. Clearly, 
such a controller is model-free, and it does not deliberate or use search for generating con- 
trols. When executing such a controller, environment feedback plays a crucial role in the 
behavior generated by the robot. The software alone does not specify what will actually hap- 
pen when the robot is placed in an environment. Behavior that emerges through the interplay 
of a (simple) controller and a (complex) environment is often referred to as emergent be- 
havior. Strictly speaking, all robots discussed in this chapter exhibit emergent behavior, due 
to the fact that no model is perfect. Historically, however, the term has been reserved for 
control techniques that do not utilize explicit environmental models. Emergent behavior is 
also characteristic of a great number of biological organisms. 
Technically, reactive controllers are just one 
implerncntation of a policy for an MDP 
(or, if they have internal state, for a POMDP). In Chapter 17, we encountered several tech-

## [trang 961]

932 Chapter 25. Robotics 
niques for generating policies from models of the robot and its environment. In robotics, 
crafting such policies by hand is of great practical importance, due to our inability to formu- 
late accurate models. Chapter 21 described reinforcement learning methods for constructing 
policies from experience. Some of those methods-such as Q-learning and the policy search 
methods-require no model of the environment and are capable of generating high-quality 
controllers for robots, but instead the rely on vast amounts of training data. 
SOFTWARE 
ARCHlTECTURE A methodology for structuring algorithms is called a software architecture. An architecture 
usually includes languages and tools for writing programs, as well as an overall philosophy 
for how programs can be brought together. 
Modern-day software architectures for robotics must decide how to combine reactive 
control and model-based deliberative control. In many ways, reactive and deliberate control 
have orthogonal strengths and weaknesses. Reactive control is sensor-driven and appropriate 
for making low-level decisions in real time. However, reactive control rarely yields a plausi- 
ble solution at the global level, because global control decisions depend on information that 
cannot be sensed at the time of decision making. For such problems, deliberate control is 
more appropriate. 
Consequently, most robot architectures use reactive techniques at the lower levels of 
control with deliberate techniques at the higher levels. We encountered such a combination 
in our discussion of PD controllers, where we combined a (reactive) PD controller with a 
(deliberate) path planner. Architectures that combine reactive and deliberate techniques are 
HYBRID usually called hybrid architectures. 
Subsumption architecture 
The subsumption architecture (Brooks, 1986) is a framework for assembling reactive con- 
trollers out of finite state machines. Nodes in these machines may contain tests for certain 
sensor variables, in which case the execution trace of a finite state machine is conditioned on 
the outcome of such a test. Arcs can be tagged with messages that will be generated when 
traversing them, and that are sent to the robot's motors or to other finite state machines. Ad- 
ditionally, finite state machines possess internal timers (clocks) that control the time it takes 
to traverse an arc. The resulting machines are usually refereed to as augmented finite state 
$~$~~~~,~~NITE machines, or AFSMs, where the augmentation refers to the use of clocks. 
An example of a simple AFSM is the four-state machine shown in Figure 25.22(b), 
which generates cyclic leg motion for a hexapod walker. This AFSM implements a cyclic 
controller, whose execution mostly does not rely on environmental feedback. The forward 
swing phase, however, relies on sensor feedback. If the leg is stuck, meaning that it has failed 
to execute the forward swing, the robot retracts the leg, lifts up a little higher, and attempts to 
execute the forward swing once again. Thus, the controller is able to react to contingencies 
arising from the interplay of the robot and its environment.

## [trang 962]

Section 25.7. Robotic Software Architectures 933 
The subsumption architecture offers additional primitives for synchronizing AFSMs, 
and for combining output values of multiple, possibly conflicting AFSMs. In this way, it 
enables the programmer to compose increasingly complex controllers in a bottom-up fashion. 
In our example, we might begin with AFSMs for individual legs, followed by an AFSM for 
coordinating multiple legs. On top of this, we might implement higher-level behaviors such 
as collision avoidance, which might involve backing up and turning. 
The idea of composing robot controllers from AFSMs is quite intriguing. Imagine 
how difficult it would be to generate the same behavior with any of the configuration space 
path planning algorithms described in the previous section. First, we would need an accu- 
rate model of the terrain. The configuration space of a robot with six legs, each of which 
is driven by two independent motors, totals eighteen dimensions (twelve dimensions for the 
configuration of the legs, and six for the location and orientation of the robot relative to its 
environment). Even if our computers were fast enough to find paths in such high-dimensional 
spaces, we would have to worry about nasty effects such as the robot sliding down a slope. 
Because of such stochastic effects, a single path through configuration space would almost 
certainly be too brittle, and even a PID controller might not be able to cope with such con- 
tingencies. In other words, generating motion behavior deliberately is simply too complex a 
problem for present-day robot motion planning algorithms. 
Unfortunately, the subsumption architecture has problems of its own. First, the AFSMs 
are usually driven by raw sensor input, an arrangement that works if the sensor data is reli- 
able and contains all necessary information for decision making, but fails if sensor data has 
to be integrated in nontrivial ways over time. Subsumption-style controllers have therefore 
mostly been applied to local tasks, such as wall following or moving towards visible light 
sources. Second, the lack of deliberation makes it difficult to change the task of the robot. A 
subsumption-style robot usually does just one task, and it has no notion of how to modify its 
controls to accommodate different control objectives (just like the dung beetle on page 37). 
Finally, subsumption-style controllers tend to be difficult to understand. In practice, the intri- 
cate interplay between dozens of interacting AFSMs (and the environment) is beyond what 
most human programmers can comprehend. For all these reasons, the subsumption architec- 
ture is rarely used in commercial robotics, despite its great historical importance. However, 
some its descendants are. 
Three-layer architecture 
Hybrid architectures combine reaction with deliberation. By far the most popular hybrid 
architecture is the three-layer architecture, which consists of a reactive layer, an executive 
layer, and a deliberate layer. 
REACTIVE LAYER The reactive layer provides low-level control to the robot. It is characterized by a tight 
sensor-action loop. Its decision cycle is often on the order of milliseconds. 
EXECUTIVE LAYER The executive layer (or sequencing layer) serves as the glue between the reactive and 
the deliberate layer. It accepts directives by the deliberate layer, and sequences them for the 
reactive layer. For example, the executive layer might handle a set of via-points generated 
by a deliberate path planner, and make decisions as to which reactive behavior to invoke.

## [trang 963]

934 Chapter 25. Robotics 
Decision cycles at the executive layer are usually in the order of a second. The executive layer 
is also responsible for integrating sensor information into an internal state representation. For 
example, it may host the robot's localization and online mapping routines. 
DELIBERATE LAYER The deliberate layer generates global solutions to complex tasks using planning. Be- 
cause of the computational complexity involved in generating such solutions, its decision 
cycle is often in the order of minutes. The deliberate layer (or planning layer) uses models 
for decision making. Those models might be pre-supplied or learned from data, and they 
usually utilize state information gathered at the executive layer. 
Variants of the three-layer architecture can be found in most modern-day robot software 
systems. The decomposition into three layers is not very strict. Some robot software systems 
possess additional layers, such as user interface layers that control the interaction with people, 
or layers responsible for coordinating a robot's actions with that of other robots operating in 
the same environment. 
Robotic programming languages 
Many robotic controllers have been implemented with special purpose programming lan- 
guages. For example, many programs for the subsumption architecture have been imple- 
BEHAVIOR 
LANGUAGE mented in the behavior language defined by Brooks (1990). This language is a rule-based 
real-time control language that compiles into AFSM controllers. Individual rules in a Lisp- 
like syntax are compiled into AFSMs, and multiple AFSMs are integrated through a collec- 
tion of local and global message-passing mechanisms. 
Just like the subsumption architecture, the behavior language is limited in its focus on 
simple AFSMs with a relatively narrow definition of the communication flow between mod- 
ules. Recent research has built on this idea, leading to a range of programming languages 
similar in spirit to the behavior language, but more powerful and faster when executed. One 
such language is the generic robot language, or GRL (Horswill, 2000). GRL is a functional LANGUAGE 
programming language for programming large modular control systems. Just as in the behav- 
ior language, GRL uses finite state machines as its basic building blocks. On top of this, it 
provides a much broader range of constructs for defining communication flow and synchro- 
nization constraints between different modules than the behavior language. Programs in GRL 
are compiled into efficient imperative languages, such as C. 
Another important programming language (and associated architecture) for concurrent 
robot software is the reactive action plan system, or RAPS (Firby, 1994). RAPS enables 
programmers to specify goals, plans (or partial policies) associated with these goals, and 
conditions under which those plans will likely succeed. Crucially, RAPS also provides facili- 
ties for handling the inevitable failures that occur with real robotic systems. The programmer 
can specify detection routines for various lunds of failure and supply an exception-handling 
routine for each kind. In three-layer architectures, RAPS is often used in the executive layer, 
to handle contingencies that do not require replanning. 
There are several other languages that allow for reasoning and learning to take place 
in the robot. For example, GOLOG (Levesque et al., 199713) is a programming language that 
seamlessly blends deliberate problem solving (planning) and direct specification of reactive

## [trang 964]

Section 25.8. Application Domains 935 
CES 
control. Programs in GOLOG are formulated in situation calculus (Section 10.3), with the 
additional option of nondeterministic action operators. In addition to the specification of a 
control program with possible nondeterministic actions, the programmer also has to provide 
a complete model of the robot and its environment. Whenever the control program reaches a 
nondeterministic choice point, a planner (in the form of a theorem prover) is invoked to deter- 
mine what to do next. In this way, the programmer can specify partial controllers and rely on 
built-in planners to make the final control choice. The beauty of GOLOG lies in its seamless 
integration of reactivity and deliberation. Despite the strong requirements of GOLOG (full 
observability, discrete states, full model), GOLOG has provided high-level control for a series 
of indoor mobile robots. 
CES, short for C++ for embedded systems, is a language extension of C++ that in- 
tegrates probabilities and learning (Thrun, 2000). CES's data types are probability distri- 
but~ons, allowing the programmer to calculate with uncertain information without the effort 
usually required to implement probabilistic techniques. More importantly, CES makes it pos- 
sible to train robot software with examples, very much like the learning algorithms discussed 
in Chapter 20. CES enables programmers to leave "gaps" in the code that are filled by learn- 
able functions-typically differentiable parametric representations such as neural networks. 
These functions are then learned inductively in explicit training phases, where the trainer has 
to specify the desired output behavior. CES has been demonstrated to work well in partially 
observable and continuous domains. 
ALISP ALisp (Andre and Russell, 2002) is an extension of Lisp. ALisp allows programmers 
to specify nondeterministic choice points, similar to the choice points in GOLOG. However, 
instead of relying on a theorem prover to make decisions, ALisp inductively learns the right 
action via reinforcement learning. Thus ALisp can be seen as a flexible means to incorporate 
domain knowledge-especially knowledge about the hierarchical "subroutine" structure of 
desired behaviors-into a reinforcement learner. As yet, ALisp has been applied to robotics 
problems only in simulation, but it provides a promising methodology for building robots that 
learn through interaction with the environment. 
We will now list some of the prime application domains for robotic technology. 
Industry and Agriculture. Traditionally, robots have been fielded in areas that require 
difficult human labor, yet are structured enough to be arnenable to robotic automation. The 
best example is the assembly line, where manipulators routinely perform tasks such as assem- 
bly, part placement, material handling, welding, and painting. In many of these tasks, robots 
have become more cost-effective than human workers. 
Outdoors, many of the heavy machines that we use to harvest, mine, or excavate earth 
have been turned into robots. For example, a recent project at Carnegie Mellon has demon- 
strated that robots can strip paint off large ships about 50 times faster than people 'can, and 
with a much reduced environmental impact. Prototypes of autonomous mining robots have

## [trang 965]

936 Chapter 25. Robotics 
Figure 25.23 (a) The Helpmate robot transports food and other medical items in dozens 
of hospitals world-wide. (b) Surgical robots in the operating room (by da Vinci Surgical 
Systems). 
been found to be faster and more precise than people in transporting ore in underground 
mines. Robots have been used to generate high-precision maps of abandoned mines and 
sewer systems. While many of these systems are still in their prototype stages, it is only a 
matter of time until robots will take over much of the semi-mechanical work that is presently 
performed by people. 
Transportation. Robotic transportation has many facets: from autonomous helicopters 
that deliver objects to locations that would be hard to access by other means, to automatic 
wheelchairs that transport people who are unable to control wheelchairs by themselves, to 
autonomous straddle carriers that outperform slulled human drivers when transporting con- 
tainers from ships to trucks on loading docks. A prime example of indoor transportation 
robots, or gofers, is the Helpmate robot shown in Figure 25.23(a). This robot has been de- 
ployed in dozens of hospitals to transport food and other items. Researchers have developed 
car-like robotic systems that can navigate autonomously on highways or across off-road ter- 
rain. In factory settings, autonomous vehicles are now routinely deployed to transport goods 
in warehouses and between production lines. 
Many of these robots require environmental modifications for their operation. The most 
common modifications are localization aids such as inductive loops in the floor, active bea- 
cons, bar-code tags, and GPS satellites. An open challenge in robotics is the design of robots 
that can use natural cues, instead of artificial devices, to navigate, particularly in environments 
such as the deep ocean where GPS is unavailable. 
Hazardous environments. Robots have assisted people in cleaning up nuclear waste, 
most notably in Chernobyl and Three Mile Island. Robots were present after the collapse 
of the World Trade Center, where they entered structures deemed too dangerous for human 
search and rescue crews.

## [trang 966]

Section 25.8. Application Domains 937 
/ Figure 25.24 (a) A robot mapping an abandoned coal mine. (b) A 3-D map of the mine 
 1 
acquired by the robot. 
Some countries have used robots to transport ammunition and to defuse bombs-a no- 
toriously dangerous task. A number of research projects are presently developing prototype 
robots for clearing minefields, on land and at sea. Most existing robots for these tasks are 
teleoperated-a human operates them by remote controll. Providing such robots with auton- 
omy is an important next step. 
Exploration. Robots have gone where no-one has gone before, including the surface 
of Mars. (See Figure 25.l(a).) Robotic arms assist astronauts in deploying and retrieving 
satellites and in building the International Space Station. Robots also help explore under the 
sea. They are routinely used to acquire maps of sunken ships. Figure 25.24 shows a robot 
mapping an abandoned coal mine, along with a 3-D model of the mine acquired using range 
sensors. In 1996, a team of researches released a legged robot into the crater of an active 
volcano to acquire data important for climate research. Unmanned air vehicles known as 
DRONES drones are used in military operations. Robots are becoming very effective tools for gathering 
information in domains that are difficult (or dangerous) to access for people. 
Health care. Robots are increasingly used to assist surgeons with instrument placement 
when operating on organs as intricate as brains, eyes, and hearts. Figure 25.23(b) shows such 
a system. Robots have become indispensable tools in certain types of hip replacements, 
thanks to their high precision. In pilot studies, robotic devices have been found to reduce the 
danger of lesions when performing colonoscopies. Outside the operating room, researchers 
have begun to develop robotic aides for elderly and handicapped people, such as intelligent 
robotic walkers and intelligent toys that provide reminders to take medication. 
Personal Services. Service is an up-and-coming application domain of robotics. Ser- 
vice robot assist individuals in performing daily tasks. Commercially available domestic ser- 
vice robots include autonomous vacuum cleaners, lawn mowers, and golf caddies. All these 
robots can navigate autonomously and perform their tasks without human help. Some service 
robots operate in public places, such as robotic information luosks that have been deployed 
in shopping malls and trade fairs, or in museums as tour-guides. Service tasks require human 
interaction, and the ability to cope robustly with unpredictable and dynamic environments.

## [trang 967]

93 8 Chapter 25. Robotics 
Entertainment. Robots have begun to conquer the entertainment and toy industry. We 
saw the Sony AIBO in Figure 25.4(b); this dog-like robot toy is being used as a research 
platform in A1 labs around the world. One of the challenging A1 tasks studied with this plat- 
ROBOTIC~OCCER form is robotic soccer, a competitive game very much like human soccer, but played with 
autonomous mobile robots. Robot soccer provides great opportunities for research in AI, 
since it raises a range of problems prototypical for many other, more serious robot applica- 
tions. Annual robotic soccer competitions have attracted large numbers of A1 researchers and 
added a lot of excitement to the field of robotics. 
Human augmentation. A final application domain of robotic technology is that of 
human augmentation. Researchers have developed legged walking machines that can carry 
people around, very much like a wheelchair. Several research efforts presently focus on the 
development devices that make it easier for people to walk or move their arms, by providing 
additional forces through extra-skeletal attachments. If such devices are attached perma- 
nently, they can be thought of as artificial robotic limbs. Robotic teleoperation, or telepres- 
ence, is another form of human augmentation. Teleoperation involves carrying out tasks over 
long distances, with the aid of robotic devices. A popular configuration for robotic teleop- 
eration is the master-slave configuration, where a robot manipulator emulates the motion of 
a remote human operator, measured through a haptic interface. All these systems augment 
people's ability to interact with their environments. Some projects go as far as replicating 
humans, at least at a very superficial level. Humanoid robots are now available commercially 
through several companies in Japan. 
Robotics concerns itself with intelligent agents that manipulate the physical world. In this 
chapter, we have learned the following basics of robot hardware and software. 
Robots are equipped with sensors for perceiving their environment and effectors with 
which they can assert physical forces on their environment. Most robots are either 
manipulators anchored at fixed locations or mobile robots that can move. 
Robotic perception concerns itself with estimating decision-relevant quantities from 
sensor data. To do so, we need an internal representation and a method for updating 
this internal representation over time. Common examples of hard perceptual problems 
include localization and mapping. 
Probabilistic filtering algorithms such as Kalman filters and particle filters are useful for 
robot perception. These techniques maintain the belief state, i.e., a posterior distribution 
over state variables. 
The planning of robot motion is usually done in configuration space, where each point 
specifies the location and orientation of the robot and its joint angles. 
Configuration spaces search algorithms include cell decomposition techniques, which 
decompose the space of all configurations into finitely many cells, and skeletonization

## [trang 968]

Section 25.9. Summary 939 
techniques, which project configuration spaces onto lower-dimensional manifolds. The 
motion planning problem is then solved using search in these simpler structures. 
A path found by a search algorithm can be executed by using the path as the reference 
trajectory for a PID controllers. 
Potential field techniques navigate robots by potential functions, defined over the dis- 
tance to obstacles and the target location. Potential field techniques may get stuck in 
local minima, but they can generate motion directly without the need for path planning. 
Sometimes, it is easier to specify a robot controller directly, rather than deriving a path 
from an explicit model of the environment. Such controllers can often be written as 
simple finite state machines. 
The subsumption architecture enables programmers to compose robot controllers from 
interconnected finite state machines, augmented by built-in timers. 
Three-layer architectures are common frameworks for developing robot software that 
integrate deliberation, sequencing of subgoals, and control. 
Special purpose programming languages exist that facilitate robot software develop- 
ment. These languages offer constructs for developing multithreaded software, for in- 
tegrating control directives into planning, and for learning from experience. 
BIBLIOGRAPHICAL AND HISTORICAL NOTES 
The word robot was popularized by Czech playwright Karel Capek in his 1921 play R. U.R. 
(Rossum's Universal Robots). The robots, which were grown chemically rather than con- 
structed mechanically, end up resenting their masters and decide to take over. It appears 
(Glanc, 1978) that it was actually Capek's brother, Josef, who first combined the Czech 
words "robota" (obligatory work) and "robotnik," (serf) to yield "robot" in his 1917 short 
story Opilec. 
The term robotics was first used by (Asimov, 1950). Robotics (under other names) has 
a much longer history, however. In ancient Greek mythology, a mechanical man named Talos 
was supposedly designed and built by Hephaistos, the Greek god of metallurgy. Wonderful 
automata were built in the 18th century-Jacques Vaucanson's mechanical duck from 1738 
being one early example-but the complex behaviors they exhibited were entirely fixed in 
advance. Possibly the earliest example of a programmable robot-like device was the Jacquard 
loom (1 805), described in Chapter 1. 
UNIMATE The first commercial robot was a robot arm called Unimate, short for universal au- 
tomation. Unimate was developed by Joseph Engelberger and George Devol. In 1961, the 
first Unimate robot was sold to General Motors, where it was used for manufacturing TV 
picture tubes. 1961 was also the year when Devol obtained the first U.S. patent on a robot. 
Eleven years later, in 1972, Nissan Corp. was among the first to automate an entire assembly 
line with robots, developed by Kawasaki with robots supplied by Engelberger and Devol's 
company Unimation. This development initiated a major revolution that took place mostly in 
Japan and the U.S., and that is still ongoing. Unimation followed up in 1978 with 
the devel-

## [trang 969]

940 Chapter 25. Robotics 
PUMA opment of the PUMA robot, short for Programmable Universal Machine for Assembly. The 
PUMA robot, initially developed for General Motors, was 
 the de facto standard for robotic 
manipulation for the two decades that followed. At present, the number of operating robots 
is estimated at one million world-wide, more than half of which are installed in Japan. 
The literature on robotics research can be divided roughly into two parts: mobile robots 
and stationary manipulators. Grey Walter's "turtle," built in 1948, could be considered the 
first autonomous mobile robot, although its control system was not programmable. The "Hop- 
kins Beast," built in the early 1960s at Johns Hopluns University, was much more sophisti- 
cated; it had pattern-recognition hardware and could recognize the cover plate of a standard 
AC power outlet. It was capable of searching for outlets, plugging itself in, and then recharg- 
ing its batteries! Still, the Beast had a limited repertoire of skills. The first general-purpose 
mobile robot was "Shakey," developed at what was then the Stanford Research Institute (now 
SRI) in the late 1960s (Fikes and Nilsson, 1971; Nilsson, 1984). Shakey was the first robot 
to integrate perception, planning, and execution, and much subsequent research in A1 was 
influenced by this remarkable achievement. Other influential projects include the Stanford 
Cart and the CMU Rover (Moravec, 1983). Cox and Wilfong (1990) describes classic work 
on autonomous vehicles. 
The field of robotic mapping has evolved from two distinct origins. The first thread 
began with work by Smith and Cheeseman (1986), who applied Kalman filters to the si- 
multaneous localization and mapping problem. This algorithm was first implemented by 
Moutarlier and Chatila (1989), and later extended to by Leonard and Durrant-Whyte (1992). 
Dissanayake et al. (2001) describes the state of the art. The second thread began with the de- 
OCCUPANCY GRID velopment of the occupancy grid representation for probabilistic mapping, which specifies 
the probability that each (x, y) location is occupied by an obstacle (Moravec and Elfes, 1985). 
An overview of the state of the art in robotic mapping can be found in (Thrun, 2002). Kuipers 
and Levitt (1988) were among the first to propose topological rather than metric mapping, 
motivated by models of human spatial cognition. 
Early mobile robot localization techniques are surveyed by Borenstein et al. (1996). 
Although Kalman filtering was well-known as a localization method in control theory for 
decades, the general probabilistic formulation of the localization problem did not appear in 
the A1 literature until much later, through the work of Tom Dean and colleagues (1990, 1990) 
MARKOV and Simmons and Koenig (1995). The latter work introduced the term Markov localization. 
The first real-world application of this technique was by Burgard et al. (1999), through a 
series of robots that were deployed in museums. Monte Carlo localization based on particle 
filters was developed by Fox et al. (1999) and is now widely used. The Rao-Blackwellized 
RAO- 
BLACKWELLIZED particle filter combines particle filtering for robot localization with exact filtering for map 
PARTICLE FILTER 
building (Murphy and Russell, 2001; Montemerlo et al., 2002). 
Research on mobile robotics has been stimulated over the last decade by two important 
competitions. AAAI's annual mobile robot competition began in 1992. The first competition 
winner was CARMEL (Congdon et al., 1992). Progress has been steady and impressive: in 
the most recent competition (2002), the robots had to enter the conference complex, find 
ROBOCUP their way to the registration desk, register for the conference, and give a talk. The Robocup 
competition, launched in 1995 by Kitano and colleagues (1997), aims by 2050 to "develop a

## [trang 970]

Section 25.9. Summary 94 1 
HAND-EYE 
MACHINES 
PIANO MOVERS 
VISIBILITY GRAPH 
SILHOUETTE 
GRASPING 
HAPTIC FEEDBACK 
team of fully autonomous humanoid robots that can win against the human world champion 
team in soccer." Play occurs in leagues for simulated robots, wheeled robots of different sizes, 
and four-legged Sony Aibo robots. In 2002, the competition event drew teams from almost 
30 different countries and over 100,000 spectators. 
The study of manipulator robots, called originally called hand-eye machines, has 
evolved along quite different lines. The first major effort at creating a hand-eye machine 
was Heinrich Ernst's MH- 1, described in his MIT Ph.D. thesis (Ernst, 1961). The Machine 
Intelligence project at Edinburgh also demonstrated an impressive early system for vision- 
based assembly called FREDDY (Michie, 1972). After these pioneering efforts, a great deal 
of work focused on geometric algorithms for deterministic and fully observable motion plan- 
ning problems. The PSPACE-hardness of robot motion planning was shown in a seminal 
paper by Reif (1979). The configuration space representation is due to Lozano-Perez (1983). 
Highly influential was a series of papers by Schwartz and Sharir on what they called piano 
movers problems (Scbwartz et al., 1987). 
Recursive cell decomposition for configuration space planning was originated by Brooks 
and Lozano-Perez (1985) and improved significantly bly Zhu and Latombe (1991). The ear- 
liest skeletonization algorithms were based on Voronoi diagrams (Rowat, 1979) and visi- 
bility graphs (Wesley and Lozano-Perez, 1979). Guibas et al. (1992) developed efficient 
techniques for calculating Voronoi diagrams incrementally, and Choset (1996) generalized 
Voronoi diagrams to much broader motion planning problems. John Canny's Ph.D. the- 
sis (1988) established the first singly exponential algorithm for motion planning using a 
different skeletonization method called the silhouette algorithm. The text by Jean-Claude 
Latombe (1991) covers a variety of approaches to the imotion planning problem. (Kavraki 
et al., 1996) developed probabilistic roadmaps, which are currently the most effective method. 
Fine motion planning with limited sensing was investigated by (Lozano-Perez et al., 1984) 
and Canny and Reif (1987) using the idea of interval uncertainty rather than probabilistic un- 
certainty. Landmark-based navigation (Lazanas and Latombe, 1992) uses many of the same 
ideas in the mobile robot arena. 
The control of robots as dynamical systems-whether for manipulation or 
navigation- 
has generated a huge literature on which the material in this chapter barely touches. Important 
works include a trilogy on impedance control by Hogan (1985) and a general study of robot 
dynamics by Featherstone (1987). Dean and Wellman (1 991) were among the first to try to tie 
together control theory and AI planning systems. Three classical textbook on the mathematics 
of robot manipulation are due to Paul (1981), Craig (1989). and Yoshikawa (1990). The area 
of grasping is also important in robotics-the problem of determining a stable grasp is quite 
difficult (Mason and Salisbury, 1985). Competent grasping requires touch sensing, or haptic 
feedback, to determine contact forces and detect slip (Fearing and Hollerbach, 1985). 
Potential field control, which attempts to solve the motion planning and control prob- 
lems simultaneously, was introduced into the robotics litierature by Khatib (1986). In mobile 
robotics, this idea was viewed as a practical solution to the collision avoidance problem, and 
was later extended into an algorithm called vector field histograms by Borenstein (1991). 
Navigation functions, the robotics version of a control policy for deterministic MDPs, were 
introduced by Koditschek (1987).

## [trang 971]

942 Chapter 25. Robotics 
The topic of software architectures for robots engenders much religious debate. The 
good old-fashioned A1 candidate-the three-layer architecture-dates back to the design 
of Shakey and is reviewed by Gat (1998). The subsumption architecture is due to Rodney 
Brooks (1986), although similar ideas were developed independently by Braitenberg (1984), 
whose book, Vehicles, describes a series of simple robots based on the behavioral approach. 
The success of Brooks's six-legged walking robot was followed by many other projects. Con- 
nell, in his Ph.D. thesis (1989), developed a mobile robot capable of retrieving objects that 
was entirely reactive. Extensions of the behavior-based paradigm to multirobot systems can 
be found in (Mataric, 1997) and (Parker, 1996). GRL (Horswill, 2000) and COLBERT (Kono- 
lige, 1997) abstract the ideas of concurrent behavior-based robotics into general robot control 
languages. Arkin (1998) surveys the state of the art. 
Situated automata (Rosenschein, 1985; Kaelbling and Rosenschein, 1990), described 
in Chapter 7, have also been used to control mobile robots for exploration and delivery tasks. 
Situated automata are closely related to behavior-based designs in that they consist of finite- 
state machines that track aspects of the environment state using simple combinatorial cir- 
cuitry. Whereas the behavior-based approach stresses the absence of explicit representation, 
situated automata are constructed algorithmically from declarative environment models so 
that the representational content of each state register is well-defined. 
There exist several good recent textbooks on mobile robotics. in addition to the text- 
books referenced above, the collection by Kortenkamp et al. (1998) provides a comprehensive 
overview of contemporary mobile robot architectures and systems. Two recent textbooks by 
Dudek and Jenkin (2000) and Murphy (2000) cover- robotics more generally. A recent book 
on robot manipulation addresses advanced topics such as compliant motion (Mason, 2001). 
The major conference for robotics is the IEEE International Conference on Robotics and 
Automation. Robotics journals include IEEE Robotics and Automation, the International 
Journal of Robotics Research, and Robotics and Autonomous Systems. 
25.1 Monte Carlo localization is biased for any finite sample size--i.e., the expected value 
of the location computed by the algorithm differs from the true expected value-because of 
the way particle filtering works. In this question, you are asked to quantify this bias. 
To simplify, consider a world with four possible robot locations: X = (xl, 
x2,x3, 
a}. 
Initially, we draw N 
 2 1 samples uniformly from among those locations. As usual, it is 
perfectly acceptable if more than one sample is generated for any of the locations X. Let Z 
be a Boolean sensor variable characterized by the following conditional probabilities:

## [trang 972]

Section 25.9. Summary 943 
MCL uses these probabilities to generate particle weights, which are subsequently normalized 
and used in the resampling process. For simplicity, let us assume we only generate one new 
sample in the resampling process, regardless of N. This sample might correspond to any of 
the four locations in X. Thus, the sampling process defines a probability distribution over X. 
a. What is the resulting probability distribution over X for this new sample? Answer this 
question separately for N = 1, . . . 
,lo, and for N = oo. 
b. The difference between two probability distributi~ons P and Q can be measured by the 
KL divergence, which is defined as 
What are the KL divergences between the distributions in (a) and the true posterior? 
c. What modification of the problem formulation (not the algorithm!) would guarantee 
that the specific estimator above is unbiased even for finite values of N? Provide at 
least two such modifications (each of which should be sufficient). 
\pijiijzp 25.2 Implement Monte Carlo localization for a simulated robot with range sensors. A grid map and range data are available from the code repository at aima.cs.berkeley.edu. Your 
exercise is complete if you can demonstrate successful global localization of the robot. 
25.3 Consider the robot arm shown in Figure 25.12. Assume that the robot's base element 
is 60cm long and that its upper arm and forearm are each 40cm long. As argued on page 917, 
the inverse kinematics of a robot is often not unique. State an explicit closed-form solution of 
the inverse kinematics for this arm. Under what exact conditions is the solution unique? 
\-@iiEmp 25.4 Implement an algorithm for calculating the Voronoi diagram of an arbitrary 2-D en- vironment, described by an n x n Boolean array. Illustrate your algorithm by plotting the 
Voronoi diagram for 10 interesting maps. What is the complexity of your algorithm? 
25.5 This exercise explores the relationship between wofkspace and configuration space 
using the examples shown in Figure 25.25. 
a. Consider the robot configurations shown in Figure 25.25(a) through (c), ignoring the 
obstacle shown in each of the diagrams. Draw the corresponding arm configurations in 
configuration space. (Hint: Each arm configuration maps to a single point in configura- 
tion space, as illustrated in Figure 25.12(b).) 
b. Draw the configuration space for each of the workspace diagrams in Figure 25.25(a)- 
(c). (Hint: The configuration spaces share with the one shown in Figure 25.25(a) the 
region that corresponds to self-collision, but differences arise from the lack of enclosing 
obstacles and the different locations of the obstacles in these individual figures.) 
c. For each of the black dots in Figure 
25.25(e)-(f), draw the corresponding configurations 
of the robot arm in workspace. Please ignore the shaded regions in this exercise. 
d. The configuration spaces shown in Figure 
 25.25(e)-(f) have all been generated by a 
single workspace obstacle (dark shading), plus the constraints arising from the self- 
collision constraint (light shading). Draw, for each diagram, the workspace obstacle 
that corresponds to the darkly shaded area.

## [trang 973]

944 Chapter 25. Robotics 
Figure 25.25 Diagrams for Exercise 25.5. 
e. Figure 25.25(d) illustrates that a single planar obstacle can decompose the workspace 
into two disconnected regions. What is the maximum number of disconnected re- 
gions that can be created by inserting a planar obstacle into an obstacle-free, connected 
workspace, for a 2DOF robot? Give an example, and argue why no larger number of 
disconnected regions can be created. How about a non-planar obstacle? 
25.6 Consider the simplified robot shown in Figure 25.26. Suppose the robot's Cartesian 
coordinates are known at all times, as are those of its target location. However, the locations 
of the obstacles are unknown. The robot can sense obstacles in its immediate proximity, as 
illustrated in this figure. For simplicity, let us assume the robot's motion is noise-free, and 
the state space is discrete. Figure 25.26 is only one example; in this exercise you are required 
to address all possible grid worlds with a valid path from the start to the goal location. 
a. Design a deliberate controller that guarantees that the robot always reaches its target 
location if at all possible. The deliberate controller can memorize measurements in 
form of a map that is being acquired as the robot moves. Between individual moves, it 
may spend arbitrary time deliberating. 
b. Now design a reactive controller for the same task. This controller may not memorize 
past sensor measurements. (It may not build a map!) Instead, it has to make all decisions

## [trang 974]

Section 25.9. Summary 945 
robot 
sensor 
 - 
range 
' goal 
- 
 - 
Figure 25.26 Simplified robot in a maze. See Exercise 25.6. 
based on the current measurement, which includes knowledge of its own location and 
that of the goal. The time to make a decision must be independent of the environment 
size or the number of past time steps. What is the maximum number of steps that it may 
take for your robot to arrive at the goal? 
c. How will your controllers from (a) and (b) perforrn if any of the following six conditions 
apply: continuous state space, noise in perception, noise in motion, noise in both per- 
ception and motion, unknown location of the goal (the goal can be detected only when 
within sensor range), or moving obstacles. For each condition and each controller, give 
an example of a situation where the robot fails (or explain why it cannot). 
25.7 In Figure 
25.22(b), we encountered an augmented finite state machine for the control 
of a single leg of a hexapod robot. In this exercise, the aim is to design an AFSM that, 
when combined with six copies of the individual leg contrallers, results in efficient, stable 
locomotion. For this purpose, you have to augment the individual leg controller to pass 
messages to your new AFSM, and to wait until other messages arrive. Argue why your 
controller is efficient, in that it does not unnecessarily waste energy (e.g., by sliding legs), 
and in that it propels the robot at reasonably high speeds. Prove that your controller satisfies 
the stability condition given on page 906. 
25.8 (This exercise was first devised by Michael Genesereth and Nils Nilsson. It works 
for first graders through graduate students.) Humans are so adept at basic tasks such as 
picking up cups or stacking blocks that they often forget how complex these tasks are. In this 
exercise you will discover the complexity and recapitulate the last 30 years of developments 
in robotics. First, pick a task, such as building an arch out of three blocks. Then, build a robot 
out of four humans as follows: 
Brain. The job of the Brain is to come up with a plan to achieve the goal, and to direct 
the hands in the execution of the plan. The Brain receives input from the Eyes, but carznot see 
the scene directly. The brain is the only one who knows what the goal is. 
Eyes. The Eyes' job is to report a brief description of the scene to the Brain. The Eyes 
should stand a few feet away from the working environment, and can provide qualitative

## [trang 975]

946 Chapter 25. Robotics 
descriptions (such as "There is a red box standing on top of a green box, whch is on its 
side") or quantitative descriptions ("The green box is about two feet to the left of the blue 
cylinder
7
'). Eyes can also answer questions from the Brain such as, "Is there a gap between 
the Left Hand and the red box?" If you have a video camera, point it at the scene and allow 
the eyes to look at the viewfinder of the video camera, but not directly at the scene. 
Left hand and right hand. One person plays each Hand. The two Hands stand next to 
each other; the Left Hand uses only his or her left hand, and the Right Hand only his or her 
right hand. The Hands execute only simple commands from the Brain-for example, "Left 
Hand, move two inches forward." They cannot execute commands other than motions; for 
example, "Pick up the box" is not something a Hand can do. To discourage cheating, you 
might want to have the hands wear gloves, or have them operate tongs. The Hands must be 
blindfolded. The only sensory capability they have is the ability to tell when their path is 
blocked by an immovable obstacle such as a table or the other Hand. In such cases, they can 
beep to inform the Brain of the difficulty.
