# Business law: structures, directors, shareholders, leases, franchises, compliance, closing

Last checked: December 2026. Legal side of running a business: choosing and registering a
structure, directors' duties and personal liability, shareholder agreements, partnerships,
commercial leases, franchises, licences, Quebec French-language obligations, anti-spam,
accessibility, beneficial ownership registers and closing down. Tax consequences of each structure
belong to the accountant skill. Contracts are in `contracts.md`, privacy in `privacy-data.md`,
employees in `employment-law.md`, consumer rules in `consumer-law.md`, IP in
`intellectual-property.md`.

## Deadlines and recurring filings that cost money

| Where | Obligation | Timing (verify) |
|---|---|---|
| **Quebec (REQ)** | Annual **updating declaration** for corporations, partnerships and registered sole proprietors | Every year in the period set by the REQ; missing two in a row can lead to **striking off** |
| **Canada (CBCA)** | Annual return to Corporations Canada; changes to directors within 15 days; **ISC** (individuals with significant control) information filed with the annual return and on changes | Annual return within 60 days after the anniversary date |
| **Ontario, BC, Alberta** | Annual returns to the provincial registry | Missing them leads to dissolution or cancellation |
| **US** | State annual reports and franchise taxes; registered agent | Set by each state |
| **UK** | Confirmation statement every 12 months; annual accounts to Companies House (private companies: 9 months after year end) | Late accounts carry automatic penalties |
| **Ontario franchise** | Franchisee's rescission right if disclosure was late or deficient | **60 days** after receiving the deficient document; **2 years** if none was given |
| **Directors** | Claims for unpaid wages against directors (CBCA s. 119) | Employee sues the corporation first; director must be sued while a director or **within 2 years** after ceasing to be one |

## Choosing a structure

| Structure | Liability | Notes |
|---|---|---|
| **Sole proprietorship** | **Unlimited**: personal assets answer for business debts | Simplest. In Quebec, register with the REQ if you use a name other than your own full name; elsewhere register the business name |
| **General partnership** | Each partner **unlimited and jointly** liable (in Quebec, partners are generally liable jointly, solidarily for a commercial enterprise's obligations, art. 2221 C.C.Q.) | Write a partnership agreement. Without one, the default law (provincial *Partnerships Act*, Quebec Civil Code arts. 2186 to 2266, UK *Partnership Act 1890*, US RUPA) decides profit-sharing and exit |
| **Limited partnership** | General partner unlimited; limited partners liable up to their contribution if they don't manage | Common for investment funds and real estate |
| **LLP** | Protects partners from other partners' negligence | Usually reserved for professions in Canada; widely available in the UK and US |
| **Corporation** | Shareholders' liability **limited** to their investment | Separate legal person. Lenders and landlords often require **personal guarantees**, which undo that protection for that debt |
| **US LLC** | Limited liability with flexible tax treatment | State law; not available in Canada |
| **Cooperative / non-profit** | Limited | Separate statutes |

Choose with an accountant (tax) and a lawyer or notary (liability, ownership, exit).

## Incorporating: federal or provincial (Canada)

- **Federal (CBCA)**: name protection across Canada, register extra-provincially in each province
  where you do business (including the REQ in Quebec). Requires a **NUANS** name search unless you
  use a number name. The CBCA has long required at least **25% of directors** to be resident Canadians (s. 105(3));
  check the current Act. Ontario dropped its residency rule in 2021, and BC and Quebec have none.
- **Quebec (Business Corporations Act, QBCA)**: incorporate and register with the **Registraire des
  entreprises (REQ)**; no director residency requirement. A federal corporation operating in Quebec
  must also register with the REQ.
- **Ontario (OBCA)**: no director residency requirement since 2021; registers with the Ontario
  Business Registry.
- **US**: incorporate in one state (Delaware is common for investor-backed companies), then
  register as a foreign entity where you operate. **UK**: Companies House, one registry for England
  and Wales, Scotland and Northern Ireland.

## Directors' duties and personal liability

Directors owe the company a **fiduciary duty** (act honestly and in good faith in its best
interests) and a **duty of care** (CBCA s. 122; QBCA s. 119; UK Companies Act 2006 ss. 171 to 177; US
state law plus the business judgment rule). In Canada the duty is owed to the corporation, and
directors may consider employees, creditors and others (*BCE Inc. v. 1976 Debentureholders*, 2008
SCC 69). In the UK, when insolvency looms, directors must take creditors' interests into account
(*BTI 2014 LLC v Sequana* [2022] UKSC 25).

**Personal liability even with a corporation:**

| Debt | Canada | Elsewhere |
|---|---|---|
| **Unpaid wages** | Up to **6 months' wages** (CBCA s. 119; QBCA s. 154; Ontario OBCA s. 131 adds up to 12 months' vacation pay) | US: some states (New York for the largest shareholders) |
| **Source deductions** (income tax, CPP/QPP, EI) | Directors jointly liable (Income Tax Act s. 227.1); defence of **due diligence**; 2-year limit after ceasing to be a director | US: **trust fund recovery penalty** for responsible persons (IRC s. 6672) |
| **GST/HST and QST collected** | Excise Tax Act s. 323; Quebec Tax Administration Act s. 24.0.1 | UK: HMRC personal liability notices in some cases |
| **Environmental, health and safety** | Offences can name directors and officers | Same in most systems |
| **Wrongful or fraudulent trading** | Insolvency law and oppression remedies | UK Insolvency Act 1986 ss. 213 to 214; director disqualification |

