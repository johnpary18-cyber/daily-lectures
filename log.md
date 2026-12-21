# Daily Lecture log

The nightly run reads this before choosing a topic and appends to it after every episode and every quiz reply.

## Requests (one-off; take before the backlog, delete when made)

## Listener feedback (standing)
- 2026-12-16: especially interested in economics and markets, energy trading in particular.
- 2026-12-16: voices are now Heart (`af_heart`) and Michael (`am_michael`) for both series, roles swapping by series. Pacing rebuilt from Huberman Lab, Money Stuff and Lemonade Stand: slower speed (about 188 words a minute instead of 197), quicker handoffs, lopsided turns with short reactions, `[beat]` pauses (see CLAUDE.md, "Pacing and delivery").
- 2026-12-16: setup. Wants about 20 minutes, lecture-style, on finance, quant, CS, economics and the law of money. Wants more intuition than a textbook: a picture or analogy before each formal idea, plain-language definitions of terms, and a one-sentence restatement after (see CLAUDE.md, "The listener"). We will correct after a few episodes.
- 2026-12-16: wants a back-and-forth between the American woman and British man voices to make it more engaging. Format is now two hosts: a lecturer and a co-host who asks the questions he would ask (see CLAUDE.md, "Two hosts").

## Topic backlog: afternoon series (finance, economics, law of money; pick, don't repeat; rotate lanes)
Markets and investing: LTCM, from Nobel models to a Fed-brokered rescue; the efficient markets debate, Fama vs Shiller, and what the evidence says; Bogle and the index fund revolution, and whether passive is now too big; the 2008 crisis plumbing (CDOs, AIG and collateral calls, repo runs); Thorp, Kelly betting, and the first quant; the factor zoo, p-hacking in finance, and what replicates; the 2010 Flash Crash and how modern market structure works; GameStop 2021, payment for order flow and clearinghouse margin; Archegos and total return swaps; Buffett's actual edge (float, insurance, leverage) vs the folklore.
Energy markets (JP asked for more of these, 2026-12-16): oil futures, contango and storage, and how oil went negative in April 2020; natural gas, storage and the spark spread; Enron, what it actually traded and how it gamed California's power market; ERCOT's energy-only market and Texas 2021 scarcity pricing; how OPEC and the oil price actually interact.
Economics and money: how the Fed actually sets rates, reserves, repo, IORB and the floor system; the Great Inflation and Volcker; why Bretton Woods collapsed; Japan's lost decades and the balance-sheet recession idea; how sovereign debt crises work (Greece, Argentina); the euro's design flaw; who really pays a tariff (incidence); the Great Depression and the gold standard; how money is created (banks vs the textbook multiplier); MMT vs mainstream, both sides' arguments.
Law and rules of money: how US income tax actually works (brackets, capital gains, carried interest, wash sales, tax-loss harvesting); corporate tax, inversions and the 2017 overhaul; how Chapter 11 works and the absolute priority rule; securities law 1933 and 1934, registration and disclosure; insider trading law (Dirks, Newman, the misappropriation theory); how hedge funds and VC funds are legally structured (LP/GP, 3(c)(1) vs 3(c)(7), Reg D, carry and the waterfall); how an IPO works vs direct listings and SPACs; Sarbanes-Oxley and Dodd-Frank (the Volcker rule).
Add new topics here as they come up.

## Topic backlog: morning series (CS, math, quant; pick, don't repeat)
CS: the FFT and why n log n changed everything; information theory of compression; error-correcting codes from Shannon's limit to your phone; public-key cryptography from clock arithmetic to RSA and the quantum threat; P versus NP; how a language model is trained, from tokens to gradient descent; quantum computing beyond Shor (qubits, decoherence, error-correction thresholds); consensus (Paxos and Raft) and how distributed databases stay consistent; how a modern CPU executes (pipelines, branch prediction, caches, Spectre); hash functions, Merkle trees and what blockchains actually guarantee; how a compiler optimizes; reinforcement learning from Bellman to AlphaGo.
Math and probability: (done: stochastic calculus intro, ep 2; Black-Scholes, ep 4)  random matrix theory and why sample covariance matrices lie; Markov chain Monte Carlo; convex optimization and why it matters for portfolios; extreme value theory and fat tails; the bootstrap and resampling; Bayesian vs frequentist inference, the real disagreement; martingales and the optional stopping theorem.
Add new topics here as they come up.

## Episodes
| # | Date | Series | Topic | Quiz result | Weak spots to revisit |
|---|------|--------|-------|-------------|-----------------------|
| 1 | 2026-12-16 | afternoon | Wholesale electricity: merit order, price spikes, forwards and spark spread (energy trading request; re-rendered same day with Michael and Heart under the new pacing rules) | 1/3 graded (Q1 point, Q2 no point, Q3 no point; Q4 and Q5 skipped. First pass under the old scale was 2/5: Q4 half, Q5 missed) | Why inelastic demand (fixed retail prices) makes spikes bigger: nobody cuts back, so price climbs the steep end of the supply curve. Second reason for uniform pricing: the gap over marginal cost (inframarginal rent) pays back construction. Hedging mechanics: lock a spark spread by selling power forward and buying gas forward (also slipped on 50 minus 28). Volume risk: demand and price peak together, so the uncovered extra is bought at the spike; covered by a cap (call option). |
| 2 | 2026-12-17 | morning | Random walks, quadratic variation and Ito's lemma (volatility drag) | pending | |
| 3 | 2026-12-17 | afternoon | How the Fed enforces its rate: interest on reserves as a floor, reverse repo, the corridor, and the September 2019 repo spike (economics and money lane) | pending | |
| 4 | 2026-12-18 | morning | Black-Scholes: option price as the cost of a replicating portfolio, delta hedging, the equation, implied volatility and the 1987 smile | pending | |
| 5 | 2026-12-18 | afternoon | Negative oil, April 2020: cost of carry and contango, futures as a duty to take delivery, Cushing storage (markets and energy lane) | pending | |
| 6 | 2026-12-19 | morning | Public-key cryptography: clock arithmetic as a one-way street, Diffie-Hellman, RSA, signatures, quantum threat | pending | |
| 7 | 2026-12-19 | afternoon | Chapter 11 and the absolute priority rule: the creditor stampede and automatic stay, the bucket waterfall, plans, class votes and cramdown, equity as a call option, Jevic (law of money lane) | pending | |
| 8 | 2026-12-20 | morning | The fast Fourier transform: polynomial multiplication in value form, roots of unity folding under squaring, divide and conquer to n log n, padding and wraparound, convolution in credit risk and option pricing | pending | |
| 9 | 2026-12-20 | afternoon | Who really pays: tax incidence and tariffs (elasticity and the wedge, small vs large country, 2018-19 pass-through, washers and dryers; economics lane) | pending | |
| 10 | 2026-12-21 | morning | Markov chain Monte Carlo: sampling a landscape you can measure but not total (Metropolis rule, detailed balance on a three-island example, step size, effective sample size, burn-in, multiple chains, Bayesian Sharpe ratio of a fund) | pending | |
