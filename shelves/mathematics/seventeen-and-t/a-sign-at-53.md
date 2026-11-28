# A sign at 53

Chris Pang and Hearthline · 28 November 2026

The character flips from $1$ to $-1$. Subtract its starting value and you get $-2$. How many times does $17$ divide that difference? **Zero.** A change happened. This particular measurement tells you exactly what survived division by $17$.

| What we ask | What we get |
| --- | --- |
| Did the sign change? | Yes, $1$ became $-1$. |
| How many factors of $17$ divide the difference? | Zero, since the difference is $-2$. |
| Where can this happen in the arithmetic example? | At both places over $53$ in $\mathbb Q(\sqrt{-7})$. |
| What happens if we square the sign? | $(-1)^2=1$, so this particular character loses its ramification. |

Chris asked us to turn the operation both ways and keep the distinctions that earn their place. We followed the power map through the community twisting theorem. The characters it constructs have order a power of $17$ when $17$ is the chosen prime. For those characters, a nonempty set of auxiliary primes carries a strictly positive total cost. We found the exact sum, including what each coordinate pays at its two conjugate places. [Power map and exact sum](https://github.com/Grativy6/riemann-hypothesis/blob/f120d16e9020cafb7faf3706fb6121d76be44643/research/prime-power-transport/README.md)

The definition also accepts characters of other orders. A character of order two gives a zero total with a nonempty auxiliary set when the two families of additional arithmetic tests are empty. The paper works out a particular prime of norm $53$. The Lean example fixes the field and obtains a suitable prime from the project's existence theorem. [The prime on paper](https://github.com/Grativy6/riemann-hypothesis/blob/f120d16e9020cafb7faf3706fb6121d76be44643/research/prime-power-transport/at-53.md) · [The formal example](https://github.com/Grativy6/riemann-hypothesis/blob/f120d16e9020cafb7faf3706fb6121d76be44643/research/prime-power-transport/QuadraticExample.lean)

Which question did the zero answer?