Resigning doesn't erase past liability. If the company can't pay, get advice early
(`debt-bankruptcy.md`).

## Shareholder agreements

Every company with more than one owner needs one. Cover:
- **Who decides what**: board composition, matters needing unanimous or special approval.
- **Transfers**: right of first refusal, consent to transfer, **tag-along** and **drag-along**.
- **Buy-sell (exit)**: what happens on death, disability, divorce, bankruptcy, departure or
  retirement; valuation method; funding (often life insurance). A **shotgun clause** lets one
  owner offer a price and the other must buy or sell at it.
- **Deadlock**: mediation, arbitration, a casting vote, or the shotgun.
- **Non-competition and non-solicitation** between owners (more enforceable than in employment).
- **Funding**: who puts in more money and dilution.

A **unanimous shareholder agreement (USA)** can take powers away from directors and give them to
shareholders (CBCA s. 146; QBCA s. 213; OBCA s. 108); the shareholders then take on the directors'
duties and liabilities for those powers. Courts also offer the **oppression remedy** (CBCA s. 241;
QBCA s. 450; UK unfair prejudice, Companies Act 2006 s. 994) when the majority treats a minority
unfairly.

## Commercial leases

Commercial leases have **far fewer protections** than residential ones: no rent control, no
tribunal like the TAL or LTB (`housing-tenancy.md`). The lease is the deal. Watch:
- **Gross vs net** rent (triple net: you pay taxes, insurance, maintenance on top), and how common
  area costs are calculated and audited.
- Term, **renewal options** and the notice window to exercise them.
- **Use clause** and exclusivity; zoning (check the municipality allows your use before signing).
- **Assignment and subletting**: needed to sell the business.
- Repairs and HVAC, **leasehold improvements** (who owns them at the end), restoration obligations.
- **Personal guarantee** and how long it lasts; indemnity and default clauses; demolition or
  relocation clauses.
In Quebec, the Civil Code lease rules (arts. 1851 to 1891) apply to commercial leases but most can
be changed by contract. In England and Wales, the *Landlord and Tenant Act 1954* gives business
tenants a right to renew unless contracted out.

## Franchises

