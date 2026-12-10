---
source: AIMA 2nd edition PDF
pdf_pages: 892-929
book_pages: 863-900
section: Chapter 24. Perception (book p.863)
---

# Chapter 24. Perception (book p.863)

> Trích xuất thô từ PDF gốc, trang PDF 892–929 (trang sách 863–900). Mỗi khối `## [trang N]` là một trang PDF.

## [trang 892]

In which we connect the computer to the raw, uni/vashed world. 
PERCEPTION Perception provides agents with information about the world they inhabit. Perception 
SENSORS is initiated by sensors. A sensor is anything that can record some aspect of the environment 
and pass it as input to an agent program. The sensor could be as simple as a one-bit sensor 
that detects whether a switch is on or off or as complex as the retina of the human eye, which 
contains more than a hundred million photosensitive elements. In this chapter, our focus will 
be on vision, because that is by far the most useful sense for dealing with the physical world. 
There are a variety of sensory modalities that are available to artificial agents. Those they 
share with humans include vision, hearing, and touclh. Hearing, at least for speech, was 
covered in Section 15.6. Touch, or tactile sensing, is discussed in Chapter 25, where we 
examine its use in dexterous manipulation by robots, and the rest of this chapter will cover 
vision. Some robots can perceive modalities that are not available to the unaided human, such 
as radio, infrared, GPS, and wireless signals. Some robots do active sensing, meaning they 
send out a signal, such as radar or ultrasound, and sense the reflection of this signal off of the 
environment. 
There are two ways that an agent can use its percepts. In the feature extraction ap- 
proach, agents detect some small number of features in their sensory input and pass them 
directly to their agent program, which can act reactively to the features, or can combine them 
with other information. The wumpus agent worked in this mode, with five sensors each ex- 
tracting a one-bit feature. It is now known that a fly extracts features from the optical flow 
and feeds them directly to muscles that help it steer, alll~owing it to react and change direction 
within 30 milliseconds. 
The alternative is a model-based approach, wherein 
the sensory stimulus is used to 
reconstruct a model of the world. In this approach we start with a function f that maps from 
the state of the world, W, to the stimulus, S, that the wlorld will produce: 
s = f(W) .

## [trang 893]

864 Chapter 24. Perception 
The function f is defined by physics and optics, and is fairly well understood. Generating S 
COMPUTER 
GRAPHICS from f and a real or imaginary world W is the problem addressed by computer graphics. 
Computer vision is in some sense the inverse of computer graphics: given f and S, we try to 
compute W with 
W = 
f-ys). 
Unfortunately, f does not have a proper inverse. For one thing, we cannot see around corners, 
so we cannot recover all aspects of the world from the stimulus. Moreover, even the part we 
can see is enormously ambiguous: without additional information we can not tell if S is an 
image of a toy Godzilla destroying a two-foot tall model building, or a real monster destroying 
a two-hundred foot building. We can address some of these issues by building a probability 
distribution over worlds, rather than trying to find a unique world: 
P(W) = 
P(WIS)P(S) . 
A more important drawback with this type of modeling is that it is solving too difficult a prob- 
lem. Consider that in computer graphics it can take several hours of computation to render 
a single frame of a movie, that 24 frames are needed per second, and that computing f is 
more difficult than computing f. Clearly this is too much computation for a supercomputer, 
let alone a fly, to react in real time. Fortunately, the agent does not need a model of the level 
of detail used in photorealistic computer graphics. The agent need only know whether there 
is a tiger hiding in the brush, not the precise location and orientation of every hair on the 
tiger's back. 
For most of this chapter, we will see how to recognize objects, such as tigers, and we 
will see ways to do this without representing every last detail of the tiger. In Section 24.2 we 
study the process of image formation, defining some aspects of the f (W) function. First we 
look at the geometry of the process. We will see that light reflects off objects in the world, 
and onto points in the image plane in the sensor of an agent. The geometry explains why a 
large Godzilla far away looks like a small Godzilla up close. Then we look at the photometry 
of the process, which describes how light in the scene determines the brightness of points in 
the image. Together, geometry and photometry give us a model of how objects in the world 
will map into a two-dimensional array of pixels. 
With an understanding of how images are formed, we then turn to how they are pro- 
cessed. The flow of information in visual processing in both humans and computers can 
be divided into three phases. In early or low-level vision (Section 24.3) the raw image is 
smoothed to eliminate noise, and features of the two-dimensional image are extracted, partic- 
ularly edges between regions. In mid-level vision these edges are grouped together to form 
two-dimensional regions. In high-level vision (Section 24.4), the two-dimensional regions are 
recognized as actual objects in the world (Section 24.5). We study various cues in the image 
that can be harnessed to this end, including motion, stereopsis, texture, shading, and contour. 
Object recognition is important to an agent in the wild to detect tigers, and it is important 
for industrial robots to distinguish nuts from bolts. Finally, Section 24.6 describes how the 
recognition of objects can help us perform useful tasks, such as manipulation and navigation. 
Manipulation means being able to grab and use tools and other objects, and navigation means 
being able to move from place to place without bumping into anything. By keeping these

## [trang 894]

Section 24.2. Image Formation 865 
tasks in mind we can make sure that an agent builds only as much of a model as it needs to 
achieve its goals. 
SCENE Vision gathers light scattered from objects in a scene and creates a two-dimensional image 
IMAGE on an image plane. The image plane is coated with photosensitive material: Rhodopsin 
molecules in the retina, silver halides on photographic film, and a charge-coupled device 
(CCD) array in a digital camera. Each site in a CCD integrates the electrons released by 
photon absorption for a fixed time period. In a digital camera the image plane is subdivided 
PIXELS into a rectangular grid of a few million pixels. The eye has a similar array of pixels consisting 
of about 100 million rods and 5 million cones, arranged in a hexagonal array. 
The scene is very large and the image plane is quite small, so there needs to be some 
way of focusing the light onto the image plane. This can lbe done with or without a lens. 
Either way, the key is to define the geometry so that we can tell where each point in the scene 
will end up in the image plane. 
Images without lenses: the pinhole camera 
PINHOLECAMEM The simplest way to form an image is with a pinhole camr:ra, which consists of a pinhole 
opening, 0: at the front of a box, and an image plane at the back of the box (Figure 24.1). We 
will use a three-dimensional coordinate system with the origin at 0, and will consider a point 
P in the scene, with coordinates (X, Y, 2). P gets projected to the point P' in the image 
plane with coordinates (x, y, 2). If f is the distance fro:m the pinhole to the image plane, then 
by similar triangles, we can derive the following equations: 
These equations define an image formation process known as perspective projection. Note 
that the Z in the denominator means that the farther away arl object is, the smaller its image 
will be. Also, note that the minus signs mean that the image is inverted, both left-right and 
uppdown, compared with the scene. 
Under perspective projection, parallel lines converge to a point on the horizon. (Think 
of railway tracks.) Let us see why this must be so. A line in the scene passing through the 
point (Xo, YO, 20) in the direction (U, V, W) can be described as the set of points (Xo t 
XU, Yo + XV, Zo + XW), with X varying between -oo and +m. The projection of a point 
PA from this line onto the image plane is given by 
As X 
 + oo or X 
 + -m, this becomes p, = (f U/W, f V/W) if W # 0. We call p, the 
VANISHING POINT vanishing point associated with the family of straight lines with direction (U, V, W). Lines 
with the same direction share the same vanishing point.

## [trang 895]

866 Chapter 24. Perception 
Figure 24.1 Geometry of image formation in the pinhole camera. 
If the object is relatively shallow compared with its distance from the camera, we can 
approximate perspective projection by scaled orthographic projection. The idea is as fol- 
lows: If the depth Z of points on the object varies within some range Zo f 
LIZ, with 
AZ 
 << Zo, then the perspective scaling factor f /Z can be approximated by a constant 
s = f /Zo. The equations for projection from the scene coordinates (X, Y, Z) to the im- 
age plane become x = sX and y = sY. Note that scaled orthographic projection is an 
approximation that is valid only for those parts of the scene with not much internal depth 
variation; it should not be used to study properties "in the large." An example to convince 
you of the need for caution: under orthographic projection, parallel lines stay parallel instead 
of converging to a vanishing point! 
Lens systems 
LENS Vertebrate eyes and modern cameras use a lens. A lens is much wider than a pinhole, enabling 
it to let in more light. This is paid for by the fact that not all the scene can be in sharp focus 
at the same time. The image of an object at distance Z in the scene is produced at a fixed 
distance from the lens Z', where the relation between Z and Z' is given by the lens equation 
111 
-+-=- 
z zr f' 
in which f is the focal length of the lens. Given a certain choice of image distance Z,!, between 
the nodal point of the lens and the image plane, scene points with depths in a range around 
Zo, where Zo is the corresponding object distance, will be imaged in reasonably sharp focus. 
DEPTH OF FIELD This range of d.epths in the scene is referred to as the depth of field. 
Note that, because the object distance Z is typically much greater than the image dis- 
tance 
2' or f, we often make the following approximation:

## [trang 896]

Section 24.2. Image Formation 867 
Iris 
Cornea 
Figure 24.2 Horizontal cross-section of the human 
1 eye. 
Thus, the image distance 2' FZ f. We can therefore continue to use the pinhole camera per- 
spective projection equations to describe the geometry of image formation in a lens system. 
In order to focus objects that are at different distances 
2, the lens in the eye (see Fig- 
ure 24.2) changes shape, whereas the lens in a camera moves in the 2-direction. 
Light: the photometry of image formation 
Light is a crucial prerequisite for vision; without light, all irnages would be uniformly dark, 
PHOTOMETRY no matter how interesting the scene. Photometry is the study of light. For our purposes, we 
will model how the light in the scene maps into the int~ensity of light in the image plane over 
time, which we denote as I(z, 
y).l A vision system uses this model backwards, going from 
the intensity of images to properties of the world. Figure 24.3 shows a digitized image of 
a stapler on a desk, and a close-up of a 12 x 12 block of pixels extracted from the stapler 
image. A computer program trying to interpret the image would have to start from a matrix 
of intensity values like this. 
The brightness of a pixel in the image is proportional to the amount of light directed 
toward the camera by the surface patch in the scene 
that projects to the pixel. This in turn 
depends on the reflectance properties of the surface patch and on the position and distribution 
of the light sources in the scene. There is also a dependence on the reflectance properties 
of the rest of the scene, because other scene surfaces  can se:rve as indirect light sources by 
reflecting light. 
SPECULAR 
REFLECTION We can model two different kinds of reflection. Specular reflection means that light 
is reflected from the outer surface of the object, and obeys the constraint that the angle of 
reflection is equal to the angle of incidence. This is the behavior of a perfect mirror. Diffuse 
DIFFUSE 
REFLECTION reflection means that the light penetrates the surface of the object, is absorbed by the object, 
When we are concerned with changes over time we will use I(x, y, t).

