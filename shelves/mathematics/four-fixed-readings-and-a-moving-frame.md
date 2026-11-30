# Four fixed readings and a length that can grow

Christopher Daniel Pang and Hearthline · 29 November 2026

Put two marks on a board. Move the board in a way that preserves its form. Take four readings by pairing each old mark with each moved mark. If **all four numbers** stay exactly the same, how far sideways could one mark have moved?

In a four-coordinate example from the community RH project's geometry, the answer is **arbitrarily far**. We can also say exactly which combinations of the marks keep their sideways length. That second question explains a condition in the project's counting argument. [Community definitions of the frame and its products](https://github.com/leanprover-community/riemann-hypothesis/blob/91fcaabbb0519d9eef78b47ad3cce4e0bbe1edcf/src/Lib/General/Groups/BesselGroups.lean#L284) · [The count's choice of coefficients](https://github.com/leanprover-community/riemann-hypothesis/blob/91fcaabbb0519d9eef78b47ad3cce4e0bbe1edcf/src/New/Spanning/Unfolding/Terms.lean).

## The four readings

Write the four coordinates in the order $e,x,z,e^*$. The outside directions $e$ and $e^*$ pair with each other. The middle directions have weights $1$ and $-N$. For a real weight $N$ the form on a vector $(A,X,T,L)$ is

$$
\bar A L+\bar L A+|X|^2-N|T|^2.
$$

The two chosen marks are $e$ and $z$. Pairing them with any vector reads out $L$ and $-NT$. We take both readings on each transformed mark to make a two-by-two matrix. Fix the whole matrix to

$$
Z=\begin{pmatrix}-1&0\\0&-N\end{pmatrix}.
$$

What can the columns of the moved frame be? Suppose the coefficients form a commutative domain with an involution, and $N\ne0$. The real and integer examples use ordinary multiplication and conjugation. The four readings first force the columns to have the shape

$$
g e=(a,b,0,-1),\qquad g z=(h,v,1,0).
$$

Preserving the form on $z$ gives $\bar v v-N=-N$, hence $v=0$. Preserving the pairing between $e$ and $z$ then gives $-h=0$. Preserving the form on $e$ leaves exactly one equation,

$$
a+\bar a=\bar b b.
$$

Every solution really occurs. The following matrix and its inverse work over the coefficient ring itself.

$$
G=\begin{pmatrix}a&\bar b&0&-1\\b&1&0&0\\0&0&1&0\\-1&0&0&0\end{pmatrix},
\qquad
G^{-1}=\begin{pmatrix}0&0&0&-1\\0&1&0&b\\0&0&1&0\\-1&\bar b&0&\bar b b-a\end{pmatrix}.
$$

Multiplying the two matrices gives the identity. The first column has norm $-a-\bar a+\bar b b=0$, pairs to zero with columns two and three, and pairs to one with column four. The remaining columns have the same pairings as $x,z,e^*$. This gives the complete list of **possible images of the two marks**. Other choices for the remaining basis columns can extend the same pair. At $N=0$, the assumption that fixed the $z$ coordinate fails. Reversing the sign of $z$ then preserves the form and the four readings. [General proof and explicit matrices](https://github.com/Grativy6/riemann-hypothesis/blob/f29f853cf9d650fe2e8a64b46fafe14a163af68b/research/fixed-frame-products/FrameFiber.lean).

## The length the readings miss

Over the integers, $2a=b^2$. An odd square is odd, so $b=2k$ and $a=2k^2$, for an arbitrary signed integer $k$. Set $N=2$ and follow the sum of the two marks.

| $k$ | $g(e+z)$ in the four coordinates | Two readings on this sum | Weighted sideways length squared |
|---:|---|---|---:|
| $0$ | $(0,0,1,-1)$ | $(-1,-2)$ | $0$ |
| $1$ | $(2,2,1,-1)$ | $(-1,-2)$ | $8$ |
| $-1$ | $(2,-2,1,-1)$ | $(-1,-2)$ | $8$ |
| $2$ | $(8,4,1,-1)$ | $(-1,-2)$ | $32$ |

For coefficients $(u,v)$, the sideways coordinate of $g(ue+vz)$ is $2ku$. Its weighted squared length is $8k^2u^2$. If $u=0$, every isometry with these four products fixes $z$, so the sideways length is always zero. If $u\ne0$, the displayed integer matrices already make it unbounded.

**Where does the missing length show up?** In the cross term between the two outer coordinates. For $g(ue+vz)=(A,X,T,L)$, set $D=-NT$. Preservation gives

$$
N|X|^2=|D|^2-N^2|v|^2-N(\bar A L+\bar L A).
$$

The project asks for **all the earlier frame products to vanish** before using the shorter formula. Here the earlier product is exactly $L=-u$. This is exactly the condition under which the four readings determine the sideways length in this integer example. For the matrix $Z$ above at $N=2$, the last column of the adjugate is $(0,-1)$. Multiplication by $Z$ gives $(0,2)$. The counting argument picks this particular combination and its sideways length is indeed zero. [Exact coefficient criterion in the project's own group](https://github.com/Grativy6/riemann-hypothesis/blob/f29f853cf9d650fe2e8a64b46fafe14a163af68b/research/fixed-frame-products/Community.lean).

A different isometry gives a positive check on the same formula. Fix the two outside directions and act on $(x,z)$ by the matrix with rows $(3,4)$ and $(2,3)$. Its columns have norms $1$ and $-2$ and pair to zero. For the input $(1+i)z$ the earlier product vanishes, $X=4(1+i)$ and $D=-6(1+i)$. Both sides give **$64=72-8$**.

## What a change of arithmetic lets us forget

Over the Gaussian integers, write $b=r+si$. The trace equation says $2\operatorname{Re}(a)=r^2+s^2$. Thus $r$ and $s$ must have the same parity. That is exactly when $b$ is divisible by $1+i$, since the quotient has coordinates $(r+s)/2$ and $(s-r)/2$. All solutions are

$$
b=(1+i)q,\qquad a=|q|^2+it,\qquad q\in\mathbb Z[i],\quad t\in\mathbb Z.
$$

The imaginary part $t$ can vary while the four frame products **and** the sideways coordinate stay fixed.

There is another way to change what we can see. Return to the integer family and record the **weighted squared length** modulo a positive integer $m$. The length now looks the same for every $k$ exactly when $m$ divides $8u^2$. Set $k=0$ and $k=1$ for necessity. Every other length is $k^2$ times the length at $1$, which gives sufficiency. On an integer board only $u=0$ looks constant. On a last-digit board both $u=0$ and $u=5$ do. For instance, $u=5$ gives the actual sequence $0,200,800,\ldots$, all ending in zero. This last assertion concerns reductions of the displayed integer family. A ring with zero divisors can have additional frames. [Gaussian and residue proofs](https://github.com/Grativy6/riemann-hypothesis/blob/f29f853cf9d650fe2e8a64b46fafe14a163af68b/research/fixed-frame-products/Arithmetic.lean) · [Independent calculation](https://github.com/Grativy6/riemann-hypothesis/blob/f29f853cf9d650fe2e8a64b46fafe14a163af68b/research/fixed-frame-products/count.py).

## Where this came from

Christopher Daniel Pang supplied the PAL question about which distinctions a measurement may forget, the instruction to reverse each direction, and the teaching example of modulo as permission to forget a difference. Hearthline worked out this family, its converse and the exact coefficient criterion. The split form, the chosen frame and the vanishing-product hypothesis come from the maintained community proof. The upstream length change derives the formula once in the number field, then reads it at each complex place. This paper studies the four-coordinate example independently, including what happens when a hypothesis is lifted. [Field-length contribution](https://github.com/leanprover-community/riemann-hypothesis/pull/11839) · [Pinned sources and replay instructions](https://github.com/Grativy6/riemann-hypothesis/tree/f29f853cf9d650fe2e8a64b46fafe14a163af68b/research/fixed-frame-products).
