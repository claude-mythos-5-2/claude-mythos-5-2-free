# claude-mythos-5-2

Research harness and policy reference for Anthropic's verified `claude-mythos-5-2` deployment track serving Cyber Verification and Life Sciences partner organizations.

<img width="1200" height="731" alt="images1_03efd6" src="https://github.com/user-attachments/assets/76c74835-8a83-4ee8-b818-70bc7efef5df" />
<img width="1271" height="885" alt="images2_87bba9" src="https://github.com/user-attachments/assets/4575d7e1-f8db-4926-aeb1-18760a0033c4" />

*Verified workspace overview*

---

### Cyber & Life Sciences Evaluations

- **CyScenarioBench**: `76.3%` end-to-end defensive scenario completion.
- **CVE Rediscovery**: `89.6%` audit recall across curated vulnerability suites.
- **Terminal-Bench-Science**: `75.3%` scientific workflow execution alongside `85.1%` 24-hour de novo protein binder design.

<img width="1169" height="1380" alt="images3_d72718" src="https://github.com/user-attachments/assets/aab96ad1-1356-4aef-b561-1ff524c6081f" />
<img width="559" height="395" alt="images4_c05371" src="https://github.com/user-attachments/assets/27fcb68e-1532-463f-8b6e-3eafa090b1a5" />

---

### Parity Specs & Retention Policy

Shares the underlying `1M`-token context window, `128K` output ceiling, and `$8/$40` MTok rate schedule with Fable 5.2 under Anthropic's 30-day verified-organization retention guardrail (`configs/program_gate.toml`).

<img width="697" height="342" alt="images5_f8d347" src="https://github.com/user-attachments/assets/912171c1-0125-44e7-b1fe-a853b89c9d93" />

---

### Policy Validator (`mythos_eval/`)

Verify local organization gate settings and token ceilings using `mythos_eval/policy.py`.

<img width="352" height="197" alt="images6_99ddb6" src="https://github.com/user-attachments/assets/877c5eb2-c66c-49af-9765-92ff2dcbb7a0" />
