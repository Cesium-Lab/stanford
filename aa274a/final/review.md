# Review from midterm on

## Lecture 9
### Iterative Closest Point
- Goal: relative pose from $P_A$ to $P_B$
- ![alt text](images/image.png)
- Alignment with known correspondences
  - ![alt text](images/image-1.png)

### SLAM (simulataneous localization and mapping)
- Uses ICP relative poses 
- **Pose graph**: nodes are poses, edges are measurements between poses/landmarks
- Front End:
  - Pose graph from raw sensor measurements
- Back End:
  - Pose graph optimization (PGO)
- Can build pose graph from RGB camera (or RGB-D for depth)

### Geometric CV
- Calibration matrix (intrinsic) vs. camera pose (extrinsic)
- N Point Perspective (PnP)
  - Match 2D points with 3D points in a pre-existing model
- Structure from Motion (SfM)
  - Different perspectives
  - Point cloud and camera poses 

### Pinhole camera model
- RGB color vectors
  - ![alt text](images/image-2.png)
-  ![alt text](images/image-3.png)
-  Mapping *p* to pixel coordinates *(u,v)*
-  Idea
   -  Block off most of the rays
   -  No lens but tiny aperture
   -  Appears UPSIDE DOWN
-  Image plane has $z=1$
-  Knowing ratio between dimensions
-  ![alt text](images/image-4.png)
-  Intrinsic matrix and skew parameter
   -  ![alt text](images/image-5.png)
   -  5 parameters in total
-  Issues
   -  Trade-off between brightness and bluriness
   -  Can use lens instead to focus rays
   - ![alt text](images/image-6.png)
 - Camera calibration
   - Determine K, R, t from correspondences
- REVIEW the thing about the calibration

## Lecture 10
- Perpective-n-point (PnP) problem
- ![alt text](images/image-7.png)
- SVD then simgular vector with smallest simgular value
- Structure from Motion (SFM)
  - Fundamental matrix (8-point algorithm)
  - Use *F* to estimate camera projection matrices
  - Use for triangulation 
  - front-end in visual SLAM
- RANSAC (random sample consensus)
  - Describe key points
    - Invariance relative to pose, scale, illumination
    - Distinctiveness
  - Process
    - Make rotation matrix based off of random points, see how many others are inliers
  - Minimum number of iterations $k_bar$ to find outlier-free set with probability >= $p$:
    - ![alt text](images/image-8.png)
  - Return fit with highest score

### Lecture 11
- Methods
  - Structure from Motion (SFM)
  - Epipolar constraint derivation
    - ![alt text](images/image-9.png)
  - Fundamental matrix
    - ![alt text](images/image-10.png)
- Convolutions
  - Filter usually called "mask" or "kernel"
    - normalized has total as 1
  - Moving average: all 1
  - Gaussian smoothing: larger in center
  - Sobel Mask
    - Derivative as a convolution operator
    - Gets derivative in a direction
- Harris detector
  - Detect corner points. Not invariant to scale and geometric affine changes
- Semantic Perception
  - Downsample and upsample when classifying words
- SLAM
  - Bundle adjustment: robot traj and point cloud
    - Find poses and feature locations as consistent as possible with meas.
  - Pose Graph: pose first then map in post processing
- 