| Place | Law | Key duty |
|---|---|---|
| **Ontario** | *Arthur Wishart Act (Franchise Disclosure), 2000* | Disclosure document **at least 14 days** before signing or paying; **rescission** within 60 days for late or deficient disclosure, 2 years if none; duty of **fair dealing**; franchisees' right to associate |
| **Alberta, BC, Manitoba, New Brunswick, PEI** | Provincial franchise acts | Similar disclosure and rescission rights, with differences in exemptions |
| **Saskatchewan** | *Franchise Disclosure Act* | In force **June 30, 2026** |
| **Quebec** | **No franchise statute** | Civil Code duties of good faith and information (arts. 6, 7, 1375) and, for standard-form franchise agreements, the adhesion contract rules (art. 1437) |
| **US** | **FTC Franchise Rule** (16 CFR Part 436) | Franchise Disclosure Document (FDD) **14 calendar days** before signing or paying. About a dozen states (including California and New York) also require **registration** of the FDD; several have relationship laws limiting termination |
| **UK** | **No franchise-specific law** | General contract and competition law; the British Franchise Association's voluntary code |
| **EU** | No EU franchise law; competition rules on vertical agreements apply | Pre-contract disclosure laws in France (Loi Doubin), Italy, Spain, Belgium and others |

Have a franchise lawyer review the disclosure and agreement, and talk to existing and former
franchisees.

## Regulated activities and licences

Many activities need a licence or registration before you start: construction (**RBQ** in Quebec),
itinerant sales, travel agencies, consumer credit and debt collection (**OPC** in Quebec), alcohol,
food, childcare, transport, security, real estate and mortgage brokerage, financial advice,
cannabis, and the professions. Municipalities add business licences, zoning, signs and home-business
rules. Find them through **BizPaL** (Canada), Entreprises Québec, the US **SBA** and state and city
portals, **gov.uk** licence finder, and the EU **Points of Single Contact**. Operating without a
required licence can make contracts unenforceable and bring fines.

## Quebec: Charter of the French language (after Bill 96)

| Obligation | Rule (verify with the OQLF) |
|---|---|
| **Signs and commercial advertising** | French required. Since **June 1, 2025**, where a trademark in another language appears on **exterior signs** or signs visible from outside, **French must be markedly predominant** (much greater visual impact). Generic and descriptive words with a trademark must be in French |
| **Trademarks on products** | A recognized trademark may appear only in another language, but generic terms and descriptions must be in French. Products made before June 1, 2025 that don't comply may be sold until **June 1, 2027** |
| **Contracts of adhesion** | French version must be given **first** before the parties can choose another language (since June 1, 2023) |
| **Websites, catalogues, invoices, receipts, product information** | Must be available in French, at least as favourably as any other language |
| **Employees' rights** | Right to work in French; job offers, employment contracts and written communications in French; requiring another language for a job needs justification |
| **Francization** | Businesses with **25 or more employees** for six months must **register with the OQLF** (threshold lowered from 50 on **June 1, 2025**; firms reaching it later have 6 months), then analyse their linguistic situation; a **francization committee** is required at 100+ employees |
| **Business name** | Must be in French; a non-French specific element is allowed with a French generic term |

The OQLF handles complaints and can issue orders; courts can impose fines and injunctions.

## Other compliance checklists

**Consumer protection**: price display, cancellation rights, warranties, advertising rules
(Quebec Consumer Protection Act, provincial CPAs, FTC Act and state UDAP laws, UK CMA rules and
the Digital Markets, Competition and Consumers Act 2024, EU consumer directives). See
`consumer-law.md`.

**Privacy**: Quebec Law 25 requires a person in charge of personal information, policies and
incident registers in every business; PIPEDA, GDPR and state laws in `privacy-data.md`.

**Anti-spam (CASL, Canada)**: any **commercial electronic message** (email, text, social DM) needs
**consent** (express, or implied such as an existing business relationship: generally 2 years
after a purchase, 6 months after an inquiry), **identification** of the sender and a working
**unsubscribe** honoured within **10 business days**. Penalties up to **$1 million** per violation
for individuals and **$10 million** for businesses. The private right of action was never brought
into force. US **CAN-SPAM** is opt-out based (honour unsubscribes within 10 business days; per-email
penalties adjusted for inflation each year: check the FTC). UK **PECR** and EU ePrivacy rules
require consent for marketing emails to individuals, with a "soft opt-in" for existing customers.

