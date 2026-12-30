# Session 6 traffic rate

The bonus problem models vehicles per minute as a function of hours since midnight. The first segment is $10+5t-t^2/2$, the middle segment is $a+bt$, and the last segment is $90-3t$. The joins are at $t=8$ and $t=16$.

1. The first segment approaches $18$ at $t=8$. The last segment starts at $42$ at $t=16$. The middle line must satisfy $a+8b=18$ and $a+16b=42$. Subtraction gives $b=3$, then $a=-6$. Each segment is continuous between joins, so matching these two values gives continuity on the day.
2. The rates at the joins are $18$ and $42$ vehicles per minute, respectively.
3. Continuity means the rate does not jump from one level to another. It does not require a constant rate or equal slopes at the joins.
4. The question's sensor fault jumps from $60$ to $80$ at noon. That is a $20$ vehicle-per-minute step, not a change predicted by the fitted curve, which gives $R(12)=30$. A persistent fault can bias the estimated traffic total. A single bad point does not change the integral of the continuous-time rate, but it can affect a total estimated from discrete samples.

Run `python s6p-bonus.py` to check the values.
