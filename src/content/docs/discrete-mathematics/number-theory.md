---
title: Number Theory
description: Divisibility and the division algorithm, primes and factorisation, gcd and the Euclidean algorithm, Bézout's identity, modular arithmetic and inverses, Fermat's little theorem, the Chinese remainder theorem, and RSA.
sidebar:
  label: "9. Number theory"
  order: 9
lesson:
  module: Number theory
  prerequisites:
    - label: Proof techniques
      link: /discrete-mathematics/proof-techniques/
  outcomes:
    - Compute a gcd with the Euclidean algorithm and express it as a linear combination
    - Do arithmetic modulo n and find modular inverses
    - Solve a system of congruences with the Chinese remainder theorem
    - Walk through a small RSA example
  keyIdea: Integers can be studied by their **remainders**. The **Euclidean algorithm** finds gcds quickly, a number has an inverse modulo $n$ exactly when it shares no factor with $n$, and these facts are the whole basis of RSA encryption.
---

## 1. Divisibility

$a$ **divides** $b$, written $a \mid b$, if $b = ak$ for some integer $k$. For example, $3 \mid 12$ but $5 \nmid 12$.

- If $a \mid b$ and $a \mid c$, then $a \mid (mb + nc)$ for any integers $m, n$.
- If $a \mid b$ and $b \mid c$, then $a \mid c$.

**Division algorithm.** For any integer $a$ and positive integer $d$, there are unique integers $q$ (quotient) and $r$ (remainder) with

$$
a = dq + r, \qquad 0 \le r < d
$$

We write $q = a \operatorname{div} d$ and $r = a \bmod d$. Note $-11 \bmod 3 = 1$, since $-11 = 3(-4) + 1$.

