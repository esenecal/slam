# Intersection of Two Lines

Sources:

* [https://stackoverflow.com/questions/4977491/determining-if-two-line-segments-intersect/4977569#4977569](https://stackoverflow.com/questions/4977491/determining-if-two-line-segments-intersect/4977569#4977569)
* [https://www.baeldung.com/cs/intersection-line-segment-rectangle](https://www.baeldung.com/cs/intersection-line-segment-rectangle)

We represent each rectangle as four lines, then check if any of the line segments intersect with the ray. Let's say we have the line segment AB (rectangle) and the raycast UV, where U is the agent's location and V is the bounds of the area.

$A=\begin{bmatrix}a_1\\ a_2\end{bmatrix},B=\begin{bmatrix}b_1\\ b_2\end{bmatrix},U=\begin{bmatrix}u_1\\ u_2\end{bmatrix},V=\begin{bmatrix}v_1\\ v_2\end{bmatrix}$

The parametric equations of the line segment AB and UV are:

$a\left(t\right)=A+t\left(B-A\right)\text{ where }t\in[0,1]$

$b\left(s\right)=U+s\left(V-U\right)\text{ where }s\in[0,1]$

t and s must be between 0 and 1 (inclusive) because these equations are basically starting at one point and then drawing a vector to the other point. So, if t = 1, then we get B, and if t=0, we get A. Anything else in between is on the line segment between A and B.

The solution, thus, for these two line segments is a point P that is shared by both equations, meaning there is a t and s where

$P=a\left(t\right)\text{  and } P=b(s)$

If s and t are both 0, 1 (meaning that these P lies on the line segments of both AB and UV and not outside), then P is a solution. If not, AB and UV do not intersect.

We solve this by setting the two equations equal to each other.

$a\left(t\right)=b\left(s\right)$

$A+t\left(B-A\right)=U+s\left(V-U\right)$

$t\left(B-A\right)-s\left(V-U\right)=U-A$

$t\left(B-A\right)+s\left(U-V\right)=U-A$

Giving us

$t\begin{bmatrix}b_1-a_1\\ b_2-a_2\end{bmatrix}+s\begin{bmatrix}u_1-v_1\\ u_2-v_2\end{bmatrix}=\begin{bmatrix}u_1-a_1\\ u_2-a_2\end{bmatrix}$

Which can be written in matrix form of

$\begin{bmatrix}b_1-a_1 & u_1-v_1\\ b_2-a_2 & u_2-v_2\end{bmatrix}\begin{bmatrix}t\\ s\end{bmatrix}=\begin{bmatrix}u_1-a_1\\ u_2-a_2\end{bmatrix}$

Giving us Ax = b.

If b is the zero vector, the t = s = 0, meaning that 1) we have a solution. Substitute t and s into the equations for P above and we get the intersection.

We also can determine if there is a unique solution by determining if A is invertible. Thus, determining if det(A) ≠ 0.

If the determinant is not 0, then we can solve the equation with

$x=A^{-1}b \text{ where } x=\begin{bmatrix}t\\s\end{bmatrix}$

If both t and s are within \[0, 1\], then the lines intersect. Use the equations for P to compute.

An example. Let's say a rectangle segment consists of A = (1, 0) and B = (1, 1), with a raycast moving from U = (0,0) to V = (2, 1)

$\begin{bmatrix}1-1 & 0-2\\ 1-0 & 0-1\end{bmatrix}\begin{bmatrix}t\\ s\end{bmatrix}=\begin{bmatrix}0-1\\ 0-0\end{bmatrix}$

$\begin{bmatrix}0 & -2\\ 1 & -1\end{bmatrix}\begin{bmatrix}t\\ s\end{bmatrix}=\begin{bmatrix}-1\\ 0\end{bmatrix}$

Check if A is invertible. In this case, det(A) = 2.

$A^{-1}=\begin{bmatrix}-\frac12 & 1\\ -\frac12 & 0\end{bmatrix}$

Now, solve.

$\begin{bmatrix}t\\ s\end{bmatrix}=\begin{bmatrix}-\frac12 & 1\\ -\frac12 & 0\end{bmatrix}\begin{bmatrix}-1\\ 0\end{bmatrix}$

$\begin{bmatrix}t\\ s\end{bmatrix}=\begin{bmatrix}\frac12\\ \frac12\end{bmatrix}$

Perfect! t and s are both within \[0, 1\]. Now we can plug them into the equations.

$P=\begin{bmatrix}x\\ y\end{bmatrix}=A+t\left(B-A\right)=\begin{bmatrix}1\\ 0\end{bmatrix}+\left(\frac12\right)\begin{bmatrix}0\\ 1\end{bmatrix}=\begin{bmatrix}1\\ \frac12\end{bmatrix}$

$P=\begin{bmatrix}x\\ y\end{bmatrix}=U+s\left(V-U\right)=\begin{bmatrix}0\\ 0\end{bmatrix}+\left(\frac12\right)\begin{bmatrix}2\\ 1\end{bmatrix}=\begin{bmatrix}1\\ \frac12\end{bmatrix}$

The point of intersection, thus, is P = (1, ½).

If we have multiple hits, we can determine which one is closer by taking the norm of each solution vector. The smallest one, or the smallest vector, would be the point closes to the agent.
