# Crypto: how blockchains work, bitcoin, ether, stablecoins and tokens, custody and seed phrases, 2026 regulation in Canada, the US, the UK and the EU, DeFi and staking risks, exchange failures, scams, position sizing, volatility and drawdown history

Last checked: December 2026. Covers crypto assets for individuals in Canada, the US and the UK/EU. Regulation comes from the CSA, the AMF and the Department of Finance in Canada; the SEC, the CFTC and Congress in the US; the FCA and HM Treasury in the UK; and ESMA and the MiCA regulation in the EU. Rules are moving fast: check the regulator's own page before relying on any status below. Crypto tax is in `investment-tax.md`.

## The answer to give first

- **Crypto is a speculative asset class with extreme volatility.** Bitcoin has fallen about 75 to 85% from its peak several times. Most other tokens have done worse, and many have gone to zero.
- **Size it so a total loss would not change your life.** For most people that means 0 to 5% of investable assets, after the basics are in place. See the position sizing section.
- **Custody risk is as real as price risk.** Exchanges have collapsed with customer money, and self-custody mistakes are permanent.
- **Crypto is the main tool of investment fraud today.** In the FBI's 2025 internet crime report, crypto-related fraud losses were about US$11.4 billion.
- **Never state a current price.** Give history with dates and tell Claude to look up the live price.
- **Never help with** pump-and-dumps, wash trading, hiding funds, evading sanctions or dodging tax reporting.

## How blockchains work, in plain words

| Idea | Plain meaning |
|---|---|
| Blockchain | A shared ledger of transactions copied across thousands of computers. New entries are grouped into blocks; each block links to the one before, so old entries are very hard to change |
| Node | A computer that keeps a copy of the ledger and checks the rules |
| Consensus | How the network agrees on the next block. **Proof of work** (bitcoin): miners spend electricity solving puzzles. **Proof of stake** (ether since September 2022): validators lock up coins as a deposit and lose some if they cheat |
| Wallet | Software or a device that holds your **private key**, the secret that lets you spend coins. The coins stay on the blockchain; the key is what you own |
| Address | A public identifier you can share to receive coins |
| Transaction fee ("gas" on Ethereum) | Paid to the network to process a transaction; rises when the network is busy |
| Finality | Once confirmed, a transaction can't be reversed. There is no chargeback and no fraud department |
| Smart contract | A program on a blockchain that runs automatically. Bugs in it can be exploited and usually can't be undone |

## The main types of crypto asset

| Type | Examples (for example only) | What it is | Main risks |
|---|---|---|---|
| Bitcoin | BTC | The first cryptocurrency. Supply capped at 21 million; new issuance halves about every four years (most recently in April 2024) | Volatility, custody, regulation, no cash flows |
| Ether | ETH | The native asset of Ethereum, a platform for smart contracts. Used to pay fees; can be staked | Volatility, competition from other platforms, technical risk |
| Stablecoins | Dollar or euro tokens backed by reserves | Tokens meant to hold a fixed value, usually US$1 | Reserve quality, issuer failure, freezing, depegs |
| Other "layer 1" and platform tokens | Many | Competing blockchains | Most lose relevance; high failure rate |
| Utility and governance tokens | Many | Rights or votes inside an app | Often concentrated with insiders; weak value capture |
| Meme coins | Many | Tokens with no purpose beyond attention | Insiders dump on latecomers; most collapse |
| NFTs | Digital collectibles | Unique tokens pointing to art or items | Illiquid, fashion-driven, frequent fraud |
| Tokenised real-world assets | Tokenised Treasury funds, shares, property | Traditional assets recorded on a blockchain | Legal claim depends on the issuer and law, not the token |

**What gives crypto value?** Bitcoin pays no interest, dividends or rent, so its price rests on demand: people's willingness to hold a scarce, censorship-resistant digital asset. Supporters see it as digital gold; sceptics see a speculative asset with no anchor. Both views are held by serious people. The honest stance: nobody can calculate a fair value from cash flows, so the price can swing enormously in either direction, and position size must reflect that.

### Stablecoins: the three kinds

| Kind | How the peg is held | Track record |
|---|---|---|
| Fiat-backed | Reserves of cash and short-term government debt held by the issuer | Generally held the peg, with brief breaks (one major dollar stablecoin fell to about 87 cents in March 2023 when part of its reserves sat at the failed Silicon Valley Bank) |
| Crypto-backed | Over-collateralised with other crypto inside smart contracts | Works until collateral crashes faster than liquidations can run |
| Algorithmic | Supply and demand mechanisms with little or no real backing | TerraUSD collapsed in May 2022 and took its sister token LUNA from tens of billions of dollars in value to almost nothing within days |