<figure class="diagram"><svg style="--dg-min:460px;max-width:min(100%,717px)" class="dg" viewBox="0 0 640 125" role="img" aria-labelledby="dm-div-t"><title id="dm-div-t">Number line of multiples of 3: 11 is 2 past 9, and -11 is 1 past -12.</title><defs><marker id="ah-dm-div" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head" d="M0,0 L10,5 L0,10 z"/></marker><marker id="ah-dm-div-a" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head-a" d="M0,0 L10,5 L0,10 z"/></marker><marker id="ah-dm-div-b" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head-b" d="M0,0 L10,5 L0,10 z"/></marker></defs><line class="dg-line" x1="5" y1="70" x2="635" y2="70"/><line class="dg-line" x1="25" y1="66" x2="25" y2="74"/><line class="dg-line" x1="48.6" y1="60" x2="48.6" y2="80"/><line class="dg-line" x1="72.2" y1="66" x2="72.2" y2="74"/><line class="dg-line" x1="95.8" y1="66" x2="95.8" y2="74"/><line class="dg-line" x1="119.4" y1="60" x2="119.4" y2="80"/><line class="dg-line" x1="143" y1="66" x2="143" y2="74"/><line class="dg-line" x1="166.6" y1="66" x2="166.6" y2="74"/><line class="dg-line" x1="190.2" y1="60" x2="190.2" y2="80"/><line class="dg-line" x1="213.8" y1="66" x2="213.8" y2="74"/><line class="dg-line" x1="237.4" y1="66" x2="237.4" y2="74"/><line class="dg-line" x1="261" y1="60" x2="261" y2="80"/><line class="dg-line" x1="284.6" y1="66" x2="284.6" y2="74"/><line class="dg-line" x1="308.2" y1="66" x2="308.2" y2="74"/><line class="dg-line" x1="331.8" y1="60" x2="331.8" y2="80"/><line class="dg-line" x1="355.4" y1="66" x2="355.4" y2="74"/><line class="dg-line" x1="379" y1="66" x2="379" y2="74"/><line class="dg-line" x1="402.6" y1="60" x2="402.6" y2="80"/><line class="dg-line" x1="426.2" y1="66" x2="426.2" y2="74"/><line class="dg-line" x1="449.8" y1="66" x2="449.8" y2="74"/><line class="dg-line" x1="473.4" y1="60" x2="473.4" y2="80"/><line class="dg-line" x1="497" y1="66" x2="497" y2="74"/><line class="dg-line" x1="520.6" y1="66" x2="520.6" y2="74"/><line class="dg-line" x1="544.2" y1="60" x2="544.2" y2="80"/><line class="dg-line" x1="567.8" y1="66" x2="567.8" y2="74"/><line class="dg-line" x1="591.4" y1="66" x2="591.4" y2="74"/><line class="dg-line" x1="615" y1="60" x2="615" y2="80"/><path class="dg-line-b" d="M48.6,60 Q60.4,34 72.2,62" marker-end="url(#ah-dm-div-b)"/><path class="dg-line-b" d="M544.2,60 Q567.8,34 591.4,62" marker-end="url(#ah-dm-div-b)"/><text class="dg-t-strong" x="48.6" y="95" text-anchor="middle">−12</text><text class="dg-t-muted" x="119.4" y="95" text-anchor="middle">−9</text><text class="dg-t-muted" x="190.2" y="95" text-anchor="middle">−6</text><text class="dg-t-muted" x="261" y="95" text-anchor="middle">−3</text><text class="dg-t-muted" x="331.8" y="95" text-anchor="middle">0</text><text class="dg-t-muted" x="402.6" y="95" text-anchor="middle">3</text><text class="dg-t-muted" x="473.4" y="95" text-anchor="middle">6</text><text class="dg-t-strong" x="544.2" y="95" text-anchor="middle">9</text><text class="dg-t-muted" x="615" y="95" text-anchor="middle">12</text><circle class="dg-head-b" cx="72.2" cy="70" r="5.5"/><text class="dg-t-b" x="60.4" y="30" text-anchor="middle">r = 1</text><text class="dg-t-b" x="76.2" y="115" text-anchor="middle">−11</text><circle class="dg-head-b" cx="591.4" cy="70" r="5.5"/><text class="dg-t-b" x="567.8" y="30" text-anchor="middle">r = 2</text><text class="dg-t-b" x="591.4" y="115" text-anchor="middle">11</text></svg><figcaption>Dividing by 3: go to the multiple of 3 at or just below the number, then count up. 11 = 3 · 3 + 2, and −11 = 3 · (−4) + 1, so the remainder is never negative.</figcaption></figure>

## 2. Primes

A **prime** is an integer $p > 1$ whose only positive divisors are 1 and $p$. Others greater than 1 are **composite**.

- **Fundamental theorem of arithmetic:** every integer $n > 1$ is a product of primes in exactly one way, apart from order. $360 = 2^3 \cdot 3^2 \cdot 5$.
- **Trial division:** if $n$ is composite, it has a prime factor $\le \sqrt n$. So to test 101, check 2, 3, 5, 7 only.
- There are infinitely many primes (proof in [Proof techniques](/discrete-mathematics/proof-techniques/#3-proof-by-contradiction)).
- The **sieve of Eratosthenes** lists all primes up to $n$ by crossing out multiples of each prime in turn.

<figure class="diagram"><svg style="--dg-min:460px;max-width:min(100%,627px)" class="dg" viewBox="0 0 560 215" role="img" aria-labelledby="dm-sieve-t"><title id="dm-sieve-t">Sieve of Eratosthenes up to 50 with the primes highlighted.</title><defs><marker id="ah-dm-sieve" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head" d="M0,0 L10,5 L0,10 z"/></marker><marker id="ah-dm-sieve-a" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head-a" d="M0,0 L10,5 L0,10 z"/></marker><marker id="ah-dm-sieve-b" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head-b" d="M0,0 L10,5 L0,10 z"/></marker></defs><rect class="dg-cell" x="15" y="10" width="49" height="35" rx="3"/><text x="39.5" y="27.5" text-anchor="middle">1</text><rect class="dg-cell-c" x="68" y="10" width="49" height="35" rx="3"/><text class="dg-t-c" x="92.5" y="27.5" text-anchor="middle">2</text><rect class="dg-cell-c" x="121" y="10" width="49" height="35" rx="3"/><text class="dg-t-c" x="145.5" y="27.5" text-anchor="middle">3</text><rect class="dg-cell-dim" x="174" y="10" width="49" height="35" rx="3"/><text x="198.5" y="27.5" text-anchor="middle">4</text><line class="dg-line" x1="182" y1="39" x2="215" y2="16"/><rect class="dg-cell-c" x="227" y="10" width="49" height="35" rx="3"/><text class="dg-t-c" x="251.5" y="27.5" text-anchor="middle">5</text><rect class="dg-cell-dim" x="280" y="10" width="49" height="35" rx="3"/><text x="304.5" y="27.5" text-anchor="middle">6</text><line class="dg-line" x1="288" y1="39" x2="321" y2="16"/><rect class="dg-cell-c" x="333" y="10" width="49" height="35" rx="3"/><text class="dg-t-c" x="357.5" y="27.5" text-anchor="middle">7</text><rect class="dg-cell-dim" x="386" y="10" width="49" height="35" rx="3"/><text x="410.5" y="27.5" text-anchor="middle">8</text><line class="dg-line" x1="394" y1="39" x2="427" y2="16"/><rect class="dg-cell-dim" x="439" y="10" width="49" height="35" rx="3"/><text x="463.5" y="27.5" text-anchor="middle">9</text><line class="dg-line" x1="447" y1="39" x2="480" y2="16"/><rect class="dg-cell-dim" x="492" y="10" width="49" height="35" rx="3"/><text x="516.5" y="27.5" text-anchor="middle">10</text><line class="dg-line" x1="500" y1="39" x2="533" y2="16"/><rect class="dg-cell-c" x="15" y="49" width="49" height="35" rx="3"/><text class="dg-t-c" x="39.5" y="66.5" text-anchor="middle">11</text><rect class="dg-cell-dim" x="68" y="49" width="49" height="35" rx="3"/><text x="92.5" y="66.5" text-anchor="middle">12</text><line class="dg-line" x1="76" y1="78" x2="109" y2="55"/><rect class="dg-cell-c" x="121" y="49" width="49" height="35" rx="3"/><text class="dg-t-c" x="145.5" y="66.5" text-anchor="middle">13</text><rect class="dg-cell-dim" x="174" y="49" width="49" height="35" rx="3"/><text x="198.5" y="66.5" text-anchor="middle">14</text><line class="dg-line" x1="182" y1="78" x2="215" y2="55"/><rect class="dg-cell-dim" x="227" y="49" width="49" height="35" rx="3"/><text x="251.5" y="66.5" text-anchor="middle">15</text><line class="dg-line" x1="235" y1="78" x2="268" y2="55"/><rect class="dg-cell-dim" x="280" y="49" width="49" height="35" rx="3"/><text x="304.5" y="66.5" text-anchor="middle">16</text><line class="dg-line" x1="288" y1="78" x2="321" y2="55"/><rect class="dg-cell-c" x="333" y="49" width="49" height="35" rx="3"/><text class="dg-t-c" x="357.5" y="66.5" text-anchor="middle">17</text><rect class="dg-cell-dim" x="386" y="49" width="49" height="35" rx="3"/><text x="410.5" y="66.5" text-anchor="middle">18</text><line class="dg-line" x1="394" y1="78" x2="427" y2="55"/><rect class="dg-cell-c" x="439" y="49" width="49" height="35" rx="3"/><text class="dg-t-c" x="463.5" y="66.5" text-anchor="middle">19</text><rect class="dg-cell-dim" x="492" y="49" width="49" height="35" rx="3"/><text x="516.5" y="66.5" text-anchor="middle">20</text><line class="dg-line" x1="500" y1="78" x2="533" y2="55"/><rect class="dg-cell-dim" x="15" y="88" width="49" height="35" rx="3"/><text x="39.5" y="105.5" text-anchor="middle">21</text><line class="dg-line" x1="23" y1="117" x2="56" y2="94"/><rect class="dg-cell-dim" x="68" y="88" width="49" height="35" rx="3"/><text x="92.5" y="105.5" text-anchor="middle">22</text><line class="dg-line" x1="76" y1="117" x2="109" y2="94"/><rect class="dg-cell-c" x="121" y="88" width="49" height="35" rx="3"/><text class="dg-t-c" x="145.5" y="105.5" text-anchor="middle">23</text><rect class="dg-cell-dim" x="174" y="88" width="49" height="35" rx="3"/><text x="198.5" y="105.5" text-anchor="middle">24</text><line class="dg-line" x1="182" y1="117" x2="215" y2="94"/><rect class="dg-cell-dim" x="227" y="88" width="49" height="35" rx="3"/><text x="251.5" y="105.5" text-anchor="middle">25</text><line class="dg-line" x1="235" y1="117" x2="268" y2="94"/><rect class="dg-cell-dim" x="280" y="88" width="49" height="35" rx="3"/><text x="304.5" y="105.5" text-anchor="middle">26</text><line class="dg-line" x1="288" y1="117" x2="321" y2="94"/><rect class="dg-cell-dim" x="333" y="88" width="49" height="35" rx="3"/><text x="357.5" y="105.5" text-anchor="middle">27</text><line class="dg-line" x1="341" y1="117" x2="374" y2="94"/><rect class="dg-cell-dim" x="386" y="88" width="49" height="35" rx="3"/><text x="410.5" y="105.5" text-anchor="middle">28</text><line class="dg-line" x1="394" y1="117" x2="427" y2="94"/><rect class="dg-cell-c" x="439" y="88" width="49" height="35" rx="3"/><text class="dg-t-c" x="463.5" y="105.5" text-anchor="middle">29</text><rect class="dg-cell-dim" x="492" y="88" width="49" height="35" rx="3"/><text x="516.5" y="105.5" text-anchor="middle">30</text><line class="dg-line" x1="500" y1="117" x2="533" y2="94"/><rect class="dg-cell-c" x="15" y="127" width="49" height="35" rx="3"/><text class="dg-t-c" x="39.5" y="144.5" text-anchor="middle">31</text><rect class="dg-cell-dim" x="68" y="127" width="49" height="35" rx="3"/><text x="92.5" y="144.5" text-anchor="middle">32</text><line class="dg-line" x1="76" y1="156" x2="109" y2="133"/><rect class="dg-cell-dim" x="121" y="127" width="49" height="35" rx="3"/><text x="145.5" y="144.5" text-anchor="middle">33</text><line class="dg-line" x1="129" y1="156" x2="162" y2="133"/><rect class="dg-cell-dim" x="174" y="127" width="49" height="35" rx="3"/><text x="198.5" y="144.5" text-anchor="middle">34</text><line class="dg-line" x1="182" y1="156" x2="215" y2="133"/><rect class="dg-cell-dim" x="227" y="127" width="49" height="35" rx="3"/><text x="251.5" y="144.5" text-anchor="middle">35</text><line class="dg-line" x1="235" y1="156" x2="268" y2="133"/><rect class="dg-cell-dim" x="280" y="127" width="49" height="35" rx="3"/><text x="304.5" y="144.5" text-anchor="middle">36</text><line class="dg-line" x1="288" y1="156" x2="321" y2="133"/><rect class="dg-cell-c" x="333" y="127" width="49" height="35" rx="3"/><text class="dg-t-c" x="357.5" y="144.5" text-anchor="middle">37</text><rect class="dg-cell-dim" x="386" y="127" width="49" height="35" rx="3"/><text x="410.5" y="144.5" text-anchor="middle">38</text><line class="dg-line" x1="394" y1="156" x2="427" y2="133"/><rect class="dg-cell-dim" x="439" y="127" width="49" height="35" rx="3"/><text x="463.5" y="144.5" text-anchor="middle">39</text><line class="dg-line" x1="447" y1="156" x2="480" y2="133"/><rect class="dg-cell-dim" x="492" y="127" width="49" height="35" rx="3"/><text x="516.5" y="144.5" text-anchor="middle">40</text><line class="dg-line" x1="500" y1="156" x2="533" y2="133"/><rect class="dg-cell-c" x="15" y="166" width="49" height="35" rx="3"/><text class="dg-t-c" x="39.5" y="183.5" text-anchor="middle">41</text><rect class="dg-cell-dim" x="68" y="166" width="49" height="35" rx="3"/><text x="92.5" y="183.5" text-anchor="middle">42</text><line class="dg-line" x1="76" y1="195" x2="109" y2="172"/><rect class="dg-cell-c" x="121" y="166" width="49" height="35" rx="3"/><text class="dg-t-c" x="145.5" y="183.5" text-anchor="middle">43</text><rect class="dg-cell-dim" x="174" y="166" width="49" height="35" rx="3"/><text x="198.5" y="183.5" text-anchor="middle">44</text><line class="dg-line" x1="182" y1="195" x2="215" y2="172"/><rect class="dg-cell-dim" x="227" y="166" width="49" height="35" rx="3"/><text x="251.5" y="183.5" text-anchor="middle">45</text><line class="dg-line" x1="235" y1="195" x2="268" y2="172"/><rect class="dg-cell-dim" x="280" y="166" width="49" height="35" rx="3"/><text x="304.5" y="183.5" text-anchor="middle">46</text><line class="dg-line" x1="288" y1="195" x2="321" y2="172"/><rect class="dg-cell-c" x="333" y="166" width="49" height="35" rx="3"/><text class="dg-t-c" x="357.5" y="183.5" text-anchor="middle">47</text><rect class="dg-cell-dim" x="386" y="166" width="49" height="35" rx="3"/><text x="410.5" y="183.5" text-anchor="middle">48</text><line class="dg-line" x1="394" y1="195" x2="427" y2="172"/><rect class="dg-cell-dim" x="439" y="166" width="49" height="35" rx="3"/><text x="463.5" y="183.5" text-anchor="middle">49</text><line class="dg-line" x1="447" y1="195" x2="480" y2="172"/><rect class="dg-cell-dim" x="492" y="166" width="49" height="35" rx="3"/><text x="516.5" y="183.5" text-anchor="middle">50</text><line class="dg-line" x1="500" y1="195" x2="533" y2="172"/></svg><ul class="dg-legend"><li><span class="dg-swatch c"></span>prime</li><li><span class="dg-swatch dim"></span>crossed out</li><li><span class="dg-swatch plain"></span>1 is not prime</li></ul><figcaption>Up to 50. Cross out multiples of 2, 3, 5 and 7, then stop, because the next prime, 11, is greater than √50 ≈ 7.07. The 15 numbers left are the primes.</figcaption></figure>

## 3. gcd and the Euclidean algorithm

$\gcd(a, b)$ is the largest integer dividing both; $\operatorname{lcm}(a, b)$ is the smallest positive integer both divide. From prime factorisations, take the minimum exponents for gcd and the maximum for lcm. Always

$$
\gcd(a, b) \cdot \operatorname{lcm}(a, b) = a \cdot b
$$

<figure class="diagram"><svg style="--dg-min:460px;max-width:min(100%,582px)" class="dg" viewBox="0 0 520 230" role="img" aria-labelledby="dm-gcdvenn-t"><title id="dm-gcdvenn-t">Prime factors of 252 and 198: common factors 2, 3, 3.</title><defs><marker id="ah-dm-gcdvenn" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head" d="M0,0 L10,5 L0,10 z"/></marker><marker id="ah-dm-gcdvenn-a" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head-a" d="M0,0 L10,5 L0,10 z"/></marker><marker id="ah-dm-gcdvenn-b" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head-b" d="M0,0 L10,5 L0,10 z"/></marker></defs><circle class="dg-cell" cx="200" cy="115" r="95"/><circle class="dg-cell" cx="320" cy="115" r="95"/><path class="dg-region-c" fill-rule="evenodd" d="M260.0,41.3 A95,95 0 0 1 260.0,188.7 A95,95 0 0 1 260.0,41.3 Z"/><circle class="dg-outline" cx="200" cy="115" r="95"/><circle class="dg-outline" cx="320" cy="115" r="95"/><text class="dg-t-strong" x="150" y="95" text-anchor="middle" style="font-size:18px">2</text><text class="dg-t-strong" x="150" y="135" text-anchor="middle" style="font-size:18px">7</text><text class="dg-t-strong" x="260" y="78" text-anchor="middle" style="font-size:18px">2</text><text class="dg-t-strong" x="260" y="115" text-anchor="middle" style="font-size:18px">3</text><text class="dg-t-strong" x="260" y="152" text-anchor="middle" style="font-size:18px">3</text><text class="dg-t-strong" x="370" y="115" text-anchor="middle" style="font-size:18px">11</text><text class="dg-t-a" x="60" y="40" text-anchor="middle" style="font-size:17px">252</text><text class="dg-t-a" x="460" y="40" text-anchor="middle" style="font-size:17px">198</text></svg><figcaption>252 = 2 · 2 · 3 · 3 · 7 and 198 = 2 · 3 · 3 · 11. The gcd multiplies the overlap: 2 · 3 · 3 = 18. The lcm multiplies everything shown once: 2 · 7 · 18 · 11 = 2772.</figcaption></figure>

$a$ and $b$ are **relatively prime** (coprime) if $\gcd(a, b) = 1$.

**The Euclidean algorithm** uses $\gcd(a, b) = \gcd(b, a \bmod b)$ and stops when the remainder is 0.

**Example:** $\gcd(252, 198)$.

$$
\begin{aligned}
252 &= 1 \cdot 198 + 54 \\
198 &= 3 \cdot 54 + 36 \\
54 &= 1 \cdot 36 + 18 \\
36 &= 2 \cdot 18 + 0
\end{aligned}
$$

The last non-zero remainder is $\gcd(252, 198) = 18$. The algorithm takes $O(\log \min(a, b))$ steps.

<figure class="diagram"><svg style="--dg-min:460px;max-width:min(100%,627px)" class="dg" viewBox="0 0 560 350" role="img" aria-labelledby="dm-euclid-t"><title id="dm-euclid-t">A 252 by 198 rectangle cut into squares of side 198, 54, 36 and 18.</title><defs><marker id="ah-dm-euclid" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head" d="M0,0 L10,5 L0,10 z"/></marker><marker id="ah-dm-euclid-a" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head-a" d="M0,0 L10,5 L0,10 z"/></marker><marker id="ah-dm-euclid-b" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head-b" d="M0,0 L10,5 L0,10 z"/></marker></defs><rect class="dg-cell" x="78" y="26" width="316.8" height="316.8" rx="0"/><text x="236.4" y="184.4" text-anchor="middle">198</text><rect class="dg-cell-a" x="394.8" y="26" width="86.4" height="86.4" rx="0"/><text class="dg-t-a" x="438" y="69.2" text-anchor="middle">54</text><rect class="dg-cell-a" x="394.8" y="112.4" width="86.4" height="86.4" rx="0"/><text class="dg-t-a" x="438" y="155.6" text-anchor="middle">54</text><rect class="dg-cell-a" x="394.8" y="198.8" width="86.4" height="86.4" rx="0"/><text class="dg-t-a" x="438" y="242" text-anchor="middle">54</text><rect class="dg-cell-b" x="394.8" y="285.2" width="57.6" height="57.6" rx="0"/><text class="dg-t-b" x="423.6" y="314" text-anchor="middle">36</text><rect class="dg-cell-c" x="452.4" y="285.2" width="28.8" height="28.8" rx="0"/><text class="dg-t-c" x="466.8" y="299.6" text-anchor="middle" style="font-size:13px">18</text><rect class="dg-cell-c" x="452.4" y="314" width="28.8" height="28.8" rx="0"/><text class="dg-t-c" x="466.8" y="328.4" text-anchor="middle" style="font-size:13px">18</text><text class="dg-t-strong" x="279.6" y="13" text-anchor="middle">252</text><text class="dg-t-strong" x="54" y="184.4" text-anchor="middle">198</text></svg><figcaption>The same steps as cutting a 252 × 198 rectangle into the largest possible squares: 1 of side 198, 3 of side 54, 1 of side 36, 2 of side 18. The last square size, 18, is the gcd.</figcaption></figure>

### Bézout's identity

There are always integers $s, t$ with $\gcd(a, b) = sa + tb$. Find them by working back up the Euclidean steps (the **extended Euclidean algorithm**):

$$
\begin{aligned}
18 &= 54 - 1 \cdot 36 \\
&= 54 - (198 - 3 \cdot 54) = 4 \cdot 54 - 198 \\
&= 4 \cdot (252 - 198) - 198 = 4 \cdot 252 - 5 \cdot 198
\end{aligned}
$$

So $s = 4$, $t = -5$. Check: $1008 - 990 = 18$.

## 4. Modular arithmetic

$a \equiv b \pmod m$ means $m \mid (a - b)$: $a$ and $b$ leave the same remainder when divided by $m$. For example, $17 \equiv 5 \pmod{12}$, which is clock arithmetic.

<figure class="diagram"><svg style="--dg-min:460px;max-width:min(100%,582px)" class="dg" viewBox="0 0 520 296" role="img" aria-labelledby="dm-clock-t"><title id="dm-clock-t">Clock with 12 positions: counting 17 steps from 0 lands on 5.</title><defs><marker id="ah-dm-clock" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head" d="M0,0 L10,5 L0,10 z"/></marker><marker id="ah-dm-clock-a" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head-a" d="M0,0 L10,5 L0,10 z"/></marker><marker id="ah-dm-clock-b" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head-b" d="M0,0 L10,5 L0,10 z"/></marker></defs><path class="dg-line-b" d="M260.0,102.0 L266.1,102.1 L272.2,102.8 L278.1,104.2 L284.0,106.2 L289.6,108.8 L294.9,111.9 L299.9,115.7 L304.5,119.9 L308.6,124.7 L312.3,129.8 L315.4,135.4 L317.8,141.2 L319.7,147.3 L321.0,153.6 L321.5,160.0 L321.4,166.5 L320.6,172.9 L319.2,179.2 L317.1,185.4 L314.3,191.4 L310.9,197.0 L306.9,202.3 L302.4,207.1 L297.4,211.5 L291.9,215.3 L286.1,218.6 L279.9,221.2 L273.4,223.2 L266.8,224.5 L260.0,225.1 L253.2,224.9 L246.4,224.1 L239.7,222.5 L233.2,220.3 L226.9,217.4 L220.9,213.8 L215.4,209.6 L210.3,204.8 L205.7,199.5 L201.6,193.7 L198.2,187.5 L195.4,181.0 L193.4,174.2 L192.0,167.1 L191.4,160.0 L191.6,152.8 L192.5,145.6 L194.1,138.6 L196.5,131.7 L199.6,125.1 L203.4,118.9 L207.8,113.0 L212.8,107.6 L218.4,102.8 L224.5,98.6 L231.0,95.0 L237.9,92.1 L245.1,89.9 L252.5,88.5 L260.0,87.9 L267.6,88.0 L275.1,89.0 L282.5,90.7 L289.7,93.3 L296.6,96.5 L303.2,100.5 L309.4,105.2 L315.0,110.5 L320.1,116.4 L324.5,122.8 L328.2,129.6 L331.3,136.8 L333.5,144.4 L335.0,152.1 L335.6,160.0 L335.5,167.9 L334.5,175.8 L332.6,183.6 L330.0,191.2 L326.5,198.4 L322.3,205.3 L317.4,211.7 L311.9,217.6" marker-end="url(#ah-dm-clock-b)"/><line class="dg-line-b" x1="332" y1="254" x2="394" y2="254" stroke-dasharray="5 4"/><circle class="dg-cell-a" cx="260" cy="52" r="17"/><text class="dg-t-a" x="260" y="52" text-anchor="middle">0</text><circle class="dg-cell" cx="314" cy="66.5" r="17"/><text x="314" y="66.5" text-anchor="middle">1</text><circle class="dg-cell" cx="353.5" cy="106" r="17"/><text x="353.5" y="106" text-anchor="middle">2</text><circle class="dg-cell" cx="368" cy="160" r="17"/><text x="368" y="160" text-anchor="middle">3</text><circle class="dg-cell" cx="353.5" cy="214" r="17"/><text x="353.5" y="214" text-anchor="middle">4</text><circle class="dg-cell-b" cx="314" cy="253.5" r="17"/><text class="dg-t-b" x="314" y="253.5" text-anchor="middle">5</text><circle class="dg-cell" cx="260" cy="268" r="17"/><text x="260" y="268" text-anchor="middle">6</text><circle class="dg-cell" cx="206" cy="253.5" r="17"/><text x="206" y="253.5" text-anchor="middle">7</text><circle class="dg-cell" cx="166.5" cy="214" r="17"/><text x="166.5" y="214" text-anchor="middle">8</text><circle class="dg-cell" cx="152" cy="160" r="17"/><text x="152" y="160" text-anchor="middle">9</text><circle class="dg-cell" cx="166.5" cy="106" r="17"/><text x="166.5" y="106" text-anchor="middle">10</text><circle class="dg-cell" cx="206" cy="66.5" r="17"/><text x="206" y="66.5" text-anchor="middle">11</text><text class="dg-t-b" x="260" y="150" text-anchor="middle">17 steps</text><text class="dg-t-muted" x="260" y="172" text-anchor="middle">from 0</text><text class="dg-t-a" x="260" y="18" text-anchor="middle">0, 12, 24, …</text><text class="dg-t-b" x="400" y="254">5, 17, 29, …</text></svg><figcaption>Modulo 12, counting goes round a circle. 17 steps is one full turn (12) plus 5 more, so 17 ≡ 5 (mod 12).</figcaption></figure>

You can add, subtract and multiply congruences, and reduce at any step:

$$
(a + b) \bmod m = ((a \bmod m) + (b \bmod m)) \bmod m, \qquad (ab) \bmod m = ((a \bmod m)(b \bmod m)) \bmod m
$$

**Fast exponentiation.** $3^{100} \bmod 7$: since $3^6 \equiv 1 \pmod 7$ (see Fermat below) and $100 = 6 \cdot 16 + 4$, we get $3^{100} \equiv 3^4 = 81 \equiv 4 \pmod 7$.

### Modular inverses

An **inverse** of $a$ modulo $m$ is a number $\bar a$ with $a \bar a \equiv 1 \pmod m$. It exists **exactly when $\gcd(a, m) = 1$**, and Bézout's identity finds it: if $sa + tm = 1$, then $s$ is the inverse.

**Example.** The inverse of 3 modulo 7 is 5, because $3 \cdot 5 = 15 \equiv 1 \pmod 7$. So $3x \equiv 4 \pmod 7$ has solution $x \equiv 5 \cdot 4 = 20 \equiv 6 \pmod 7$.

Division is not allowed in general: $2 \cdot 3 \equiv 2 \cdot 6 \pmod 6$, but $3 \not\equiv 6 \pmod 6$, because 2 has no inverse modulo 6.

## 5. Fermat's little theorem

If $p$ is prime and $p \nmid a$, then

$$
a^{p-1} \equiv 1 \pmod p
$$

This simplifies large powers and underlies primality tests. **Euler's theorem** generalises it: if $\gcd(a, n) = 1$ then $a^{\varphi(n)} \equiv 1 \pmod n$, where $\varphi(n)$ counts the integers from 1 to $n$ that are coprime to $n$. For a prime $p$, $\varphi(p) = p - 1$; for distinct primes, $\varphi(pq) = (p-1)(q-1)$.

## 6. The Chinese remainder theorem

If $m_1, \dots, m_k$ are pairwise coprime, the system $x \equiv a_i \pmod{m_i}$ has exactly one solution modulo $M = m_1 m_2 \cdots m_k$.

**Example.** $x \equiv 2 \pmod 3$, $x \equiv 3 \pmod 5$, $x \equiv 2 \pmod 7$. Here $M = 105$.

| $i$ | $a_i$ | $m_i$ | $M_i = M/m_i$ | $y_i = M_i^{-1} \bmod m_i$ | $a_i M_i y_i$ |
|---|---|---|---|---|---|
| 1 | 2 | 3 | 35 | 2 (since $35 \equiv 2$, and $2 \cdot 2 \equiv 1$) | 140 |
| 2 | 3 | 5 | 21 | 1 (since $21 \equiv 1$) | 63 |
| 3 | 2 | 7 | 15 | 1 (since $15 \equiv 1$) | 30 |

$x \equiv 140 + 63 + 30 = 233 \equiv 23 \pmod{105}$. Check: $23 = 3 \cdot 7 + 2 = 5 \cdot 4 + 3 = 7 \cdot 3 + 2$.

## 7. RSA in miniature

RSA public-key encryption is number theory in action:

1. Choose primes $p, q$; let $n = pq$ and $\varphi = (p-1)(q-1)$.
2. Choose $e$ coprime to $\varphi$. The **public key** is $(n, e)$.
3. Compute $d = e^{-1} \bmod \varphi$. The **private key** is $d$.
4. Encrypt: $c = m^e \bmod n$. Decrypt: $m = c^d \bmod n$.

**Example.** $p = 3$, $q = 11$: $n = 33$, $\varphi = 20$. Take $e = 3$; then $d = 7$, because $3 \cdot 7 = 21 \equiv 1 \pmod{20}$.

- Encrypt $m = 4$: $c = 4^3 = 64 \equiv 31 \pmod{33}$.
- Decrypt: $31^7 \bmod 33$. Since $31 \equiv -2$, this is $(-2)^7 = -128 \equiv 4 \pmod{33}$. The message is recovered.

<figure class="diagram"><svg style="--dg-min:460px;max-width:min(100%,694px)" class="dg" viewBox="0 0 620 190" role="img" aria-labelledby="dm-rsa-t"><title id="dm-rsa-t">RSA: the sender encrypts 4 to 31 with the public key; the receiver decrypts 31 to 4 with the private key.</title><defs><marker id="ah-dm-rsa" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head" d="M0,0 L10,5 L0,10 z"/></marker><marker id="ah-dm-rsa-a" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head-a" d="M0,0 L10,5 L0,10 z"/></marker><marker id="ah-dm-rsa-b" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head-b" d="M0,0 L10,5 L0,10 z"/></marker></defs><line class="dg-line-b" x1="222" y1="90" x2="398" y2="90" marker-end="url(#ah-dm-rsa-b)"/><rect class="dg-cell" x="10" y="40" width="210" height="100" rx="5"/><text class="dg-t-strong" x="115" y="22" text-anchor="middle">Sender</text><rect class="dg-cell" x="400" y="40" width="210" height="100" rx="5"/><text class="dg-t-strong" x="505" y="22" text-anchor="middle">Receiver</text><text x="115" y="62" text-anchor="middle">message m = 4</text><rect class="dg-cell-a" x="25" y="85" width="180" height="40" rx="5"/><text class="dg-t-a" x="115" y="105" text-anchor="middle">4³ mod 33 = 31</text><text x="505" y="120" text-anchor="middle">message m = 4</text><rect class="dg-cell-c" x="415" y="55" width="180" height="40" rx="5"/><text class="dg-t-c" x="505" y="75" text-anchor="middle">31⁷ mod 33 = 4</text><text class="dg-t-b" x="310" y="74" text-anchor="middle">c = 31</text><text class="dg-t-muted" x="310" y="108" text-anchor="middle" style="font-size:12px">anyone may see this</text><text class="dg-t-a" x="115" y="162" text-anchor="middle">receiver&#x27;s public key (33, 3)</text><text class="dg-t-c" x="505" y="162" text-anchor="middle">private key d = 7</text></svg><figcaption>The sender uses the receiver&#x27;s public key (n, e) = (33, 3). Anyone can encrypt with it, but only the holder of d can decrypt.</figcaption></figure>

Security rests on the difficulty of factoring $n$: knowing $p$ and $q$ gives $\varphi$, and then $d$. See [Cryptography & Security](/information-security/) for more.

## Summary

- $a = dq + r$ with $0 \le r < d$; every integer factors uniquely into primes.
- The Euclidean algorithm computes $\gcd(a, b)$ in $O(\log)$ steps, and running it backwards gives $\gcd = sa + tb$.
- $a$ has an inverse modulo $m$ exactly when $\gcd(a, m) = 1$.
- Fermat: $a^{p-1} \equiv 1 \pmod p$. The Chinese remainder theorem solves systems with coprime moduli.
- RSA encrypts with $m^e \bmod n$ and decrypts with $c^d \bmod n$, where $ed \equiv 1 \pmod{\varphi(n)}$.

## Check yourself

<details>
<summary>Find gcd(84, 36) and lcm(84, 36).</summary>

$84 = 2 \cdot 36 + 12$, $36 = 3 \cdot 12$, so the gcd is 12. The lcm is $84 \cdot 36 / 12 = 252$.
</details>

<details>
<summary>Does 4 have an inverse modulo 10? Does 3?</summary>

4 does not, since $\gcd(4, 10) = 2$. 3 does: $3 \cdot 7 = 21 \equiv 1 \pmod{10}$, so the inverse is 7.
</details>

<details>
<summary>Compute 2^50 mod 7.</summary>

$2^3 = 8 \equiv 1 \pmod 7$, and $50 = 3 \cdot 16 + 2$, so $2^{50} \equiv 2^2 = 4 \pmod 7$.
</details>
