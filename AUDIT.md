# Checks on the proof

The manuscript is the proof. The script checks 18 arithmetic steps in the equal-weight example. These notes cover the analytic issues that the script does not decide.

## 1. The maps belong to the required class

Both parameters satisfy $|a|^2=|b|^2=57/64$. Consequently $1-az$ and $1-bz$ remain in the open right half-plane even on the closed disk. Their powers use logarithms vanishing at $0$. At $z=1$, the reciprocal factors are $u,v$, with arguments $\pi/3,-\pi/3$. Thus the argument of $F'(1)$ is $\pi/2$ and $7u+v=8$ gives $F''(1)=0$.

The standard characterization of convex univalent maps used here is $\operatorname{Re}(1+zf''/f')>0$ with $f'$ nonvanishing. One way to see sufficiency is to trace $f(re^{it})$ for each $r<1$. The tangent angle has positive derivative and total change $2\pi$, as $f'$ has no zeros. The curve is strictly convex and simple. The argument principle gives injectivity on that disk. Exhaustion gives a univalent map onto a convex domain.

For $P=F''/F'$, the convexity expression $1+zP$ is a convex combination of two right half-plane kernels. For $|c|<19/20$ and $|z|\le 1$,

$$
\operatorname{Re}\frac{1+cz}{1-cz}
=\frac{1-|cz|^2}{|1-cz|^2}
\ge\frac{1-|cz|}{1+|cz|}>\frac1{40}.
$$

Logarithmic differentiation gives $|P|<40$ and $|P'|<800$. The normalization survives the perturbation because $h(0)=h'(0)=0$.

## 2. The oscillation is small in two derivatives

For $x=1-z$, the principal logarithm has imaginary part between $-\pi/2$ and $\pi/2$. In this strip the moduli of sine and cosine are bounded by $\cosh(\pi/2)<3$. With $q=x^{5/2}\sin(\log x)$,

$$
q'=x^{3/2}\left(\tfrac52\sin(\log x)+\cos(\log x)\right),\quad
q''=x^{1/2}\left(\tfrac{11}4\sin(\log x)+4\cos(\log x)\right).
$$

All three functions vanish continuously at $x=0$ from the disk. The product $h=z^2q(1-z)$ has $|h'|,|h''|<200$. Thus $f=F+10^{-7}h$ has $|f'|>1/8$ and

$$
\left|\frac{f''}{f'}-P\right|
  =10^{-7}\left|\frac{h''-Ph'}{f'}\right|
  <0.00657<1/40.
$$

Reflection $f^*(z)=\overline{f(\bar z)}$ is holomorphic and has the same convexity margin.

## 3. One level set contains infinitely many distinct points

Use Taylor's formula on the analytic part $F$ alone. The bound $|F'''|\le400(40^2+800)$ follows from $F'''=F'(P'+P^2)$. The real part of the Taylor remainder has modulus at most $160000x^3$. For every $j\ge24$,

$$
\sqrt{x_j}<e^{-36}<(2/5)^{36}<10^{-7}/640000 .
$$

Hence $\epsilon(1-x_j)^2x_j^{5/2}$ strictly exceeds the error. The sign alternates at consecutive sample points. The intermediate value theorem applies to the real part because the average equals that real part throughout the radius. The open intervals are disjoint and accumulate only at the boundary. The average has derivative $1$ at $0$, so it cannot be constant.

## 4. Positive unequal weights

For $m>1$ the parameter interval $(\pi/(2m),\pi/2)$ is nonempty. The derivative magnitude $M$ is continuous and tends to infinity at the upper end because $t$ tends to $(1+1/m)/2<1$. Taking a sufficiently large $C$ puts both $C/\lambda$ and $C/(1-\lambda)$ in its range. Monotonicity is unnecessary.

After choosing the two parameters, the strict margins are positive on the compact closed disk. The perturbation can depend on the chosen parameters. On $|w|\le1/4$, $x=e^{-j\pi+w}$ has positive real part and $|x|<2\cos(\arg x)$ for all sufficiently large $j$. Thus $1-x$ lies strictly inside the disk. The images for successive $j$ are disjoint even in $|x|$. The normalized error is uniformly $O(e^{-j\pi/2})$. The modulus of $\sin w$ has a positive minimum on $|w|=1/4$, so Rouché gives one zero for each large $j$.

At the endpoint, the strict derivative argument bound is pointwise for every interior $z$. It suffices to integrate the derivative on the segment joining any two points in the disk. No estimate uniform up to the boundary is required.