## Volatility and drawdown history

Approximate peak-to-trough falls in bitcoin (from widely reported daily price history):

| Period | Approximate fall from peak |
|---|---|
| 2011 | about 93% |
| Late 2013 to early 2015 | about 85% |
| Late 2017 to late 2018 | about 84% |
| Late 2021 to late 2022 | about 77% |

Ether fell about 94% from its January 2018 high to its December 2018 low, and roughly 80% from its late-2021 high to mid-2022. Thousands of smaller tokens from the 2017 and 2021 booms are now worth little or nothing.

**What a drawdown does to a portfolio:** an asset that falls 80% needs to rise 400% to get back to even. Bitcoin's annualised volatility has typically been several times that of a broad stock index. Look up current figures before quoting them.

**Myth:** "It always comes back." Bitcoin has recovered from each past crash so far; most altcoins have not. Survivorship bias makes the winners look typical.

## Position sizing

1. **Order of operations first:** emergency fund, high-interest debt paid, retirement savings running (see `money-foundations.md`).
2. **Pick a cap you could watch fall 80% without selling or losing sleep.** For most people, 0 to 5% of investable assets. Someone with a long horizon and high risk capacity might go higher; someone near retirement or with debts should be at or near zero.
3. **Mostly the large, established assets** if any. Meme coins and small tokens, if at all, as a tiny slice of the crypto slice, treated as lottery tickets.
4. **Never with borrowed money, leverage or emergency funds.**
5. **Rebalance with bands.**

**Worked example: sizing.**

| Crypto share of a $100,000 portfolio | Amount | Loss if crypto falls 80% | Portfolio impact |
|---|---|---|---|
| 2% | $2,000 | $1,600 | -1.6% |
| 5% | $5,000 | $4,000 | -4% |
| 15% | $15,000 | $12,000 | -12% |
| 30% | $30,000 | $24,000 | -24% |

**Worked example: rebalancing.** Target 5%: $5,000 in crypto and $95,000 elsewhere. Crypto doubles to $10,000, the rest is flat: the portfolio is $105,000 and crypto is 9.5% of it. A rule such as "rebalance when it drifts past 7.5%" would sell $4,750 of crypto to get back to 5% ($5,250). Mind the tax on the sale in a taxable account.

**Dollar-cost averaging** (buying a fixed amount on a schedule) reduces regret about timing. It does not reduce the risk of the asset itself.

## Ways to own crypto

| Route | Pros | Cons |
|---|---|---|
| Spot crypto ETF or ETP through a normal broker | Regulated wrapper, no keys to lose, fits tax-advantaged accounts in many places, simple tax slips | Annual fee; can't move or use the coins; trading hours |
| Registered crypto platform (exchange) | Direct ownership, wide choice | Platform failure, hacks, account freezes; protection schemes for brokers usually don't apply |
| Self-custody wallet | No platform risk; you control the keys | Lose the seed phrase or get phished and the money is gone forever |

**Spot ETF access by region:**

- **Canada:** spot bitcoin ETFs have traded on the TSX since February 2021 (the first in the world), followed by ether ETFs. They can go in a TFSA, RRSP or FHSA.
- **US:** spot bitcoin ETFs launched in January 2024 and spot ether ETFs in July 2024. In September 2025 the SEC approved generic listing standards for exchange-traded products holding commodities, including crypto, which opened the way for more single-coin ETFs. They can be held in IRAs.
- **UK:** retail investors have been able to buy crypto exchange-traded notes (cETNs) since 8 October 2025, but only those listed on a UK-recognised investment exchange, and with appropriateness checks and risk warnings. They could go in a stocks and shares ISA at first; from 6 April 2026 they are Innovative Finance ISA investments instead. ETNs are debt of the issuer, so read who stands behind them.
- **EU:** crypto ETNs listed on exchanges such as Xetra and Euronext have been available for years.

## Custody: keeping it safe

| Practice | Why |
|---|---|
| A **seed phrase** (usually 12 or 24 words) restores a wallet. Anyone who has it owns the coins | Write it on paper or metal. Never type it into a website, never photograph it, never store it in email, cloud notes or a password manager that syncs |
| No real support agent, exchange, wallet maker or "recovery service" will ever ask for it | Anyone who asks for it is a thief, without exception |
| **Hardware wallets** keep keys offline | Buy only from the maker directly; never use a device that arrives with a pre-written seed phrase |
| Test with a small amount first | Wrong addresses and wrong networks lose money permanently |
| Check the whole address before sending | "Address poisoning" scams send tiny amounts from look-alike addresses, hoping you copy the wrong one from your history |
| Be careful what you sign | Malicious smart-contract approvals ("drainers") can empty a wallet without the seed phrase |
| Plan for death and incapacity | Heirs need instructions and access, without exposing the seed phrase today. See `estate-family.md` |
| Keep quiet about holdings | Public boasting invites phishing and, in rare cases, physical threats |

