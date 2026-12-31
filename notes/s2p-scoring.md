# Session 2 bonus: Additivity on natural numbers

Workshop 2, page 15, gives the original statement. Find all functions $f:\mathbb{N}\to\mathbb{N}$ with $f(x+y)=f(x)+f(y)$ for all natural numbers $x,y$ and $f(1)=1$.

## Solution

The value at $1$ starts an induction. If $f(n)=n$, then $f(n+1)=f(n)+f(1)=n+1$. Thus $f(n)=n$ for every positive integer. If the convention includes $0$ in $\mathbb N$, then $f(1+0)=f(1)+f(0)$ also forces $f(0)=0$.

The identity function maps the natural numbers to themselves, is additive, and sends $1$ to $1$. It is the only solution. Run `python s2p-bonus.py` for the induction step and an example.
