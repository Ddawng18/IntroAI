---
source: AIMA 2nd edition, Chapter 24 "Perception" (book p.863–900; PDF p.892–929)
topics: [computer vision, image formation, early vision, stereopsis, optical flow, object recognition, pose estimation, robot vision]
last_processed: 2026-12-09
---

# Chương 24. Perception — Nhận thức

## Bản đồ tiết mục (Section map)

| Mục | Tiêu đề | Tóm tắt 1 dòng | Trang PDF |
|---|---|---|---|
| Mở đầu | Perception and sensors | Feature extraction vs reconstruction | 892–893 |
| 24.2 | Image Formation | Geometry, photometry | 894–898 |
| 24.2 ▸ | Images without lenses: the pinhole camera | Perspective, vanishing point | 894–895 |
| 24.2 ▸ | Lens systems | Lens equation, depth of field | 895–896 |
| 24.2 ▸ | Light: photometry | Specular vs diffuse | 896–897 |
| 24.2 ▸ | Color: spectrophotometry | Trichromacy | 897–898 |
| 24.3 | Early Image Processing Operations | Smoothing, edges, segmentation | 898–902 |
| 24.3 ▸ | Smoothing and convolution | Gaussian filter | 898–899 |
| 24.3 ▸ | Edge detection | Derivative of Gaussian | 899–901 |
| 24.3 ▸ | Image segmentation | Normalized cut | 901–902 |
| 24.4 | Extracting Three-Dimensional Information | Five cues | 902–913 |
| 24.4 ¶ | Pose, surface orientation, shape | Slant, tilt, curvature | 902–903 |
| 24.4 ▸ | Motion | Optical flow | 904–905 |
| 24.4 ▸ | Binocular stereopsis | Disparity and depth | 905–908 |
| 24.4 ▸ | Texture gradients | Texels, foreshortening | 908–909 |
| 24.4 ▸ | Shading | Integrability, reflectance map | 909–910 |
| 24.4 ▸ | Contour | Line labels, trihedral world | 910–913 |
| 24.5 | Object Recognition | Applications; two approaches | 914–921 |
| 24.5 ▸ | Brightness-based recognition | Pixel features, PCA | 916–917 |
| 24.5 ▸ | Feature-based recognition | Edges, shape contexts | 917–919 |
| 24.5 ▸ | Pose Estimation | Alignment, ALIGN | 919–921 |
| 24.6 | Using Vision for Manipulation and Navigation | Lateral, longitudinal, obstacles | 921–923 |
| 24.7 | Summary | Five points | 923–924 |
| — | Bibliographical notes | Euclid to computational vision | 924–928 |
| — | Exercises 24.1–24.10 | Ten problems | 927–929 |

## Tóm tắt (Summary)

Perception gives an agent information about the world; the chapter treats vision, the most useful sense. Percepts serve either feature extraction — a few features driving a reactive program, as with the wumpus agent's five one-bit sensors or a fly steering within 30 ms — or model-based reconstruction: graphics computes $S=f(W)$, while vision seeks $W=f^{-1}(S)$, which has no proper inverse and is too costly even probabilistically.

The pipeline runs from early vision (smoothing, edges) through mid-level grouping to recognition by motion, stereopsis, texture, shading and contour, and on to manipulation and navigation, where only task-relevant information need be recovered.

## Nội dung chi tiết (Detailed content)

### Mở đầu: sensors and inverse graphics (PDF 892–893)

"A sensor is anything that can record some aspect of the environment and pass it as input to an agent program" — from a one-bit switch to the retina's hundred million elements. Vision is the focus (hearing §15.6, touch Chapter 25); robots may also sense radio, infrared or GPS, or echo-locate. Model-based perception inverts $S=f(W)$, fixed by physics and optics, but $W=f^{-1}(S)$ fails: corners hide surfaces, and a toy Godzilla mimics a real monster. The extract writes $P(W)=P(W \mid S)P(S)$ `[KHÔNG RÕ: thiếu mẫu số chuẩn hoá]`; even that is too costly, and an agent needs only whether a tiger is in the brush.

### 24.2 Image formation (PDF 894–898)