**Exchange custody** is simpler but you are an unsecured creditor if the platform fails, unless assets are properly segregated and held with a qualified custodian, which the Canadian, EU and upcoming UK rules require of registered firms.

**Deposit insurance and investor protection usually don't apply to crypto.** CDIC, FDIC and FSCS deposit insurance never covers crypto. In the US, SIPC protects securities at member brokers, so it can cover a crypto ETF held at a failed broker but not coins at an exchange. In Canada, don't assume CIPF coverage applies to crypto on a platform; check. In the UK, the FSCS does not cover cryptoassets.

## Regulation by region (status at December 2026)

### Canada

| Item | Status |
|---|---|
| Who regulates | Provincial securities regulators through the CSA (the AMF in Quebec). Platforms that let Canadians trade crypto must be registered (as restricted dealers or CIRO investment dealers) or operating under a pre-registration undertaking |
| Retail limits on registered platforms | In most provinces, investors who aren't "eligible" may buy no more than C$30,000 net in 12 months of crypto other than a short exempt list (bitcoin, ether, bitcoin cash, litecoin and approved stablecoins). Eligible crypto investors: C$100,000. Accredited investors: no limit. Some provinces differ; the platform's terms show the current rule |
| Platform rules | Client assets held with qualified custodians, no margin or leverage for retail, a know-your-product review of each coin, and stablecoins only if they meet CSA conditions on reserves and disclosure |
| Stablecoins (federal) | The **Stablecoin Act** became law through Bill C-15, with Royal Assent on 26 March 2026. The Bank of Canada will supervise issuers, who must hold reserves in the reference currency, redeem at par, and may not pay holders interest or yield. Draft regulations were out for consultation until 23 December 2026, and the regime is expected to come into force in 2027 |
| Tax | CRA treats crypto as a commodity: capital gains or business income depending on facts. See `investment-tax.md` |

### United States

| Item | Status |
|---|---|
| Spot ETFs | Bitcoin (January 2024), ether (July 2024), and more coins after the SEC's generic listing standards (September 2025) |
| Stablecoins: GENIUS Act | Signed into law 18 July 2025. Payment stablecoins need 1:1 reserves in cash and safe short-term assets, regular public reserve reports and a licensed issuer, and issuers may not pay interest. Payment stablecoins under the Act are not securities. It takes effect on the earlier of 18 January 2027 (18 months after enactment) or 120 days after final regulations |
| Market structure: CLARITY Act | Passed the House on 17 July 2025 (294 to 134). The Senate Banking Committee advanced its version on 14 May 2026 (15 to 9), after the Senate Agriculture Committee passed its part in January 2026. On 15 September 2026 the Senate failed to reach the 60 votes needed to proceed (49 to 50), largely over ethics provisions and stablecoin yield. Passage in this Congress is widely seen as unlikely; it could return in 2027 |
| SEC and CFTC | On 17 March 2026 the SEC and CFTC issued a joint interpretation sorting tokens into five groups: digital commodities, digital collectibles, digital tools, stablecoins and digital securities. Only digital securities are securities. The SEC proposed "Regulation Crypto Assets" on 18 August 2026 (comments closed 20 October 2026), with exemptions for crypto offerings. The CFTC is drafting rules for regulated crypto markets, possibly including leveraged trading, and binding rules may be more than a year away |
| Meanwhile | State money-transmitter and consumer rules still govern much of spot trading and custody |
| Tax | Crypto is property. Brokers report gross proceeds on Form 1099-DA (from 2025 transactions), with cost basis following. See `investment-tax.md` |

### United Kingdom

| Item | Status |
|---|---|
| Today | Crypto firms must be registered with the FCA for anti-money-laundering purposes. Since 8 October 2023, crypto promotions to UK consumers must follow FCA rules: a risk warning, an appropriateness test, a 24-hour cooling-off period for first-time investors, and no refer-a-friend bonuses |
| Retail crypto derivatives | Banned since January 2021, and still banned |
| Retail cETNs | Allowed since 8 October 2025 on UK-recognised investment exchanges (see above) |
| The new regime | Cryptoasset trading platforms, dealers, custodians, staking and stablecoin issuers will need full FCA authorisation. The application window runs from 30 September 2026 to 28 February 2027, and the regime starts on 25 October 2027. Firms that don't apply must wind down their UK business before then |
| Protection | No FSCS cover for cryptoassets. Check the FCA register and its warning list of unauthorised firms before using any platform |

