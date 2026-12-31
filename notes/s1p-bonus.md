# Session 1 bonus: Equal sums of powers

Workshop 2, page 14, asks for the possible values of $x+y$ when $x+y=x^3+y^3=x^5+y^5$. Take $x,y$ to be real.

## Solution

Put $s=x+y$ and $p=xy$. The power sums are $x^3+y^3=s^3-3ps$ and $x^5+y^5=s^5-5ps^3+5p^2s$. If $s=0$, then $y=-x$ and the equalities hold.

If $s\ne0$, divide the cubic equality by $s$. It gives $p=(s^2-1)/3$. Divide the fifth-power equality by $s$ too and substitute this product:

$$
s^4-5ps^2+5p^2-1=-\frac{(s^2-1)(s^2-4)}{9}=0.
$$

Thus $s$ is one of $-2,-1,0,1,2$. Each value occurs: take $(x,y)$ to be $(-1,-1)$, $(-1,0)$, $(0,0)$, $(1,0)$, or $(1,1)$, respectively.

Run `python s1p-bonus.py` to factor the constraint and list the possible sums.
