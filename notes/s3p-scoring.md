# Session 3 bonus: An additive and multiplicative function

Workshop 2, page 16, asks for all $f:\mathbb R\to\mathbb R$ satisfying
$$
f(xy)=f(x)f(y)-f(x+y)+1,\qquad f(1)=2
$$
for all real $x,y$.

## Solution

Setting $y=1$ gives $f(x+1)=f(x)+1$. In particular $f(0)=1$. Write $g(x)=f(x)-1$. Then $g(0)=0$, $g(1)=1$, $g(x+1)=g(x)+1$, and the equation becomes
$$
g(xy)+g(x+y)=g(x)g(y)+g(x)+g(y).
$$

Use $x+1$ in place of $x$ and subtract the original equation. The translation rule gives
$$
g(xy+y)-g(xy)+1=g(y)+1,
$$
so $g(xy+y)=g(xy)+g(y)$. For any real $u$ and nonzero $v$, take $x=u/v$ and $y=v$ to get $g(u+v)=g(u)+g(v)$. This also holds for $v=0$ since $g(0)=0$. Substituting additivity back gives $g(xy)=g(x)g(y)$.

For $t>0$, $g(t)=g(\sqrt t)^2\geq0$. In fact $g(t)g(1/t)=g(1)=1$, so $g(t)>0$. Additivity now makes $g$ strictly increasing. Additivity and $g(1)=1$ fix every integer and rational. Rational numbers approach each real number from both sides, so monotonicity forces $g(x)=x$ for every real $x$.

Therefore $f(x)=x+1$. It sends $1$ to $2$, and $(x+1)(y+1)-(x+y+1)+1=xy+1$, as required. Run `python s3p-bonus.py` for the symbolic check.