### European Union

| Item | Status |
|---|---|
| MiCA (Markets in Crypto-Assets Regulation) | Stablecoin rules applied from 30 June 2024 and the rest from 30 December 2024 |
| Transition | Firms already operating under national rules could continue during a transition that ended on 1 July 2026 at the latest (some countries chose shorter periods). Since then only MiCA-authorised crypto-asset service providers may serve EU clients, with one licence passported across the EU. ESMA keeps a register |
| What MiCA requires | Authorisation, segregation of client assets, a white paper for most token offerings, market abuse rules, and for euro and other e-money tokens: issuance by a bank or e-money institution, full reserves, redemption at par at any time, no interest |
| Effect on stablecoins | Stablecoins that don't meet MiCA rules have been restricted or delisted for EU users on authorised platforms |
| Tax reporting | DAC8 requires crypto platforms to report users' transactions to tax authorities from 1 January 2026 |

## DeFi, staking and "yield"

**DeFi** (decentralised finance) means lending, borrowing and trading through smart contracts instead of a company. **Staking** means locking coins to help secure a proof-of-stake network in return for rewards. **Liquid staking** gives you a token representing staked coins so you can use them elsewhere.

**First question for any yield: where does it come from?** Staking rewards come from new issuance and fees, so part of the "yield" is dilution of non-stakers. Lending yield comes from borrowers, often leveraged traders. If you can't name the source, you are probably the source.

| Risk | What happens |
|---|---|
| Smart contract bug or exploit | Funds drained, usually unrecoverable |
| Bridge hacks | Bridges between blockchains have been among the largest thefts (for example the Ronin bridge, about US$600 million, March 2022) |
| Liquidation | Borrowing against crypto gets force-sold in a fast fall |
| Depeg | A stablecoin or liquid-staking token trades below its supposed value |
| Admin keys and rug pulls | Developers with control can change rules or withdraw funds |
| Oracle manipulation | Attackers distort the price feed a protocol relies on |
| Slashing and lock-ups | Validators that misbehave lose stake; unstaking can take days or weeks |
| Custodial "earn" products | A company lends out your coins; if it fails, you're a creditor (Celsius, Voyager and BlockFi in 2022) |
| Tax | Staking and lending rewards are usually taxable income when received in Canada, the US and the UK, then capital gains on disposal |

**Rule:** yields far above government bond yields mean risk far above government bonds, whatever the marketing says. Both the GENIUS Act and Canada's Stablecoin Act bar issuers from paying interest on stablecoins; "earn" products built on top of them are a separate, riskier promise.

## Exchange and lender failures: the history

| Year | Firm | What happened |
|---|---|---|
| 2014 | Mt. Gox (Japan) | Then the largest bitcoin exchange; about 850,000 bitcoins reported missing after years of theft. Creditors began receiving repayments in 2024, a decade later |
| 2019 | QuadrigaCX (Canada) | Collapsed after its founder's death; the Ontario Securities Commission later found he had run a fraud, with about C$169 million in losses to some 76,000 clients |
| 2022 | Terra / LUNA | Algorithmic stablecoin collapse, triggering a chain of failures |
| 2022 | Celsius, Voyager, BlockFi | Crypto lenders froze withdrawals and went bankrupt. Celsius's founder was sentenced to 12 years in prison in 2025 |
| 2022 | FTX | Exchange collapsed in November with a customer shortfall of about US$8 billion; customer money had been used by an affiliated trading firm. Its founder was convicted of fraud in 2023 and sentenced to 25 years. Creditors were later repaid based on November 2022 dollar values, missing the later rise in crypto prices |
| 2025 | Bybit | About US$1.5 billion in ether stolen in a hack the FBI attributed to North Korea. The exchange covered customer balances |

**Lessons:** keep only what you're actively trading on an exchange; prefer registered, regulated platforms; be suspicious of yields and of any platform that delays withdrawals.

## Scams