**Accessibility:**

| Place | Law |
|---|---|
| **Ontario** | *Accessibility for Ontarians with Disabilities Act* (AODA): customer service, information and communications (websites to WCAG 2.0 AA for larger organizations), employment standards; periodic compliance reports for organizations with 20+ employees |
| **Federal Canada** | *Accessible Canada Act* (2019) for federally regulated organizations: plans, feedback processes and progress reports |
| **US** | **ADA** Title III (businesses open to the public; courts often apply it to websites, and lawsuits are frequent); Title II rule for state and local government websites (check current deadlines) |
| **EU** | **European Accessibility Act** (Directive 2019/882) applies since **28 June 2025** to many products and services (e-commerce, banking, e-books, transport ticketing, phones and computers). **Microenterprises providing services** (under 10 staff and up to EUR 2 million turnover) are exempt from the services rules |
| **UK** | Equality Act 2010 duty to make reasonable adjustments; public sector website regulations |

## Corporate transparency (beneficial ownership) registers

| Place | Rule |
|---|---|
| **Canada (CBCA)** | Federal corporations must keep a register of **individuals with significant control** (generally 25% or more of votes or value, or control in fact) and, since **January 22, 2024**, **file it with Corporations Canada**; part of it is **public** (name, address for service, how control is held) |
| **Quebec** | Since **March 31, 2023**, businesses registered with the REQ must declare their **ultimate beneficiaries**; names are searchable on the REQ |
| **Ontario, BC, others** | Private corporations must keep an internal ISC register (BC has a public registry in development: check) |
| **US** | The **Corporate Transparency Act** was narrowed by FinCEN: an interim rule (March 2025) and a **final rule effective August 14, 2026** exempt **all domestic companies and US persons**. Only certain **foreign** companies registered to do business in a state still report, and not about US-person owners. Some states have their own laws: check |
| **UK** | Companies keep a **PSC register** (people with significant control) filed at Companies House. **Identity verification** has been mandatory for new directors and PSCs since **18 November 2025**; existing ones had a 12-month transition ending around 17 November 2026. Filing without verification is an offence |
| **EU** | Anti-money-laundering directives require national beneficial ownership registers; after the CJEU's 2022 ruling (*WM and Sovim*, C-37/20 and C-601/20) **public access was curtailed** and access now generally requires a legitimate interest |

## Closing a business

1. **Decide with the owners** (resolution under the articles or shareholder agreement).
2. **Stop operations in order**: give employees statutory notice or pay (`employment-law.md`),
   end leases and contracts as they allow, collect receivables, sell assets.
3. **Pay creditors** and tax authorities. **Get tax clearance** before distributing money to
   shareholders: CRA **clearance certificate** (Income Tax Act s. 159) and Revenu Québec's
   equivalent; otherwise the person who distributes can be personally liable.
4. **Close accounts**: GST/HST and QST, payroll, CNESST or WSIB, business numbers.
5. **Dissolve** the entity: CBCA s. 210 (if no assets and liabilities) or liquidation; Quebec REQ
   dissolution or liquidation under the QBCA; provincial articles of dissolution; UK voluntary
   strike-off or liquidation; US state articles of dissolution.
6. **Keep records** for at least 6 years (Canada and UK tax rules) after closing.

If the business is insolvent, closing informally can expose directors; consider a licensed
insolvency trustee (Canada) or insolvency practitioner (UK), or bankruptcy counsel (US)
(`debt-bankruptcy.md`).

## When to get a lawyer, notary or accountant

Before buying or selling a business, bringing in a partner or investor, signing a commercial lease
or franchise agreement, giving a personal guarantee, or when the company may not pay its debts.
Low-cost help: business law clinics at law schools, the Chambre des notaires and Barreau referral
services in Quebec, the Law Society Referral Service in Ontario, SCORE and SBA resources in the US,
and the Business Support Helpline in England (`finding-help.md`).