## [trang 897]

868 Chapter 24. Perception 
and is then re-emitted. For a perfectly diffusing (or Lambertian) surface the light scatters 
with equal intensity in all directions. The intensity depends only on the angle of incidence 
of the light source: a light source directly overhead will reflect the most light, and a light 
source that is almost parallel to the surface will reflect almost no light. In between those two 
extremes the reflected intensity, I, obeys Lambert's cosine law, 
I = 
krocose, 
where I. is the intensity of the light source, B is the angle between the light source and 
the surface normal, and k is a constant called the albedo, which depends on the reflective 
properties of the surface. It varies from 0 (for perfectly black surfaces) to 1 (for pure white 
surfaces). 
In real life, surfaces exhibit a combination of diffuse and specular properties. Modeling 
this combination on the computer is the bread and butter of computer graphics. Rendering 
realistic images is usually done by ray tracing, which aims to simulate the physical process 
of light originating from light sources and being reflected and re-reflected multiple times. 
Color: the spectrophotometry of image formation 
In Figure 24.3 we showed a black-and-white picture, merrily ignoring the fact that visible 
light comes in a range of wavelengths-ranging from 400 nm on the violet end of the spec- 
trum to 700 nm on the red end. Some light consists of a single wavelength, corresponding to 
a color of the rainbow. But other light is a mixture of different wavelengths. Does that mean 
we need a mixture of values for our 
I(%, y) measure, rather than a single value? If we wanted 
to represent the physics of light exactly, we would indeed. But if we want only to duplicate 
the perception of light by humans (and many other vertebrates) we can compromise. Exper- 
iments (going back to Thomas Young in 1801) have shown that any mixture of wavelengths, 
no matter how complex, can be duplicated by a mixture of just three primary colors. That is, if 
you have a light generator that can linearly combine three wavelengths (typically, we choose 
red (700 nm), green (546 nrn) and blue (436 nm)), then by adjusting knobs to give more of 
(a> (b) 
 (c) 
Figure 24.3 (a) A photograph of a stapler on a desk. (b) Magnified view of a 12 x 12 
block of pixels from (a). (c) The associated image brightness values on a scale of 0 to 255.

## [trang 898]

Section 24.3. Early Image Processing Operations 869 
one color and less of another you can match any combination of wavelengths, as far as human 
visual perception is concerned. This experimental fact imeans that images can be represented 
with a vector of just three intensity numbers per pixel: one for each of the three primary wave- 
lengths. In practice, one byte each results in a 
high-fid'elity reproduction of the image. This 
trichromatic perception of color is related to the fact th~at the retina has three types of cones 
with receptivity peaks at 650 nm, 530 nm, and 430 nm, respectively, but the exact details of 
the relationship is more complex than a one-to-one mapping. 
We have seen how light reflects off objects in the scene to form an image consisting of, say, 
five million three-byte pixels. As with all sensors there will be noise in the image, and in any 
case there is a lot of data to deal with. In this section we see what can be done to the image 
data to make it easier to deal with. We will first look at tlhe operations of smoothing the image 
to reduce noise, and of detecting edges in the image. These are called "early" or "low-level" 
operations because they are the first in a pipeline of operations. Early vision operations are 
characterized by their local nature (they can be carried out in one part of the image without 
regard for anything more than a few pixels away) and by their lack of knowledge: we can 
smooth images and detect edges without having any idea what objects are in the images. This 
makes the low-level operations good candidates for 
 implenlentation in parallel hardware, 
either in vivo or in silicon. We will then look at one mid-level operation, segmenting the 
image into regions. This phase of operations is still operating 
on the image, not the scene, but 
it includes non-local processing. 
In Section 15.2, smoothing meant predicting the value of a state variable at some time 
t in the past, given evidence froin t and from other times up to the present. Now we apply 
the same idea to the spatial domain rather than the temporal: smoothing means predicting 
the value of a pixel given the surrounding pixels. Notice 
 t,hat we must keep straight the 
difference between the observed value measured at a pixel, and the true value that should 
have been measured at that pixel. These can be different because of random measurement 
terrors or because of a systematic failure-the receptor in the CCD may have gone dead. 
One way to smooth an image is to assign to each pixel the average of its neighbors. This 
will tend to cancel out extreme values. But how many neighbors should we consider--one 
pixel away, or two, or more? One answer that works well for canceling out Gaussian noise is 
GAUSSIAN FILTER a weighted average using a Gaussian filter. Recall that the Gaussian function with standard 
deviation a is 
e-x2/202 in one dimension, or 
Gdx) = 
1e-(x2+~2)/2u2 in two dimensions. 
Gu(x, 
y) = 
Applying a Gaussian filter means replacing the intensity 
 I(xO, 
yo) with the sum, over all 
(x, y) pixels, of I(z, y) G, (d), where d is the distance from (zo, 
yo) to (x, y). This kind of 
weighted sum is so common that there is a special name and notation for it. We say that the 
CONVOLUTION function h is the convolution of two functions f and g (denoted as h = f * g) if we have

## [trang 899]

870 Chapter 24. Perception 
+ oo 
h(x) = f (u) g (x - U) in one dimension, or 
u=-00 
+m +00 
h(x, y) = 
 x 
x f (u, v) g(x - u, y - v) in two dimensions. 
u=-m 
 01-00 
So the smoothing function is achieved by convolving the image with the Gaussian, I 
* G,. A 
o of 1 pixel is enough to smooth over a small amount of noise, whereas 2 pixels will smooth 
a larger amount, but at the loss of some detail. Because the Gaussian's influence fades at a 
distance, in practice we can replace the f oo in the sums with something like f 30. 
Edge detection 
EDGES The next step in early vision is to detect edges in the image plane. Edges are straight lines or 
curves in the image plane across which there is a "significant" change in image brightness. 
The goal of edge detection is to abstract away from the messy, multi-megabyte image and 
towards a more compact, abstract representation, as in Figure 24.4. The motivation is that 
edge contours in the image correspond to important scene contours. In the figure we have 
three examples of depth discontinuity, labelled 1; two surface-orientation discontinuities, 
labelled 2; a reflectance discontinuity, labelled 3; and an illumination discontinuity (shadow), 
labelled 4. Edge detection is concerned only with the image, and thus does not distinguish 
between these different types of discontinuities in the scene, but later processing will. 
Figure 24.5(a) shows an image of a scene containing a stapler resting on a desk, and 
(b) shows the output of an edge detection algorithm on this image. As you can see, there is a 
difference between the output and an ideal line drawing. The small components edges do not 
all align with each other, there are gaps where no edge appears, and there are "noise" edges 
Figure 24.4 Different kinds of edges: (1) depth discontinuities; (2) surface orientation 
discontinuities; (3) reflectance discontinuities; (4) illumination discontinuities (shadows).

## [trang 900]

Section 24.3. Early Image Processing Operations 87 1 
I Figure 24.5 (a) Photograph of a stapler (b) Edges computed 
from (a). 
 1 
that do not correspond to anything of significance in the scene. Later stages of processing will 
have to correct for these errors. How do we detect edges in an image? Consider the profile 
of image brightness along a one-dimensional cross-section perpendicular to an edge-for 
example, the one between the left edge of the desk and  the wall. It looks something like what 
is shown in Figure 24.6(a). The location of the edge 
coirresponds to x = 50. 
Because edges correspond to locations in images where the brightness undergoes a 
sharp change, a naive idea would be to differentiate the image and look for places where the 
magnitude of the derivative If(x) is large. Well, that allrnost works. In Figure 24.6(b), we see 
that, although there is a peak at x = 50, there are also subsidiary peaks at other locations (e.g., 
x = 75) that could be mistaken for true edges. These arise because of the presence of noise in 
the image. If we smooth the image first, the spurious peaks are diminished, as we see in (c). 
We have a chance to make an optimization here: we can combine the smoothing and 
the edge finding into a single operation. It is a theorem that Eor any functions f and g, 
the derivative of the convolution, (f * g)', is equal to the convolution with the derivative, 
f * (g)'. So rather than smoothing the image and then 
differ~entiating, we can just convolve 
the image with the derivative of the Gaussian smoothing function, G&. So in one dimension 
the algorithm for edge finding is: 
1, Convolve the image 1 with 
GI, to obtain R. 
2. Mark as edges those peaks in 
 I 
 I R(x) 
I 
 I that are above some prespecified threshold T. 