| Scam | How it works | Tell |
|---|---|---|
| Pig butchering (romance or friendship investment scam) | A stranger builds a relationship over weeks, then shows you a "platform" where small early profits appear and withdrawals work once. Then the big deposit, then "taxes" or "fees" to withdraw | A new online contact who brings up crypto; a platform you can't find on a regulator's register |
| Fake platforms and apps | Professional-looking sites or apps show fake balances | Not registered; you're asked to pay to withdraw |
| Rug pulls | Developers launch a token, attract buyers, then pull the liquidity or dump their holdings | Anonymous team, locked or hidden contracts, huge insider allocation |
| Pump and dump | Groups hype a small coin and sell into the rise | "Coordinated buy at 8 pm", paid promoters. Taking part is market manipulation |
| Giveaway and impersonation | "Send 1, get 2 back" from a fake celebrity or company account | No one gives away money for a deposit |
| Crypto ATM scams | Callers posing as police, a bank or tax officials tell the victim to deposit cash into a bitcoin ATM | Real authorities never ask for payment in crypto |
| Phishing and drainers | Fake wallet or exchange sites, fake airdrops, malicious approval requests | Urgency, links from messages, requests to "verify" a wallet |
| Fake trading bots and AI arbitrage | Guaranteed daily returns from a "bot" | Guaranteed returns are always a lie |
| Recovery scams | After a loss, someone offers to recover the money for an upfront fee, often posing as lawyers, police or "blockchain investigators" | Recovery for an upfront fee is a second scam |

**Scale:** the FBI's Internet Crime Complaint Center reported about US$11.4 billion in crypto-related fraud losses in 2025, with crypto investment fraud alone about US$7.2 billion across roughly 61,600 complaints.

**If someone has been scammed:** stop paying (no "fee" will unlock the money), don't engage with recovery offers, save every record (wallet addresses, transaction IDs, chats), tell the platform used to send the money, and report it: in the US to IC3 (ic3.gov) and the FTC; in Canada to the Canadian Anti-Fraud Centre (1-888-495-8501) and local police; in the UK to Report Fraud (reportfraud.police.uk, 0300 123 2040; Police Scotland on 101), and to the bank. Be kind: victims are often ashamed, and shame stops reporting. See `advisors-fees-fraud.md` and `money-psychology.md`.

## Checklist before buying any coin or token

1. What does it do, and why would anyone need this token rather than dollars?
2. Who controls supply, and how much do insiders hold and when can they sell?
3. Where would I sell it, and how deep is the market?
4. Where will I hold it, and what happens if that place fails?
5. Is the platform registered in my country (CSA/AMF, FinCEN and state, FCA, or MiCA register)?
6. If it went to zero, would my plans change? If yes, the position is too big.
7. Did I hear about it from someone who profits if I buy?
8. Do I know how gains and staking income will be taxed where I live?

## Common mistakes and the fix

| Mistake | Fix |
|---|---|
| Buying after a big run because of FOMO | A fixed allocation and a schedule; see `money-psychology.md` |
| Keeping everything on one exchange | Spread risk; self-custody for long-term holdings if competent, or a regulated ETF |
| Storing the seed phrase digitally | Offline, on paper or metal, in two secure places |
| Chasing high "earn" yields | Ask where the yield comes from; size as speculation |
| Leveraged crypto trading | Avoid. Crypto volatility plus leverage ends accounts |
| Ignoring tax on every swap | In most places a coin-to-coin trade is a taxable disposal; track cost basis from day one |

## Sources

- FBI Internet Crime Complaint Center, 2025 Internet Crime Report: https://www.ic3.gov
- Canada, Stablecoin Act (S.C. 2026, Bill C-15): https://laws-lois.justice.gc.ca/eng/acts/S-15.9/
- Osler, "Stablecoins in Canada: from legislation to implementation" (2026 Legal Outlook): https://www.osler.com/en/insights/reports/2026-osler-legal-outlook/stablecoins-in-canada-from-legislation-to-implementation/
- Canadian Securities Administrators, crypto trading platforms and investor guidance: https://www.securities-administrators.ca
- Orrick, "The CLARITY Act Stalls in the Senate: What's Next for Digital Asset Regulation" (October 2026): https://www.orrick.com/Insights/2026/10/The-CLARITY-Act-Stalls-in-the-Senate-Whats-Next-for-Digital-Asset-Regulation
- US Congress, H.R. 3633 (CLARITY Act): https://www.congress.gov
- SEC, crypto task force and rulemaking pages: https://www.sec.gov
- FCA, "FCA opens retail access to crypto ETNs": https://www.fca.org.uk/news/press-releases/fca-opens-retail-access-crypto-etns
- FCA, new cryptoasset regime: https://www.fca.org.uk/firms/new-regime-cryptoasset-regulation/what-you-need-to-do
- ESMA, Markets in Crypto-Assets Regulation (MiCA): https://www.esma.europa.eu/esmas-activities/digital-finance-and-innovation/markets-crypto-assets-regulation-mica
- Ontario Securities Commission, QuadrigaCX review (2020): https://www.osc.ca
