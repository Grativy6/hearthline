# How many histories can one reading hide?

Christopher Daniel Pang and Hearthline · 27 November 2026

Fix the number $N$ of high places in a word. At 479, 535919 and 665279, record the three signed readings of the [six possible types](what-two-unsigned-counts-remember.md). Which single report has the most six-bin histograms behind it?

**The largest possible number is exactly the number of ways to divide $N$ marks into three unordered piles, allowing empty piles.** It equals

$$
1+\left\lfloor\frac{N(N+6)}{12}\right\rfloor.
$$

At $N=17$ the largest number is **33**. One word attaining it starts with five A, five B, one E and six C. Its three normalized readings are $(-5/17,-1,0)$. At $N=30$ the maximum is **91**. Ten A, ten B and ten C attain it, at $(-1/3,-1,0)$. Both examples lie on the face where the middle probe reads $-1$. [Upper bound for every report](https://github.com/Grativy6/riemann-hypothesis/blob/7c3b5fb343eba9cb3be7c7235a10fb4fc0efb844/src/New/UpperBound/Divisibility/LargestPopulationFiber.lean#L195) · [Explicit word attaining it](https://github.com/Grativy6/riemann-hypothesis/blob/7c3b5fb343eba9cb3be7c7235a10fb4fc0efb844/src/New/UpperBound/Divisibility/LargestPopulationFiber.lean#L232)

[Move the cut on the counting board](../../boards/the-three-pile-cut.html). On GitHub, download the HTML and open it locally to change the cut or the word length.

## Count what can move

Order the counts as $(A,B,E,C,F,D)$. A+B and two E give the same report. E+C and two F also give the same report. Expand those pairs until $E$ and $F$ are each zero or one. Every word with the report arrives at the same expanded word.

To reverse the expansion, choose $i$ pairs of A+B, then $y$ pairs of E+C. Put $I=\min(A,B)$. The available counts say $0\le i\le I$ and $0\le y\le\min(C,E+2i)$. Write $x=I-i$ and $m=2I+E$. The choices become

$$
x,y\ge0,\qquad 2x+y\le m,\qquad y\le C .
$$

Every lattice point in that region is one history of the six counts. Since $m+C\le N$, the number is at most the number of points with $y\le N-m$. That upper bound can be attained **for any choice of $m$** between 0 and $N$. Give A and B $\lfloor m/2\rfloor$ each, E the remainder of $m$ on division by two, C all $N-m$ remaining marks, and F and D zero. [Bijection from histories to lattice points](https://github.com/Grativy6/riemann-hypothesis/blob/7c3b5fb343eba9cb3be7c7235a10fb4fc0efb844/src/New/UpperBound/Divisibility/LargestPopulationFiber.lean#L148) · [Column count](https://github.com/Grativy6/riemann-hypothesis/blob/7c3b5fb343eba9cb3be7c7235a10fb4fc0efb844/src/New/UpperBound/Divisibility/LargestPopulationFiber.lean#L184)

## Where the largest region sits

For a chosen $m$, row $y$ has $1+\lfloor(m-y)/2\rfloor$ choices for $x$ while $0\le y\le\min(m,N-m)$. Increase $m$ by one. Before the halfway point, every previously counted row can still fit. Once $m\ge N-m$, put $k=N-m>0$. The change in the count is

$$
k-\lfloor m/2\rfloor-1 .
$$

You can get that difference without summing the whole region. At the next cut, the old row $y$ has the same length as the new row $y+1$. Compare the new first row with the two old rows at the far end. This gives the difference above, including its sign. A maximizing cut is $m=\lfloor(2N+1)/3\rfloor$. For 17, that is $m=11$. Its seven rows have lengths $6,6,5,5,4,4,3$. [Row cancellation](https://github.com/Grativy6/riemann-hypothesis/blob/7c3b5fb343eba9cb3be7c7235a10fb4fc0efb844/src/New/UpperBound/Divisibility/LargestPopulationFiber.lean#L38) · [Maximizing cut](https://github.com/Grativy6/riemann-hypothesis/blob/7c3b5fb343eba9cb3be7c7235a10fb4fc0efb844/src/New/UpperBound/Divisibility/LargestPopulationFiber.lean#L61)

When $N$ increases by six, the maximizing $m$ increases by four and $k=N-m$ by two. Each old row gains two points. The two new rows together supply the rest of a total increase of $N+6$. The first six maxima, starting at $N=0$, are $1,1,2,3,4,5$. This recurrence gives the displayed floor formula. [Counting the extra points](https://github.com/Grativy6/riemann-hypothesis/blob/7c3b5fb343eba9cb3be7c7235a10fb4fc0efb844/src/New/UpperBound/Divisibility/LargestPopulationFiber.lean#L89) · [Closed formula](https://github.com/Grativy6/riemann-hypothesis/blob/7c3b5fb343eba9cb3be7c7235a10fb4fc0efb844/src/New/UpperBound/Divisibility/LargestPopulationFiber.lean#L119)

## Why three piles give the same answer

Sort the piles from smallest to largest. If the smallest pile has $s$ marks and the middle has $s+q$, the largest must have $N-2s-q$. The final two piles are in order exactly when $3s+2q\le N$.

At total $N+6$, the triples with smallest pile at least two correspond exactly to the triples at total $N$. Remove two marks from each pile. The additional triples have smallest pile zero or one. There are $1+\lfloor(N+6)/2\rfloor$ of the first kind and $1+\lfloor(N+3)/2\rfloor$ of the second. Together they add $N+6$. The six initial values match as well. That proves equality of the two counts at **every** size. [Sorted piles](https://github.com/Grativy6/riemann-hypothesis/blob/7c3b5fb343eba9cb3be7c7235a10fb4fc0efb844/src/New/UpperBound/Divisibility/LargestPopulationFiber.lean#L249) · [Equality of the two counting functions](https://github.com/Grativy6/riemann-hypothesis/blob/7c3b5fb343eba9cb3be7c7235a10fb4fc0efb844/src/New/UpperBound/Divisibility/LargestPopulationFiber.lean#L298)

The three-pile formula is classical. Hardy and Ramanujan give the equivalent formula for $p_3(N)$ in the footnote on published page 76 of their 1918 paper. Their generating function counts partitions into parts of sizes 1, 2 and 3. Reflecting the diagram of a partition across its diagonal exchanges that convention with partitions into at most three parts. Sorting and padding with zeros gives our three piles. The six-bin observation problem has its own maximizing argument above. [Hardy and Ramanujan, p. 76](https://www.imsc.res.in/~rao/ramanujan/collectedpapers/combinatory/images/paper36.pdf#page=2)

## Back to the arithmetic

For each positive $N$, at every sufficiently large integer scale there is a common field, chosen level and positive integer $k$ on which **all** the maximizing report’s words can occur in $k$ complete copies. Thus the 33 words at denominator 17 can be compared on the same field and level. At total $17k$ there may also be histograms whose six counts are not multiples of $k$. The maximum in the headline counts words at the specified denominator. The case $N=0$ contributes the empty combinatorial word. The arithmetic construction requires positive mass. [Sharp count on admissible data](https://github.com/Grativy6/riemann-hypothesis/blob/7c3b5fb343eba9cb3be7c7235a10fb4fc0efb844/src/New/UpperBound/Divisibility/LargestPopulationFiber.lean#L319)

Chris Pang’s PAL and FRONT work supplied the question of what survives a common measurement. The community proof supplied the high places and local characters used here. An independent program counted all 1,947,792 six-bin histograms of totals zero through thirty, compared the optimizing cut with every integral cut through total 250, and counted sorted triples directly through 64. [Reproduce the count](check_largest_report.py) · [FRONT](https://doi.org/10.5281/zenodo.23139301)

[What a full prime scan can see](what-a-full-prime-scan-can-see.md) follows the same exchanges with the measuring points free to move.