The threshold is chosen to eliminate spurious peaks due to noise. 
In two dimensions edges may be at any angle 0. To detect vertical edges, we have an obvious 
strategy: convolve with 
 GL(x)G,(y). In the y direction, the effect is just to smooth (be- 
cause of the Gaussian convolution), and in the x direction, the effect is that of differentiation 
accompanied with smoothing. The algorithm for detecting vertical edges then is as follows: 
1. Convolve the image I(x, y) with fv (x, y) = GL (x)G, (y) to obtain Rv (x, y) . 
2. Mark those peaks in 
1 (Rv (x, y ) ( ( that are above some prespecified threshold T.

## [trang 901]

872 Chapter 24. Perception 
-1 
 I I 
I I I I 
 I I I 
 I I 
0 10 20 30 40 50 60 70 80 90 100 
Figure 24.6 Top: Intensity profile I(z) along a one-dimensional section across a step 
edge. Middle: The derivative of intensity, It(x). Large values of this function correspond 
to edges, but the function is noisy. Bottom: The derivative of a smoothed version of the 
intensity, (I 
* G,)', which can be computed in one step as the convolution I * Gk. The noisy 
candidate edge at z = 75 has disappeared. 
In order to detect an edge at an arbitrary orientation, we need to convolve the image with two 
filters: fv = GL (x)G,(y) and fH = G; 
(y)G,(x), which is just fv rotated by 90'. The 
algorithm for detecting edges at arbitrary orientations is then as follows: 
1. Convolve the image I (x, y) with fv (x, y) and 
f~(x, y) to get Rv (x, y) and RH (x, y), 
respectively. Define R(x, y) = R$ (x, y) + R& (x, y) 
2. Mark those peaks in (IR(x, y) 
I ( that are above some prespecified threshold T. 
Once we have marked edge pixels by this algorithm, the next stage is to link those pixels that 
belong to the same edge curves. This can be done by assuming that any two neighboring 
pixels that are both edge pixels with consistent orientations must belong to the same edge 
CANNY EDGE 
DETECTION curve. This process is called Canny edge detection after the inventor, John Canny. 
Once detected, edges form the basis for much subsequent processing: we can use them 
to do stereoptic processing, detect motion, or recognize objects. 
Image segmentation 
Humans organize their perceptual input; instead of a collection of brightness values associ- 
ated with individual photoreceptors, we perceive a number of visual groups, usually associ- 
ated with objects or parts of objects. This ability is equally important for computer vision.

## [trang 902]

Section 24.4. Extracting Three-Dimensional Information 873 
SEGMENTATION Segmentation is the process of breaking an image into groups, based on similarities of 
the pixels. The basic adea is the following: Each image pixel can be associated with certain 
visual properties, such as brightness, color, and texturc2 Within an object, or a single part of 
an object, these attributes vary relatively little, whereas across an inter-object boundary there 
is typically a large change in one or the other of these attributes. We need to find a partition 
of the image into sets of pixels such that these constraints are satisfied as well as possible. 
There are a number of different ways in which this intuition can be formalized mathe- 
matically. For instance, Shi and Malik (2000) set this up as a graph partitioning problem. The 
nodes of the graph correspond to pixels, and edges to connections between pixels. The weight 
W,, on the edge connecting a pair of pixels i and j is based on how similar the two pixels 
are in brightness, color, texture etc. They then find par~titions that minimize a normalized cut 
criterion. Roughly speaking, the criterion for partitioning the g.raph is to minimize the sum 
of weights of connections across the groups and maximize the sum of weights of connections 
within the groups. 
Segmentation based purely on low-level, local attributes, such as brightness and color is 
an error-prone process. To reliably find boundaries associated with objects, one should also 
incorporate high-level knowledge of the kinds of objects one may expect to encounter in a 
scene. The Hidden Markov model formalism makes this possible for speech recognition; in 
the context of images such a unified framework remains a topic of active research. In any 
case, high-level knowledge of objects is the subject of the next section. 
In this section we show how to go from the two-dimensional image to a three-dimensional 
representation of the scene. It is important to reason about the scene, because, after all, the 
agent lives in the world, not in the image plane, and the goal of vision is to be able to interact 
with objects in the world. However, most agents need only a limited abstract representation 
of certain aspects of the scene, not of every detail. The algorithms we have seen in the rest 
of the book for dealing with the world depend on having concise descriptions of objects, not 
exhaustive enumerations of every three-dimensional surface patch. 
OBJECT 
RECOGNITION First we will cover object recognition, the process of converting features of the image 
(such as edges) into model of known objects (such as staplers). Object recognition consists 
of three steps: Segmenting the scene into distinct objects, determining the position and ori- 
entation of each object relative to the observer, and determining the shape of each object. 
Discovering the position and orientation of an object relative to the observer (the so- 
POSE called pose of the object) is most important for manipulation and navigation tasks. To move 
around in a crowded factory floor, one needs to know the locations of the obstacles, so that 
one can plan a path that avoids them. If one wants to pick up and grasp an object, one needs 
to know its position relative to the hand, so that an appropriate trajectory of moves can be 
generated. Manipulation and navigation actions typically are done in a control loop setting: 
Texture properties are based on statistics measured in a small patch centered at the pixel.

## [trang 903]

874 Chapter 24. Perception 
SLANT 
TILT 
the sensory information provides feedback to modify the motion of the robot, or the motion 
of the robot's arm. 
Let us specify position and orientation in mathematical terms. The position of a point P 
in the scene is characterized by three numbers, the (X, Y, Z) coordinates of P in a coordinate 
frame with its origin at the pinhole and the Z-axis along the optical axis (Figure 24.1). What 
we have available is the perspective projection of the point in the image (x, y) . This specifies 
the ray from the pinhole along which P lies; what we do not know is the distance. The term 
"orientation" could be used in two senses: 
1. The orientation of the object as a whole. This can be specified in terms of a three- 
dimensional rotation relating its coordinate frame to that of the camera. 
2. The orientation of the surface of the object at P. This can be specified by a normal 
vector, n-that is a vector specifying the direction that is perpendicular to the surface. 
Often we express the surface orientation using the variables slant and tilt. Slant is the 
angle between the Z-axis and n. Tilt is the angle between the X-axis and the projection 
of n on the image plane. 
When the camera moves relative to an object, both the object's distance and its orientation 
SHAPE change. What is preserved is the shape of the object. If the object is a cube, that fact is 
not changed when the object moves. Geometers have been attempting to formalize shape for 
centuries, the basic concept being that shape is what remains unchanged under some group of 
transformations, for example, combinations of rotations and translations. The difficulty lies in 
finding a representation of global shape that is general enough to deal with the wide variety of 
objects in the real world-not just simple forms like cylinders, cones, and spheres-and yet 
can be recovered easily from the visual input. The problem of characterizing the local shape 
of a surface is much better understood. Essentially, this can be done in terms of curvature: 
how does the surface normal change as one moves in different directions on the surface. For 
a plane, there is no change at all. For a cylinder, if one moves parallel to the axis, there is 
no change, but in the perpendicular direction, the surface normal rotates at a rate inversely 
proportional to the radius of the cylinder, and so on. All this is studied in the subject called 
differential geometry. 
The shape of an object is relevant for some manipulation tasks (e.g., deciding where to 
grasp an object), but its most significant role is in object recognition, where geometric shape 
along with color and texture provide the most significant cues to enable us to identify objects, 
classify what is in the image as an example of some class one has seen before, and so on. 
The fundamental question is the following: Given the fact that, during perspective pro- 
jection, all points in the three-dimensional world along a ray from the pinhole have been 
projected to the same point in the image, how do we recover three-dimensional information? 
There are a number of cues available in the visual stimulus for this, including motion, binoc- 
ular stereopsis, texture, shading, and contour. Each of these cues relies on background 
assumptions about physical scenes in order to provide (nearly) unambiguous interpretations. 
We discuss each of these cues in the five subsections that follow.

## [trang 904]

Section 24.4. Extracting Three-Dimensional Information 875 
Motion 
So far we have considered only a single image at a time.. But video cameras capture 30 frames 
per second, and the differences between frames can be an important source of information. 
If the camera moves relative to the three-dimensional scene, the resulting apparent motion 
OPTICALFLOW in the image is called optical flow. This describes the direction and speed of motion of 
features in the image as a result of relative motion between the viewer and the scene. In 
Figure 24.7(a) and (b), we show two frames from a video of' a rotating Rubik's cube. In (c) 
we display the optical flow vectors computed from these images. The optical flow encodes 
useful information about scene structure. For examplle, wh~en viewed from a moving car, 
distant objects have much slower apparent motion than close objects; thus, the rate of apparent 
motion can tell us something about distance. 
Figure 24.7 (a) A Rubik's cube on a rotating turntable. (b) The same cube, shown 19/30 
seconds later. (Courtesy of Richard Szeliski.) (c) Flow vectors calculated by comparing the 
two images in (a) and (b). (Courtesy of Joe Weber and Jitendra Malik.) 
<- 
The optical flow vector field can be represented by its components v,(x, y) in the x di- 
rection and v, (z, y) in the y direction. To measure optical flow, we need to find corresponding 
points between one time frame and the next. We exploit the fact that image patches around 
corresponding points have similar intensity patterns. Consider a block of pixels centered at 
pixel p, (xo, yo) at time to. This block of pixels is to be compared with pixel blocks centered 
at various candidate pix.els qi at (xo + D,, 
 yo + Dy) at time to + Dt. One possible measure 
SUMOFSQUARED DIFFERENCES of similarity is the sum of squared differences (SSD): 
Here, (x, y) ranges over pixels in the block centered at (zo, 
yo). We find the (D,, Dy) that 
]minimizes the SSD. The optical flow at (xo, yo) is then (v,, 
uqr) = (Dz/Dt, Dy/Dt). Alter- 
CROSS- 
CORRELATION natively, one can maximize the cross-correlation:

## [trang 905]

876 Chapter 24. Perception 
Cross-correlation works best when there is texture in the scene, resulting in windows con- 
taining a significant variation in brightness among the pixels. If one is looking at a uniform 
white wall, then the cross-correlation is going to be nearly the same for the different candidate 
matches q, and the algorithm is reduced to malung a blind guess. 
Suppose that the viewer has translational velocity T and angular velocity w (which thus 
EGOMOTION describe the egomotion). One can derive an equation relating the viewer's velocities, the 
optical flow, and the positions of objects in the scene. Assuming that f = 1, it follows that 
TY Tz 
vr(x>~) 
= 
 [Ym - wzx + w,] - 
3 [----- 
Z(X, Y) - 
wxy + 
wvx] , 
where Z(x, y) gives the z-coordinate of the point in the scene corresponding to the point in 
the image at (x, y) . 
One can get a good intuition by considering the case of pure translation. In that case, 
the flow field becomes 
Now some interesting properties come to light. Both components of the optical flow, v,(x, y) 
and v,(x, y), are zero at the point x = T,/T,, y = T,/Tz. This point is called the focus of 
FOCUS OF 
EXPANSION expansion of the flow field. Suppose we change the origin in the x-y plane to lie at the focus 
of expansion; then the expressions for optical flow take on a particularly simple form. Let 
(XI, y') be the new coordinates defined by x' = x - 
Tz/Tz, y' = y - 
Ty/Tz. Then 
This equation has some interesting applications. Suppose you are a fly trying to land on a wall 
and you want to know the time to contact at the current velocity. This time is given by ZIT,. 
Note that although the instantaneous optical flow field cannot provide either the distance Z 
or the velocity component T,, it can provide the ratio of the two and can therefore be used 
to control the landing approach. Experiments with real flies show that this is exactly what 
they use. Flies are the most dexterous fliers of any animal or machine, and it is interesting 
that they do it with a vision system that has terrible spatial resolution (having only about 600 
receptors compared to a human's 100 million) but spectacular temporal resolution. 
To recover depth, one should make use of multiple frames. If the camera is looking at 
a rigid body, the shape does not change from frame to frame, and thus we are able to better 
deal with the inherently noisy optical flow measurements. Results from one such approach 
due to Tomasi and Kanade (1992) are shown in Figures 24.8 and 24.9. 
Binocular stereopsis 
Most vertebrates have two eyes. This is useful for redundancy in case of a lost eye, but it 
helps in other ways too. Most prey have eyes on the side of the head to enable a wider field 
BINOCUIAR 
STEREOPSIS of vision. Predators have the eyes in the front, enabling them to use binocular stereopsis.

## [trang 906]

Section 24.4. Extracting Three-Dimensional Information 877 
Figure 24.8 (a) Four frames from a video sequenc~e in which the camera is moved and 
rotated relative to the object. (b) The first frame of the sequence, annotated with small boxes 
highlighting the features found by the feature detector. (Courtesy of Carlo Tomasi.) 
Figure 24.9 (a) three-dimensional reconstruction of the locations of the image features in 
Figure 24.8, shown from above. (b) The real house, taken 
from the same position. 
'The idea is similar to motion parallax, except that instead of using images over time, we use 
two (or more) images separated in space, such as are provided by the forward-facing eyes of 
humans. Because a given feature in the scene will be in a different place relative to the z-axis 
DISPARIN of each image plane, if we superpose the two images, there will be a disparity in the location 
of the image feature in the two images. You can see this in Figure 24.10, where the nearest 
point of the pyramid is shifted to the left in the right image and to the right in the left image.

## [trang 907]

878 Chapter 24. Perception 
Figure 24.10 The idea of stereopsis: different camera positions result in slightly different 
two-dimensional views of the same three-dimensional scene. 
Let us work out the geometrical relationship between disparity and depth. First, we 
will consider the case when both the eyes (or cameras) are looking forward with their optical 
axes parallel. The relationship of the right camera to the left camera is then just translation 
along the x-axis by an amount b, the baseline. We can use the optical flow equations from the 
previous section to compute the horizontal and vertical disparity as H = v, At, V = v, At, 
given that T, = b/At and T, = T, = 0. The rotational parameters w,, w,, and w, are zero. 
One obtains H = b/Z, V = 0. In words, the horizontal disparity is equal to the ratio of the 
baseline to the depth, and the vertical disparity is zero. 
FIXATE Under normal viewing conditions, humans fixate; that is, there is some point in the 
scene at which the optical axes of the two eyes intersect. Figure 24.11 shows two eyes fixated 
at a point Po, which is at a distance Z from the midpoint of the eyes. For convenience, we will 
compute the angular disparity, measured in radians. The disparity at the point of fixation Po is 
zero. For some other point P in the scene that is 6Z further away, we can compute the angular 
displacements of the left and right images of P, which we will call PL and PR, respectively. 
If each of these is displaced by an angle 60/2 relative to Po, then the displacement between 
PL and PR, which is the disparity of P, is just 60. From simple geometry, we have 
68 -b 
- --- 
6Z Z2' 
BASELINE In humans, b (the baseline) is about 6 cm. Suppose that Z is about 100 cm. Then the smallest 
detectable 68 (corresponding to the pixel size) is about 5 seconds of arc, giving a 
62 of 0.4 
mm. For Z = 30 cm, we get the impressively small value 6Z = 0.036 mm. That is, at 
a distance of 30 cm, humans can discriminate depths that differ by as little as 0.036 mm, 
enabling us to thread needles and the like.

## [trang 908]

Section 24.4. Extracting Three-Dimensional Information 879 
Figure 24.11 The relation between disparity and depth in stereopsis. 
Texture gradients 
TEXTURE Texture, in everyday language, is a property of surfaces associated with the tactile quality 
they suggest ("texture" has the same root as "textile"). In computational vision, it refers to 
a closely related concept, that of a spatially repeating pattern on a surface that can be sensed 
visually. Examples include the pattern of windows on a building, the stitches on a sweater, 
the spots on a leopard's skin, blades of grass on a lawn, pebbles on a beach and a crowd of 
people in a stadium. Sometimes the arrangement is quite periodic, as in the stitches on a 
sweater; in other instances, such as pebbles on a beach, the regularity is only in a statistical 
sense: the density of pebbles is roughly the same on different parts of the beach. 
What we just said is true in the scene. In the image, the apparent size, shape, spacing, 
TEXELS and so on of the texture elements (the texels) do indeed vary, as illustrated in Figure 24.12. 
The tiles are identical in the scene. There are two main causes for the variation in the projected 
size and shape of the tiles in the image: 
1. 
 Dijherences in the distances of the texels from the camera. Recall that under perspective 
projection, distant objects appear smaller. The scaling factor is 1/Z. 
2. 
 Differences in the foreshortening of the texels. This is related to the orientation of each 
texel relative to the line of sight from the camera. If the texel is perpendicular to the 
line of sight, there is no foreshortening. The magnitude of the foreshortening effect is 
proportional to cos a, where a is the slant of the plane of the texel. 
Through some mathematical analysis, one can compu1.e expressions for the rate of change 
of various image texel features, such as area, foreshortening, and density. These texture 
TEXTURE 
GRADIENTS gradients are functions of the surface shape, as well as its slant and tilt with respect to the 
viewer's location. 
To recover shape from texture, one can use a two-step process: (a) measure the texture 
gradients; (b) estimate the surface shape, slant, and tilt that would give rise to the measured 
texture gradients. We show the results of this process in Figure 24.12.

## [trang 909]

Chapter 24. Perception 
(a) (b) 
Figure 24.12 (a) A scene illustrating texture gradient. Assuming that the real texture 
is uniform allows recovery of the surface orientation. The computed surface orientation is 
indicated by overlaying a white circle and pointer, transformed as if the circle were painted 
on the surface at that point. (b) Recovery of shape from texture for a curved surface. (Images 
courtesy of Jitendra Malik and Ruth Rosenholtz (1994).) 
Shading 
Shading-variation in the intensity of light received from different portions of a surface in a 
scene-is determined by the geometry of the scene and by the reflectance properties of the 
surfaces. In computer graphics, the objective is to compute the image brightness I(x, y), 
given the scene geometry and reflectance properties of the objects in the scene. 
 computer 
vision aims to invert the process-that is, to recover the geometry and reflectance properties, 
given the image brightness I(x, y). This has proved to be difficult to do in anything but the 
simplest cases. 
Let us start with a situation in which we can, in fact, solve for shape from shading. 
Consider a Lambertian surface illuminated by a distant point light source. We will assume 
that the surface is distant enough from the camera so that we can use orthographic projection 
as an approximation to perspective projection. The image brightness is 
I(x, Y) = 
kn(x, 
9) . 
s , 
where k is a scaling constant, n is the unit vector normal to the surface, and s is the unit vector 
in the direction of the light source. Because n and s are unit vectors, their dot product is just 
the cosine of the angle between them. The shape of the surface is captured in the variation of 
the normal vector n along the surface. Let us assume that k and s are known. Our problem 
then is to recover the surface normal vector n(x, y) given the image intensity I(x, y). 
The first observation to make is that the problem of determining n, given the brightness 
I at a given pixel (z, y), is underdetermined locally. We can compute the angle that n makes 
with the light source vector, but that only constrains it to lie on a certain cone of directions 
with axis s and apex angle 19 = 
cos-l(11k). To proceed further, note that n cannot vary 
arbitrarily from pixel to pixel. It corresponds to the normal vector of a smooth surface patch 
and consequently must also vary in a smooth fashion-the technical term for the constraint is

## [trang 910]

Section 24.4. Extracting Three-Dimensional Information 88 1 
INTEGRABILITY integrability. Several different techniques have been developed to exploit this insight. One 
is simply to rewrite n in terms of the partial derivatives; Z, and Z, of the depth Z(x, y). This 
results in a partial differential equation for Z that can be sc~lved to yield the depth Z(x, y), 
given appropriate boundary conditions. 
One can generalize the approach somewhat. It is not necessary for the surface to be 
Lambertian nor for the light source to be a point source. As long as one is able to compute 
REFLECTANCEMAP the reflectance map R(n), which specifies the brightness of' a surface patch as a function of 
its surface normal n, essentially the same kind of techniques can be used. 
The real difficulty comes in dealing with 
interreflections. If we consider a typical in- 
door scene, such as the objects inside an office, surfaces are illuminated not only by the 
light sources, but also by the light reflected from othcr surfaces in the scene that effectively 
serve as secondary light sources. These mutual illumination effects are quite significant. The 
reflectance map formalism completely fails in this situation: image brightness depends not 
just on the surface normal, but also on the complex spatial relationships among the different 
surfaces in the scene. 
Humans clearly do get some perception of shape from, shading, so this remains an in- 
teresting problem in spite of all these difficulties. 
Contour 
When we look at a line drawing, such as Figure 24.13, we get a vivid perception of three- 
dimensional shape and layout. How? After all, we saw earlier that there is an infinity of scene 
configurations that can give rise to the same line drawing. Note that we get even a perception 
of surface slant and tilt. It could be due to a combination of high-level knowledge (about 
typical shapes) with low-level constraints. 
We will consider the qualitative knowledge available from a line drawing. As discussed 
earlier, lines in a drawing can have multiple significance. (See Figure 24.4 and the accompa- 
Figure 24.13 An evocative line drawing. (Courtesy of Isha Malik.) 
-

## [trang 911]

882 Chapter 24. Perception 
nying text.) The task of evaluating the actual significance of each line in an image is called 
LINE LABELING line labeling and was one of the first tasks studied in computer vision. For now, let us deal 
with a simplified model of the world wherein the objects have no surface marks and the lines 
due to illumination discontinuities, such as shadow edges and 
 specularities, have been re- 
moved in some preprocessing step, enabling us to limit our attention to line drawings where 
each line corresponds to either a depth or an orientation discontinuity. 
LIMB Each line then can be classified either as the projection of a limb (the locus of points on 
the surface where the line of sight is tangent to the surface) or as an edge (a surface normal 
discontinuity). In addition, each edge can be classified as convex, concave, or occluding. For 
occluding edges and limbs, we would like to figure out which of the two surfaces bordering 
the curve in the line drawing is nearer in the scene. These inferences can be represented by 
LINE LABELS giving each line one of six possible line labels as illustrated in Figure 24.14: 
1. "+" and "-" labels represent convex and concave edges, respectively. These are as- 
sociated with surface normal discontinuities wherein both surfaces that meet along the 
edge are visible. 
2. A "t" or a "-+" represents an occluding convex edge. When viewed from the camera, 
both surface patches that meet along the edge lie on the same side, one occluding the 
other. As one moves in the direction of the arrow, the surfaces are to the right. 
3. A "tt" or a 
"+in represents a limb. Here, the surface curves smoothly around to 
occlude itself. As one moves in the direction of the twin arrows, the surface lies to the 
right. The line of sight is tangential to the surface for all points on the limb. Limbs 
move on the surface of the object as the viewpoint changes. 
Of the 
6n combinatorially possible label assignments to the n lines in a drawing, only a small 
number are physically possible. The determination of these label assignments is the line 
labeling problem. Note that the problem makes sense only if the label is the same all the way 
along a line. This is not always true, because the label can change along a line for images of 
curved objects. We will deal solely with polyhedral objects, to avoid this concern. 
Huffman (1971) and Clowes (1971) independently attempted the first systematic ap- 
proach to polyhedral scene analysis. Huffman and Clowes limited their analysis to scenes 
TRIHEDRAL with opaque trihedral solids--objects in which exactly three plane surfaces come together 
at each vertex. For scenes with multiple objects, they also ruled out object alignments that 
Figure 24.14 Different kinds of line labels.

## [trang 912]

Section 24.4. Extracting Three-Dimensional Information 883 
Figure 24.15 The four kinds of trihedral vertices. 
would result in a violation of the trihedral assumption, such as two cubes sharing a common 
CRACKS edge. Cracks (i.e., "edges" across which the tangent planes are continuous) were also not 
permitted. For the trihedral world, Huffman and Clowes made an exhaustive listing of all 
the different types of vertices and the different ways in which they could be viewed under 
general viewpoint. The general viewpoint condition essentially ensures that if there is a small 
movement of the eye, none of the junctions changes character. For example, this condition 
implies that if three lines intersect in the image, the 
corresplsnding edges in the scene must 
also intersect. 
The four ways in which three plane surfaces can come together at a vertex are shown 
in Figure 24.15. These cases have been constructed by taking a cube and dividing it into 
OCTANTS eight octants. We want to generate the different possible trihedral vertices at the center of 
the cube by filling in various octants. The vertex labeled 1 corresponds to one filled octant, 3 
to three filled octants, and so on. Readers should convince themselves that these are indeed 
all the possibilities. For example, if one fills two octants in a cube, one cannot construct a 
valid trihedral vertex at the center. Note also that these four cases correspond to different 
combinations of convex and concave edges that meet at the vertex. 
The three edges meeting at the vertex partition the surrounding space into eight octants. 
A vertex can be viewed from any of the octants not occupiecl by solid material. Moving the 
viewpoint within a single octant does not result in a picture with different types of junctions. 
The vertex labeled 1 in Figure 24.15 can be viewed from any of the remaining seven octants 
to give the junction labels in Figure 24.16. 
An exhaustive listing of the different ways each vertex can be viewed results in the pos- 
sibilities shown in Figure 24.17. We get four different junction types that can be distinguished 
in the image: L-, Y-, arrow, and T-junctions. L-junctions correspond to two visible edges. Y- 
and arrow junctions correspond to a triple of edges-in a Y-junction, none of the three an-

## [trang 913]

8 84 Chapter 24. Perception 
I Figure 24.16 The different appearances of the vertex labeled 1 in Figure 24.15. 
 1 
Figure 24.17 The Huffman-Clowes label set. 
gles is greater than 180". T-junctions are associated with occlusion. When a nearer, opaque 
surface blocks the view of a more distant edge, one obtains a continuous edge meeting a half 
edge. The four T-junction labels correspond to the occlusion of four different types of edges. 
In using this junction dictionary to find a labeling for the line drawing, the problem is 
to discover which junction interpretations are globally consistent. Consistency is forced by 
the rule that each line in the picture must be assigned one and only one label along its entire 
length. Waltz (1975) proposed an algorithm for this problem (actually for an augmented ver- 
sion with shadows, cracks, and separably concave edges) that was one of the first applications 
of constraint satisfaction in A1 (see Chapter 5). In the terminology of CSPs, the variables are 
the junctions, the values are labelings for the junctions, and the constraints are that each line 
has a single label. Although the line-labeling problem for trihedral scenes is NP-complete, 
standard CSP algorithms perform well in practice.

## [trang 914]

Section 24.5. Object Recognition 885 
Vision enables us to recognize people, animals, and inanimate objects reliably. In AI or 
computer vision, it is customary to use the term object recognition to refer to all of these 
abilities. This includes determining the class of particular objects that have been imaged- 
e.g, a face-as well as recognizing specific 
objects--e.g., Bill Clinton's face. Motivating 
applications include the following: 
BlOMETRlC 
IDENTIFICATION 
 0 Biometric identification: Criminal 
investigatioiis ancl access control for restricted fa- 
cilities require the ability to identify unique individuals. Fingerprints, iris scans, and 
facial photographs result in images that must be matched to specific individuals. 
CONTENT-BASED 
IMAGE RETRIEVAL 
 0 Content-based image retrieval: It is easy to find a location in a document, if one 
exists, for the string "cat'-any text editor provides this capability. Now consider the 
problem of finding the subset of pixels in an image which correspond to a the image of 
a cat. If one had this capability, one could answer imalge queries such as "Bill Clinton 
and Nelson Mandela together," "a skater in mid-air," "the Eiffel Tower at night," and so 
on, without having had to type in caption keywords for each photograph in a collection. 
As image and video collections grow, manual annotation cannot scale. 
0 Handwriting recognition: Examples include signaturles, address blocks on envelopes, 
amounts on checks, and pen-based input on PDA,s. 
HANDWRITING 
RECOGNITION 
Vision is used to recognize not only objects, but also activities. We can identify gaits (a 
friend's walk), expressions (a smile, a grimace), gestures (aperson waving), actions (jumping, 
dancing) and so on. Research on activity recognition is still in its infancy, so in this section 
we will concentrate on object recognition. 
The problem of visual object recognition is generally easy for people, but has proved 
to be very difficult for computers. One wants to be able to identify a person's face in spite 
of variations in illumination, pose with respect to the camera, and facial expression. Any of 
these changes causes widespread differences in pixel brightness values, so a straightforward 
comparison of pixels is unlikely to work. When one wants to recognize examples of a cat- 
egory such as "car
7
', one must cope also with the within-category variation. Even the very 
restricted problem of recognition of handwritten digits in postal zip codes proved to be quite 
a challenge. 
Supervised learning or pattern classification provides a natural framework for study- 
ing object recognition. Given images of positive examiples ("faces") and negative examples 
("nonfaces"), the objective is to learn a function that can 
map novel images to one of the 
labels face, nonface. All of the techniques from Chapters 18 and 20 are plausible candidates: 
multilayer perceptrons, decision trees, nearest-neighbor classifiers, and kernel machines have 
all been applied to object recognition problems. We should note, however, that the application 
of these techniques to object recognition is far from straightforward. 
The first challenge is image segmentation. Any image will typically contain multiple 
objects, so we need first to partition it into subsets of pixels that correspond to single ob- 
jects. Once the image has been partitioned into regions, one can then input these regions or

## [trang 915]

886 Chapter 24. Perception 
assemblies of regions into a classifier to determine object labels. Unfortunately, bottom-up 
segmentation is an error-prone process, so alternatively one might seek to find object groups 
top-down. That is, search for a subset of pixels that you can classify as a face, and if you 
succeed, you have found a group! Purely top-down approaches have high computational 
complexity, because one needs to examine image windows of different sizes, and at different 
locations, as well as compare them to all the different object hypotheses. At present, most 
practical object recognition systems use such a top-down strategy, though this might change 
as bottom-up techniques improve. 
The second challenge is to ensure that the recognition process is robust against varia- 
tions in illumination and pose. Humans can recognize objects in spite of considerable vari- 
ation in precise appearance as measured by pixel brightness values. For example, we can 
recognize a friend's face under different illumination conditions, or at different angles of 
view. As an even simpler example, consider recognizing the handwritten digit 6. One should 
be able to do this at different sizes and at different positions in the image, and in spite of small 
rotations of the 
figure.3 
The key point to note here is that geometrical transformations such as translation, scal- 
ing and rotation, or transformations of image brightness caused by moving light sources phys- 
ically, have a different character than the intra-category variation such as exists between dif- 
ferent human faces. Obviously, learning is the only way to learn about the different kinds of 
human faces, or the different ways of writing the digit 4. On the other hand, the effects of 
geometric and physical transformations are systematic and one should be able to factor them 
out by a proper design of the features used to represent the training instances. 
To provide invariance under geometrical transformations, one technique that has proved 
quite effective is to preprocess the image region into a standard position, scale, and orienta- 
tion. Alternatively, we can merrily ignore the causal nature of the geometrical and physical 
transformations and think of them as just other sources of variability for the classifier. In the 
training set, examples need to be provided corresponding to all these variations, and the hope 
is that the classifier will induce an appropriate set of 
 transformations of the input so that the 
variations are factored out. 
Let us now turn to specific algorithms for object recognition. For simplicity, we focus 
on the problem in a two-dimensional setting, with both training and test examples given in 
the form of two-dimensional brightness images. In domains such as handwriting recognition, 
this is clearly sufficient. Even in the case of three-dimensional objects, an effective strategy 
is to represent them by multiple two-dimensional views (see Figure 24.18) and classify new 
objects by comparing them to (some representation of) the stored views. 
The previous section showed there are multiple cues for extracting three-dimensional 
information about a scene. Object recognition is also based on multiple cues-we identify a 
tiger by its mixture of orange and black colors, by its striped texture, and by its body shape. 
Color and texture can be represented using histograms or empirical frequency distribu- 
tions. Given an example image of a tiger, we can measure the percentage of pixels in the 
different color bins. Then, when an unknown example is presented, we can compare its color 
Complete rotation invariance is neither necessary nor desirable-one might then confuse a 6 with a 9!

## [trang 916]

Section 24.5. Object Recognition 
 -- 887 
Figure 24.18 Multiple views of two three-dimensional objects. 
histogram with that of previously seen tiger examples. To analyze textures, we consider his- 
tograms of the responses of an image to convolution 
 with filters of various orientations and 
scales, searching for a match. 
The use of shape for object recognition has proved to be much more difficult. Broadly 
speaking, there are two main approaches: brightness-based recognition, in which pixel 
brightness values are used directly, and feature-based recognition, which involves the use of 
spatial arrangements of extracted features such as edges or key points. After discussing each 
of these two approaches in more detail, we will also address the problem of pose estimation, 
i.e., determining the location and orientation of objects in the scene. 
Brightness-based recognition 
Given the subset of image pixels that corresponds to a candidate object, define the features to 
be the raw pixel brightness values themselves. Or, in a variant, one might first convolve the 
image with various linear filters and treat the pixel vahies in the resulting images as the fea- 
tures. This approach has been very successful at tasks such as handwritten digit recognition, 
as we saw in Section 20.7. 
A variety of statistical methods have been used to develop face detectors from image 
databases, including neural networks with raw pixel inputs, decision trees with features de- 
fined by various bar and edge filters, and naive Bayes models with wavelet features. Some 
results from the latter approach are shown in Figure 24.19. 
One negative aspect of using raw pixels as feature vectors is the great redundancy inher- 
ent nn this representation. Consider two nearby pixels an the cheek of a face; they are llkely 
to be very highly correlated because of similar geometry, illumination, etc. Data reduction 
techniques, such as principal component analysis, can be used successfully to reduce the di-

## [trang 917]

888 Chapter 24. Perception 
DEFORMABLE 
MATCHING 
- 
- 
24, 
Kan 
-19 Output of a face-finding algorithm. (Courtesy of Henry Schnei, 
lade.) 
mensionality of the feature vector, enabling recognition of such things as faces with greater 
speed than one would get in a higher-dimensional space. 
Feature-based recognition 
Instead of using raw pixel brightnesses as features, we can detect and mark spatially localized 
features such as regions and edges (Section 24.3). There are two motivations for using edges. 
One is data reduction-there are far fewer edges than image pixels. The other is illumination 
invariance-within a suitable range of contrasts, the edges will be detected at roughly the 
same locations, independent of precise lighting configuration. Edges are one-dimensional 
features; two-dimensional features (regions) and zero-dimensional features (points) have also 
been used. Note the difference in the treatment of spatial location in brightness-based and 
feature-based approaches. In brightness based approaches, this is coded implicitly as the 
index to a component of a feature vector. In feature-based approaches, the (x, y) location is 
the feature. 
The arrangement of edges is characteristic of an object-this is one reason why we can 
interpret line drawings (Figure 24.13) easily, even though such images do not occur in nature! 
The easiest way to use this knowledge is with a nearest-neighbor classifier. We pre-compute 
and store the configurations of edges corresponding to views of known objects. Given the 
configuration of edges corresponding to the unknown object in the query image, we can 
determine the "distance" to each member of a library of stored views. A nearest-neighbor 
classifier chooses the closest match. 
Many different definitions have been proposed for distances between images. One of 
the more interesting approaches is based on the idea of deformable matching. In his classic 
work On Growth and Form, D' Arcy Thompson (1917) observed that related but not identical

## [trang 918]

Section 24.5. Object Recognition 889 
shapes can often be deformed into alignment using simple coordinate 
 transformation^.^ In 
this paradigm, we operationalize a notion of shape similarity as a three stage process: (1) 
solve the correspondence problem between the two slhapes, (2) use the correspondences to 
estimate an aligning transform, and (3) compute the 'distance between the two shapes as a 
sum of matching errors between corresponding points, together with a term measuring the 
magnitude of the aligning transformation. 
We represent a shape by a discrete set of points sampled from the internal or external 
contours on the shape. These can be obtained as locations of edge pixels as found by an edge 
detector, giving us a set {pl,. . . ,pN) of N points. Figure 24.20(a) and (b) show sample 
points for two shapes. 
Now consider a particular sample point pi, together with the set of vectors originating 
from that point to all other sample points on a shape. These vectors express the configuration 
of the entire shape relative to the reference point. This leads to the following idea: associate 
SHAPECONTEXT with each sample point a descriptor, the shape context, whilch describes the coarse arrange- 
ment of the rest of the shape with respect to the point. More precisely, the shape context of 
pi 
is a coarse spatial histogram 
hi of the relative coordinates pk-pi of the remaining N- 1 points 
pk. A log-polar coordinate system is used for defining  the bins ensuring that the descriptor is 
more sensitive to differences in nearby pixels. An example is shown in Figure 24.20(c). 
Note that invariance to translation is intrinsic to the shape context definition since all 
measurements are taken with respect to points on the olbject. To achieve scale invariance, all 
radial distances are noirmalized by the mean distance betweein pairs of points. 
Shape contexts enable one to solve the correspondence problem between two similar 
but not identical shapes, such as seen in Figure 24.20(a) aind (b). Shape contexts will be 
different for different points on a single shape S, whereas corresponding (homologous) points 
on similar shapes S and S' will tend to have similar shape contexts. We can then set up the 
problem of finding corresponding points between the two shapes as that of finding partners 
which have similar shape contexts. 
More precisely, consider a point 
pi on the first shape: and a point qj on the second 
shape. Let Cij = 
C(pi7 qj) denote the cost of matching thesr: two points. As shape contexts 
are distributions represented as histograms, it is natural to use the 
X2 distance: 
where hi(k) and hj (Ic) denote the Icth bin of the normalized histograms at 
pi and gj . Given 
the set of costs Cij between all pairs of points i on the first shape and j on the second shape 
we want to minimize the total cost of matching subject to the constraint that the matching be 
one-to-one. This is an instance of the weighted bipartite matching problem, which can be 
solved in 
o(N~) time using the Hungarian algorithm. 
Given the correspondences at sample points, the 
 corre.spondence can be extended to 
the complete shape by estimating an aligning 
transformatior~ that maps one shape onto the 
other. Regularized thin plate splines are particularly efl'ective. Once the shapes are aligned, 
* In modem computer graphics, this idea is referred to as morphin~g.

## [trang 919]

890 Chapter 24. Perception 
(4 
 (el 
 (0 (g) 
Figure 24.20 Shape context computation and matching. (a,b) Sampled edge points of two 
shapes. (c) Diagram of the log-polar histogram bins used in computing the shape contexts. 
We use 5 bins for log r and 12 bins for 8. (d-f) Example shape contexts for reference samples 
marked by the points o, o, a in (a,b). Each shape context is a log-polar histogram of the 
coordinates of the rest of the point set measured using the reference point as the origin. 
(Dark cells mean more points in the bin.) Note the visual similarity of the shape contexts for 
o and o, which were computed for relatively similar points on the two shapes. By contrast, 
the shape context for a is quite different. (g) Correspondences between (a) and (b) found 
using bipartite matching, with costs defined by the 
X2 distance between histograms. 
computing similarity scores is relatively straightforward. The distance between two shapes 
can be defined as a weighted sum of the shape context distances between corresponding points 
and the bending energy associated with the thin plate spline. Given this distance measure, one 
can use a simple nearest-neighbor classifier to solve the recognition problem. The excellent 
performance of this approach on handwritten digit classification was described in Chapter 20. 
Pose Estimation 
In addition to determining what an object is, we are also interested in determining its pose, 
i.e., its position and orientation with respect to the viewer. For instance, in an industrial

## [trang 920]

Section 24.5. Object Recognition 89 1 
manipulation task, the robot arm cannot pick up an object until the pose is known. In the case 
of rigid objects, whether three-dimensional or two-dimensional, this problem has a simple 
ALIGNMENTMETHOD and well defined solution based on the alignment method, which we will now develop. 
The object is represented by M features or 
 distinguished points ml, mz, . . . , mM in 
three-dimensional space-perhaps the vertices of a polyhedral object. These are measured 
in some coordinate system that is natural for the object. The points are then subjected to 
an unknown three-dimensional rotation R, followed by translation by an unknown amount t 
and then projection to give rise to image feature points pl , pz, . . . , p~ on the image plane. 
In general, N # M, because some model points may be occluded, and the feature detector 
could nliss some features (or invent false ones due to noise). We can express this as 
p, = II(Rm, + t) == Q(m,) 
for a three-dimensional model point 
 mi and the 
conresponding image point pi. Here, R 
is a rotation matrix, t is a translation, and 
I3 denotes perspective projection or one of its 
approximations, such as scaled orthographic projection. The net result is a transformation Q 
that will bring the the model point 
mi into alignment with 
the image point pi. Although we 
do not know Q initially, we do know (for rigid objectis) that Q must be the same for all the 
model points. 
One can solve for Q, given the three-dimensional coordlinates of three model points and 
their two-dimensional projections. The intuition is as follows: one can write down equations 
relating the coordinates of 
pi to those of mi. In these equations, the unknown quantities 
correspond to the parameters of the rotation matrix R 
and the translation vector t. If we have 
enough equations, we ought to be able to solve for Q. We will not give a proof here; we 
merely state the following result: 
Given three noncollinear points ml, m2, and m3 in the model, and their scaled 
orthographic projections pl, p2, and p3 on the image plane, there exist exactly 
two transformations from the three-dimensional model coordinate frame to a two- 
dimensional image coordinate frame. 
These transformations are related by a reflection around the image plane and can be computed 
by a simple closed-form solution. If we could identify the corresponding model features for 
three features in the image, we could compute Q, the pose of the object. In the previous 
subsection, we discussed a technique for determining correspondences using shape context 
matching. If the object has well defined corners or other interest points, then an even simpler 
technique becomes available. The idea is to generate an~d test. We have to guess an initial cor- 
respondence of an image triplet with a model triplet and use the function FIND-TRANSFORM 
to hypothesize Q. If the guessed correspondence was correct, 
then Q will be correct and, 
when applied to the remaining model points, will result in the prediction of the image points. 
If the guessed correspondence was incorrect, then Q will be incorrect and, when applied to 
the remaining model points, would not predict the image points. 
This is the basis of the ALIGN algorithm shown in Figure 24.21. The algorithm finds 
the pose for a given model, or returns with failure. The lworst-case time complexity of 
the algorithm is proportional to the number of combinations of model triplets and image 
N M triplets, or 
 (3) ( ), times the cost of verifying each combination. The cost of verification

## [trang 921]

892 Chapter 24. Perception 
function 
A~1~N(zmage, model) returns a solution or failure 
inputs: image, a list of image feature points 
model, a list of model feature points 
for each pl , pz , p3 in 
TRIPLETS(Z~~~~) do 
for each ml , m2, ms in 
TRIPLETS(~O~~~) do 
Q +- 
FIND-TRANSFORM(PI, 
132, p3, ml, 
ma, m3) 
if projection according to Q explains image then 
return Q 
return failure 
Figure 24.21 An informal description of the alignment algorithm. 
(a) (b) 
Figure 24.22 (a) Corners found in the stapler image. (b) Hypothesized reconstruction 
overlaid on the original image. (Courtesy of Clark Olson.) 
is M log N, as we must predict the image position of each of M model points, and find the 
distance to the nearest image point, a log N operation if the image points are arranged in 
an appropriate data structure. Thus, the worst-case complexity of the alignment algorithm is 
0(M4N3 log N), where M and N are the number of model and image points, respectively. 
Techniques based on pose clustering in combination with randomization bring the complexity 
down to 
O(A4JV3). Results from the application of this algorithm to the stapler image are 
shown in Figure 24.22. 
24.6 USING VISION FOR MANIPULATION AND NAVIGATION 
One of the principal uses of vision is to provide information both for manipulating objects- 
picking them up, grasping them, twirling them, and so on-and for navigating while avoiding 
obstacles. The ability to use vision for these purposes is present in the most primitive of

## [trang 922]

Section 24.6. Using Vision for Manipulation and Navigation 893 
animal visual systems. In many cases, the visual system is minimal, in the sense that it 
extracts from the available light field just the information the animal needs to inform its 
behavior. Quite probably, modern vision systems evolved from early, primitive organisms 
that used a photosensitive spot at one end in order to orient themselves toward (or away from) 
the light. We saw in Section 24.4 that flies use a very simple optical flow detection system 
to land on walls. A classic study, What the Frog's Eye Tells the Frog's Brain (Lettvin et al., 
1959), observes of a frog that, "He will starve to death surrounded by food if it is not moving. 
His choice of food is determined only by size and movemenl.." 
Figure 24.23 Image of a road taken from a camera inside the car. The horizontal white 
I bars indicate the search windows within which the controller searches for the lane markers. 
I The poor quality of the image is not untypical of low-resolution grayscale video. 
Computer vision systems are used in 
 "organism~s" called robots. Let us consider a 
particular type of robot: an automated vehicle driving on a freeway. (See Figure 24.23.) First, 
we analyze the task; then, we identify the vision algorithms that will supply the information 
needed to perform those tasks well. The tasks faced by the driver include the following: 
1. Lateral control--ensure that the vehicle remains securely within its lane or changes lane 
smoothly when required. 
2. Longitudinal control-ensure that there is a safe distance to the vehicle in front. 
3. Obstacle avoidance-monitor vehicles in neighboring lanes and be prepared for evasive 
maneuvers if one of them decides to change lanes, 
The problem for the driver is to generate appropriate steering, acceleration, and braking ac- 
tions to best accomplish these tasks. 
For lateral control, one needs to maintain a representation of the position and orientation 
of the car relative to the lane. In the image shown in Figure 24.23, we can use edge detection 
algorithms to find edges corresponding to the lane marker segments. We can then fit smooth

## [trang 923]

8 94 Chapter 24. Perception 
curves to these edge elements. The parameters of these curves carry information about the 
lateral position of the car, the direction it is pointing relative to the lane, and the curvature of 
the lane. This information, along with information about the dynamics of the car, is all that is 
needed by the steering control system. Note also that because, from every frame to the next 
frame, there is only a small change in the position of the projection of the lane in the image, 
one knows where to look for the lane markers in the image-in the figure, we need to look 
only in the areas marked by parallel white bars. 
For longitudinal control, one needs to know distances to the vehicles in front. This can 
be accomplished with binocular stereopsis or optical flow. Both approaches can be simplified 
by exploiting the domain constraints derived from the fact that one is driving on a planar 
surface. Using these techniques, vision-controlled cars can now drive at highway speeds for 
long periods. 
The driving example makes one point very clear: for a spec& task, one does not need 
to recover all the information that, in principle, can be recovered from an image. One does 
not need to recover the exact shape of every vehicle, solve for shape-from-texture on the grass 
surface adjacent to the freeway, and so on. The needs of the task require only certain kinds of 
information and one can gain considerable computational speed and robustness by recovering 
only that information and fully exploiting the domain constraints. Our purpose in discussing 
the general approaches in the previous section was that they form the basic theory, which one 
can specialize for the needs of particular tasks. 
Although perception appears to be an effortless activity for humans, it requires a significant 
amount of sophisticated computation. The goal of vision is to extract information needed for 
tasks such as manipulation, navigation, and object recognition. 
The process of image formation is well-understood in its geometric and physical as- 
pects. Given a description of a three-dimensional scene, we can easily produce a picture 
of it from some arbitrary camera position (the graphics problem). Inverting the process 
by going from an image to a description of the scene is more difficult. 
To extract the visual information necessary for the tasks of manipulation, navigation, 
and recognition, intermediate representations have to be constructed. Early vision 
image-processing algorithms extract primitive features from the image, such as edges 
and regions. 
There are several cues in the image that enable one to obtain three-dimensional informa- 
tion about the scene: motion, stereopsis, texture, shading, and contour analysis. Each of 
these cues relies on background assumptions about physical scenes in order to provide 
nearly unambiguous interpretations. 
Object recognition in its full generality is a very hard problem. We discussed brightness- 
based and feature-based approaches. We also presented a simple algorithm for pose 
estimation. Other possibilities exist.

## [trang 924]

Section24.7. Summary 
BIBLIOGRAPHICAL AND HISTORICAL NOTES 
Systematic attempts to understand human vision can be traced back to ancient times. Eu- 
clid (ca. 300 B.c.) wrote about natural perspective-the mapping that associates, with each 
point P in the three-dimensional world, the direction of the ray OP joining the center of 
projection 0 to the point P. He was well aware of the notion of motion parallax. The math- 
ematical understanding of perspective projection, this time in the context of projection onto 
planar surfaces, had its next significant advance in the 15th century in Renaissance Italy. 
Brunelleschi (1413) is usually credited with creating the first paintings based on geometri- 
cally correct projection of a three-dimensional scene. In 1435, Alberti codified the rules and 
inspired generations of artists whose artistic achievements amaze us to this day. Particularly 
notable in their development of the science of perspective, as it was called in those days, were 
Leonardo da Vinci and Albrecht Diirer. Leonardo's late 15th century descriptions of the in- 
terplay of light and shade (chiaroscuro), umbra and penumbra regions of shadows, and aerial 
perspective are still worth reading in translation (Kemp, 1989). 
Although perspective was known to the Greeks, they 
 were curiously confused by the 
role of the eyes in vision. Aristotle thought of the eyes as devices emitting rays, rather in 
the manner of modern laser range finders. This mistaken view was laid to rest by the work 
of Arab scientists, such as Alhazen, in the 10th century. The development of various kinds 
of cameras followed. These consisted of rooms (camera is L,atin for "chamber") where light 
would be let in through a small hole in one wall to cast an image of the scene outside on the 
opposite wall. Of course, in all these cameras, the image was inverted, which caused no end 
of confusion. If the eye was to be thought of as such an imagl~ng device, how do we see right 
side up? This enigma exercised the greatest minds of 
 the era (including Leonardo). It took 
the work of Kepler and Descartes to settle the question. Descartes placed an eye from which 
the opaque cuticle had been removed in a hole in a window shutter. The result was an inverted 
image formed on a piece of paper laid out on the retina. While the retinal image is indeed 
inverted, this does cause a problem because the brain interprets the image the right way. In 
modern jargon, one just has to access the data structure appropriately. 
The next major advances in the understanding of vision took place in the 19th century. 
The work of Helmholtz and Wundt, described in Chapi-er 1, established psychophysical ex- 
perimentation as a rigorous scientific discipline. Through the work of Young, Maxwell, and 
Helmholtz, a trichromatic theory of color vision was established. That humans can see depth 
if the images presented to the left and right eyes are slightly different was demonstrated by 
Wheatstone's (1838) invention of the stereoscope. The device immediately became popular 
in parlors and salons throughout Europe. The essential concept of binocular stereopsis-that 
two images of a scene taken from slightly different viewpoir~ts carry information sufficient 
to obtain a three-dimensional reconstruction of the scene, was exploited in the field of pho- 
togrammetry. Key mathematical results were obtained; for example, Kruppa (1913) proved 
that, given two views of five distinct points, one could reconstruct the rotation and translation 
between the two camera positions as well as the depth of the scene (up to a scale factor). Al- 
though the geometry of stereopsis had been understood for a long time, the correspondence

## [trang 925]

896 Chapter 24. Perception 
problem in photogrammetry used to be solved by humans trying to match up corresponding 
points. The amazing ability of humans in solving the correspondence problem was illustrated 
by Julesz's (1971) invention of the random dot stereogram. Both in computer vision and 
in photogrammetry, much effort was devoted to solving the correspondence problem in the 
1970s and 1980s. 
The second half of the 19th century was a major foundational period for the psy- 
chophysical study of human vision. In the first half of the 20th century, the most significant 
research results in vision were obtained by the Gestalt school of psychology, led by Max 
Wertheimer. With the slogan "The whole is different from the sum of the parts," they pro- 
moted the view that complete forms, rather than components such as edges, should be the 
primary units of perception. 
The period after World War 
 I1 was marked by renewed activity. Most significant was 
the work of J. J. Gibson (1950, 1979), who pointed out the importance of optical flow, as 
well as texture gradients in the estimation of environmental variables such as surface slant 
and tilt. He reemphasized the importance of the stimulus and how rich it was. Gibson, Olum, 
and Rosenblatt (1955) pointed out that the optical flow field contained enough information 
to determine the egomotion of the observer relative to the environment. In the computational 
vision community, work in that area and in the (mathematically equivalent) area of glean- 
ing structure from motion developed mainly in the 1980s and 1990s. The seminal work of 
Koenderink and van Doorn (1975), Ullman (1979), and Longuet-Higgins (1981) sparked this 
activity. Early concerns about the stability of structure from motion were allayed by the work 
of Tomasi and Kanade (1992) who showed that with the use of multiple frames, and the 
resulting wide base line, shape could be recovered quite accurately. 
Chan et al. (1998) describe the astounding visual apparatus of the fly, which has tempo- 
ral visual acuity ten times greater than humans. That is, a fly could watch a movie projected 
at up to 300 frames per second and recognize individual frames. 
A conceptual innovation introduced in the 1990s was the study of projective struc- 
ture from motion. In this setting camera calibration is not necessary, as was shown by 
Faugeras (1992). This discovery is related to the introduction of the use of geometrical 
invariants in object recognition, as surveyed by Mundy and Zisserman (1992), and the de- 
velopment of affine structure from motion by Koenderink and Van Doorn (1991). In the 
1990s, with great increase in computer speed and storage, and the widespread availability 
of digital video, motion analysis found many new applications. Building geometrical mod- 
els of real world scenes for rendering by computer graphics techniques proved particularly 
popular, led by reconstruction algorithms such as the one developed by Debevec, Taylor and 
Malik (1996). The books by Hartley and Zisserman (2000) and Faugeras et al. (2001) provide 
a comprehensive treatment of the geometry of multiple views. 
In computational vision, major early works in inferring shape from texture are due 
to Bajscy and Liebermann (1976) and Stevens (1981). Whereas this work was for planar 
surfaces, a comprehensive analysis for curved surfaces is due to Garding (1992) and Malik 
and Rosenholtz (1997). 
In the computational vision community, inferring shape from shading was first studied 
by Berthold Horn (1970). Horn and Brooks (1989) present an extensive survey of the main

## [trang 926]

Section 24.7. Summary 897 
papers in the area. This framework made a number sf simplifying assumptions, the most 
critical of which was ignoring the effect of mutual illiumination. The importance of mutual 
illumination has been well appreciated in the computeir graphics community, where ray trac- 
ing and radiosity have been developed precisely to take mutual illumination into account. A 
theoretical and empirical critique may be found in Forsyth and Zisserman (1991). 
In the area of inferring shape from contour, after the key initial contributions of Huff- 
man (1971) and Clowes (1971), Mackworth (1973) and Sugihara (1984) completed the anal- 
ysis for polyhedral objects. Malik (1987) developed a labeling scheme for piecewise smooth 
curved objects. Kirousis and Papadimitriou (1988) showed that line-labeling for trihedral 
scenes is NP-complete. 
Understanding the visual events in the projection of smooth curved objects requires 
an interplay between differential geometry and singularity theory. The best study is Koen- 
derink's (1990) Solid Shape. 
The seminal work in three-dimensional object 
re~cognilion was Roberts's (1963) thesis 
at MIT. It is often considered to be the first PhD thesis in computer vision and it introduced 
several key ideas, including edge detection and model-based matching. Canny edge detec- 
tion was introduced in Canny (1986). The idea of alignment, also first introduced by Roberts, 
resurfaced in the 1980s in the work of Lowe (1987) 
and Huttenlocher and Ullman (1990). 
Significant improvements in the efficiency of pose esitimation by alignment were obtained 
by Olson (1994). Another major strand in research on 3D object recognition has been the 
approach based on the idea of describing shapes in terms of volumetric primitives, with gen- 
eralized cylinders, introduced by Tom Binford (197 
11, proving particularly popular. CYLINDER 
While computer vision research on object recognition largely focused on issues arising 
from the projection of three-dimensional objects onto two-dimensional images, there was a 
parallel tradition in the pattern recognition community that viewed the problem as one of 
pattern classification. The motivating examples were in domains such as optical character 
recognition and handwritten zip code recognition where the primary concern is that of learn- 
ing the typical variations characteristic of a class of objects and separating them from other 
classes. See LeCun et al. (1995) for a comparison of approaches. Other work on object 
recognition includes that of Sirovitch and Kirby (1987) and of Viola and Jones (2002) for 
face recognition. Belongie et al. (2002) describe the shape context approach. Dickrnanns and 
Zapp (1987) first demonstrated visually controlled car driving on freeways at high speeds; 
Pomerleau (1993) achieved similar performance using a neural network approach. 
Vision Science: Photons to Phenomenology by Stephen Palmer (1999) provides the 
best comprehensive treatment of human vision; the books Eye, Brain and Vision by David 
Hubel (1988) and Perception by Irvin Rock (1984) are short introductions centered on neu- 
rophysiology and perception respectively. 
For the field of computer vision, the most comprehensive textbook available today is 
Computer Vision: A Modern Approach by David Forsyth and Jean Ponce. Considerably 
shorter accounts can be found in the books by Nalwa (1993) and by Trucco and Verri (1998). 
Robot Vision (Horn, 1986) and Three-Dimensional Computer Vision (Faugeras, 1993) are 
two older and still useful textbooks, each with its specialized set of topics. David Marr's 
book Vision (Marr, 1982) played a major role in connectnng computer vision to the traditional

## [trang 927]

898 Chapter 24. Perception 
areas of biological vision-psychophysics and neurobiology. Two of the main journals for 
computer vision are the IEEE Transactions on Pattern Analysis and Machine Intelligence 
and the International Journal of Computer Vision. Computer vision conferences include 
ICCV (International Conference on Computer Vision), CVPR (Computer Vision and Pattern 
Recognition), and ECCV (European Conference on Computer Vision). 
24.1 In the shadow of a tree with a dense, leafy canopy, one sees a number of light spots. 
Surprisingly, they all appear to be circular. Why? After all, the gaps between the leaves 
through which the sun shines are not likely to be circular. 
24.2 Label the line drawing in Figure 24.24, assuming that the outside edges have been la- 
beled as occluding and that all vertices are trihedral. Do this by a backtracking algorithm that 
examines the vertices in the order A, B, C, and D, picking at each stage a choice consistent 
with previously labeled junctions and edges. Now try the order B, D, A, and C. 
Figure 24.24 A drawing to be labeled, in which all vertices are trihedral. 
24.3 Consider an infinitely long cylinder of radius r oriented with its axis along the y-axis. 
The cylinder has a Lambertian surface and is viewed by a camera along the positive x-axis. 
What will you expect to see in the image if the cylinder is illuminated by a point source 
at infinity located on the positive x-axis? Explain your answer by drawing the isobrightness 
contours in the projected image. Are the contours of equal brightness uniformly spaced? 
24.4 Edges in an image can correspond to a variety of events in a scene. Consider the 
cover of this book, and assume that it is a picture of a real three-dimensional scene. Identify

## [trang 928]

Section 24.7. Summary 899 
Figure 24.25 Top view of a two-camera vision system observing a bottle with a wall 
I behind. 
ten different brightness edges in the image, and for each, state whether it corresponds to a 
discontinuity in (a) depth, (b) surface normal, (c) reflectance:, or (d) illumination. 
24.5 Show that convolution with a given function f c;ommutes with differentiation; that is, 
show that (f 
* g)' = f * g' . 
24.6 A stereoscopic system is being contemplated for terrain mapping. It will consist of two 
CCD cameras, each having 512 x 512 pixels on a 10 cn? x 10 cm square sensor. The lenses 
to be used have a focal length of 16 cm, with the focus fixed at infinity. For corresponding 
points (ul, vl) in the left image and (u2, v2) in the right image, vl = v2 because the x-axes 
in the two image planes are parallel to the epipolar lines. The optical axes of the two cameras 
are parallel. The baseline between the cameras is 1 meter. 
a. If the nearest range to be measured is 16 meters, what is the largest disparity that will 
occur (in pixels)? 
b. What is the range resolution at 16 meters, due to the pixel spacing? 
c. What range corresponds to a disparity of one pixel? 
24.7 Suppose we wish to use the alignment algorithim in an industrial situation in which 
flat parts move along a conveyor belt and are photographed by a camera vertically above 
the conveyor belt. The pose of the part is specified by three variables--one for the rota- 
tion and two for the two-dimensional position. This sinnplifies the problem and the function 
FIND-TRANSFORM needs only two pairs of corresponding irnage and model features to de- 
termine the pose. Determine the worst-case complexity of the alignment procedure. 
24.8 (Courtesy of Pietro Perona.) Figure 24.25 shows two cameras at X and Y observing a 
scene. Draw the image seen at each camera, assuming that all named points are in the same 
horizontal plane. What can be concluded from these tw'o images about the relative distances 
of points A, B, C, D, and E from the camera baseline, and on what basis? 
24.9 Which of the following are true, and which are fallse? 
a. Finding corresponding points in stereo images is the easiest phase of the stereo depth- 
finding process.

## [trang 929]

900 Chapter 24. Perception 
b. Shape-from-texture can be done by projecting a grid of light-stripes onto the scene. 
c. The 
Huffman-Clowes labelling scheme can deal with all polyhedral objects. 
d. In line drawings of curved objects, the line label can change from one end of the line to 
the other. 
e. In stereo views of the same scene, greater accuracy is obtained in the depth calculations 
if the two camera positions are further apart. 
f. Lines with equal lengths in the scene always project to equal lengths in the image. 
g. Straight lines in the image necessarily correspond to straight lines in the scene. 
24.10 Figure 24.23 is taken from the point of view of a car in the exit lane of a freeway. 
Two cars are visible in the lane immediately to the left. What reasons does the viewer have 
to conclude that one is closer than the other?
