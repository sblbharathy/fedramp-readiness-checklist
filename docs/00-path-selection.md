# Choosing your path

*Verify everything on this page at fedramp.gov. The rules were reorganized in 2026 and some third-party summaries disagree on numbers.*

## What changed in 2026

- FedRAMP published the **Consolidated Rules for 2026 (CR26)** on 2026-06-24. They are machine-readable and apply through 2028-12-31 per FedRAMP's notice.
- "FedRAMP Authorization" is now **FedRAMP Certification**. The old Low / Moderate / High impact levels map to **Certification Classes B / C / D**, and **Class A** is a new entry tier on the 20x path.
- There are two certification **types**: **Rev5** (NIST SP 800-53 Rev. 5 control baselines, assessed by an independent assessor) and **20x** (Key Security Indicators with automated evidence).
- There are two **paths**: **Program** (FedRAMP certifies directly) and **Agency** (an agency sponsors).
- You must be listed in the **FedRAMP Marketplace** before applying, and FedRAMP rules say you may not use a third party to apply for you.
- Third-party summaries report Rev5 baselines of 156 (Low), 323 (Moderate) and 410 (High) controls, and that new Rev5 certification applications close on 2027-06-11. Confirm both on fedramp.gov.

## Classes at a glance

| Class | Rough equivalent | Typical use | Paths available (verify) |
|---|---|---|---|
| A | New entry tier | Pilots, testing, low-risk data | 20x |
| B | Low | Low-impact data | 20x, Rev5 |
| C | Moderate | Most enterprise SaaS | 20x, Rev5 |
| D | High | High-impact data | Rev5 (20x pilot for High reported as planned) |

## Decision guide

1. **What data will federal customers put in your service?** That sets the class. Agencies make the final impact decision.
2. **Do you already hold SOC 2 Type II, GovRAMP or a Rev5 package?** These can help with Class A prerequisites and with evidence reuse (verify the current rule).
3. **Do you have an agency sponsor?** Rev5 traditionally needs one; 20x Program does not.
4. **Do you run your own infrastructure at High impact?** Rev5 / Class D is likely your route today.
5. **Do you have mature automation (infrastructure as code, continuous scanning, central logging)?** 20x rewards this.

## Decision record (fill in)

- Target class: ______
- Type (Rev5 / 20x): ______
- Path (Program / Agency): ______
- Sponsor (if any): ______
- Target submission date: ______
- Accountable executive: ______