Light falls on an image plane — CCD, film, or retina with 100 million rods and 5 million cones — divided into pixels. Pinhole projection sends $(X,Y,Z)$ to $(x,y)$ with $x=-fX/Z$, $y=-fY/Z$ `[KHÔNG RÕ: hệ thức hiển thị bị mất; suy từ nhận xét "Z ở mẫu số" và "ảnh bị lật"]`; parallel lines converge at the vanishing point $p_\infty=(fU/W,\,fV/W)$. Scaled orthographic projection replaces $f/Z$ by $s=f/Z_0$ when depth varies little. A lens keeps only a depth-of-field band sharp: $\frac{1}{Z}+\frac{1}{Z'}=\frac{1}{f}$ with $Z\gg Z'$, so $Z'\approx f$; the eye focuses by reshaping its lens, a camera by moving it.

"Photometry is the study of light": scene light becomes $I(x,y)$, or $I(x,y,t)$ over time. Specular reflection is mirror-like; diffuse (Lambertian) light scatters equally, with $I=kI_s\cos\theta$ and albedo $k\in[0,1]$. Light spans 400–700 nm; Young (1801) showed three primaries (700, 546, 436 nm) match any mixture, so three bytes per pixel suffice.

### 24.3 Early image processing (PDF 898–902)

Early operations are local and knowledge-free, hence parallelisable; mid-level ones are non-local. Smoothing predicts a pixel from neighbours: a Gaussian average cancels Gaussian noise, $G_\sigma(x)=\frac{1}{\sqrt{2\pi}\sigma}e^{-x^2/2\sigma^2}$, applied by convolution,
$$h(x)=\int f(u)\,g(x-u)\,du, \qquad h(x,y)=\iint f(u,v)\,g(x-u,y-v)\,du\,dv .$$
$\sigma=1$ pixel removes small noise, $\sigma=2$ more at the cost of detail; sums truncate near $\pm3\sigma$.

"Edges are straight lines or curves in the image plane across which there is a significant change in image brightness", marking depth, orientation, reflectance or illumination discontinuities. Derivatives amplify noise, but $(f*g)'=f*g'$, so convolve with $G'_\sigma$ and threshold peaks of $|R|$; vertical edges use $f_V=G'_\sigma(x)G_\sigma(y)$, any orientation adds its 90° rotation, with $R=\sqrt{R_V^2+R_H^2}$; linking consistent neighbours gives Canny edge detection.

"Segmentation is the process of breaking an image into groups, based on similarities of the pixels": Shi and Malik (2000) partition a pixel graph whose weights $W_{ij}$ measure similarity, minimising a normalized cut; local cues err, so object knowledge should enter.

### 24.4 Reconstructing the 3D world (PDF 902–913)

Recognition has three stages: segment, find pose, find shape. Only the ray through $(x,y)$ is observable; orientation is the surface normal $n$, given by slant (angle to the $Z$-axis) and tilt (angle to the $X$-axis of $n$'s projection); local shape is curvature.

**Motion.** Optical flow is apparent feature motion, faster nearby. Correspondence minimises the sum of squared differences,
$$SSD(D_x,D_y)=\sum_{(x,y)}\left[I(x,y,t_0)-I(x+D_x,y+D_y,t_0+\Delta t)\right]^2,$$
giving flow $(D_x/\Delta t,D_y/\Delta t)$, or maximises cross-correlation, which needs texture. The egomotion equation `[KHÔNG RÕ: bị lỗi trích xuất]` gives, for pure translation, a focus of expansion at $x=T_x/T_z$, $y=T_y/T_z$ and time to contact $Z/T_z$ — enough for a fly, though $Z$ and $T_z$ stay inseparable; multiple frames tame noise (Tomasi and Kanade, 1992).

**Binocular stereopsis.** With baseline $b$ and parallel axes, disparity is $H=b/Z$, $V=0$; with fixation, $\delta\theta\approx b\,\delta Z/Z^2$, so $b\approx6$ cm gives $\delta Z=0.4$ mm at 1 m and $0.036$ mm at 30 cm.

**Texture gradients.** Texture is "a spatially repeating pattern on a surface that can be sensed visually", in texels; projected texel size varies with distance ($1/Z$) and foreshortening ($\cos\alpha$, the texel's slant). These gradients reveal shape, slant and tilt, assuming uniform texture.

**Shading.** For a Lambertian surface, $I=k\,n\cdot s$; one pixel leaves $n$ on a cone of apex angle $\theta=\cos^{-1}(I/k)$, so integrability — smooth $n$ via $Z_x,Z_y$ — yields a partial differential equation for $Z(x,y)$. The reflectance map $R(n)$ generalises this, but interreflections break the model.

**Contour.** Lines are limbs (where sight grazes the surface) or edges (convex, concave, occluding); six labels give $6^n$ assignments, few possible. Huffman (1971) and Clowes (1971) analysed opaque trihedral solids: four vertex types, hence four junctions — L, Y, arrow, T. Waltz (1975) solved labeling by constraint satisfaction; it is NP-complete, though CSP algorithms do well.

### 24.5 Object recognition (PDF 914–921)

Recognising a class or an individual serves biometrics, image retrieval and handwriting recognition. Supervised learning supplies the framework, with two challenges: segmentation (bottom-up errs; top-down window search is costly but usual) and invariance to illumination and pose — geometric effects can be factored out by preprocessing, within-category variation must be learned. Complete rotation invariance is "neither necessary nor desirable — one might then confuse a 6 with a 9".

Brightness-based recognition uses raw or filtered pixels (digits; face detectors with wavelet naive Bayes, PCA removing redundancy). Feature-based recognition uses edges, regions or points: edges cut data and survive lighting change, so nearest-neighbour matching over stored configurations works; deformable matching (D'Arcy Thompson, 1917) estimates an aligning transform. Shape context describes each point by a log-polar histogram $h_i$ (5 radial × 12 angular bins) with $\chi^2$ costs
$$C_{ij}=\tfrac{1}{2}\sum_k\frac{[h_i(k)-h_j(k)]^2}{h_i(k)+h_j(k)},$$
matched one-to-one by the Hungarian algorithm in $O(N^3)$ and extended by thin plate splines.

**Pose estimation.** With $M$ model and $N$ image points ($N\neq M$), $p_i=\Pi(Rm_i+t)=Q(m_i)$. Three non-collinear points give exactly two reflection-related transforms; ALIGN guesses triplets, calls FIND-TRANSFORM and verifies, worst case $O(M^4N^3\log N)$ `[KHÔNG RÕ: biểu thức rút gọn bị lỗi trích xuất]`.

### 24.6 Vision for manipulation and navigation (PDF 921–923)

Primitive systems extract only what behaviour needs. For a freeway vehicle: lateral control, longitudinal control, obstacle avoidance. Curves fitted to lane-marker edges give lateral position, heading and lane curvature, with frame-to-frame continuity fixing the search windows; distance uses stereopsis or optical flow plus the planar-road constraint. Such cars drive at highway speeds, because domain constraints buy speed and robustness.

## Số liệu & dữ kiện (Numbers & data)

| Item | Value | Trang PDF |
|---|---|---|
| Retina | >100 million elements; ~100M rods, 5M cones | 892, 894 |
| Fly | 30 ms reaction; ~600 receptors; 10× human temporal acuity | 892, 905, 925 |
| Spectrum | 400–700 nm; primaries 700/546/436; cone peaks 650/530/430 | 897–898 |
| Human stereo | $b\approx6$ cm; 0.4 mm at 1 m; 0.036 mm at 30 cm | 907 |

## Ngoại lệ & cảnh báo (Exceptions & warnings)

- $f$ has no inverse: hidden surfaces and scale ambiguity are unrecoverable, and the probabilistic version is still infeasible.
- Scaled orthographic projection fails "in the large"; a lens keeps only a depth-of-field band sharp.
- Differentiating noisy brightness creates spurious edges; cross-correlation fails on textureless surfaces.
- Shape from shading is locally a cone of normals; the reflectance map fails under interreflections.
- Line labeling assumes opaque trihedral objects, no cracks or shadows, one label per line — false for curved objects; in alignment $N\neq M$ and three points leave two reflection-related solutions, so verification is mandatory.
- `[KHÔNG RÕ: nhiều công thức hiển thị bị mất trong bản trích — perspective projection, hệ số Gaussian, SSD, egomotion, độ phức tạp rút gọn]`.

## Nguồn gốc (Provenance)

- Nguồn: `raw/book/chapters/24_perception.md`, AIMA 2nd edition PDF, trang PDF 892–929 = trang sách 863–900 (trang sách = N − 29).
- Running header: §24.2 (p.865), §24.3 (p.869), §24.4 (p.873), §24.5 (p.885), §24.6 (p.893), §24.7 Summary (p.895); phần mở đầu không in số mục. Hình 24.1–24.25: pinhole, mắt, stapler, edges, Rubik, stereopsis, texture, labels, views, faces, ALIGN, road.
- Chân trang: $I(x,y,t)$ (p.867); texture as patch statistics (p.873); rotation invariance undesirable (p.886); morphing (p.889); OCR đã sửa "uni/vashed", "touclh".

## Chủ đề liên quan (Related)

- [25_robotics.md](25_robotics.md) — tactile sensing and dexterous manipulation (Chapter 25).
- [14_probabilistic_reasoning.md](14_probabilistic_reasoning.md) — probability machinery behind $P(W \mid S)$.
