# Control families and example evidence

Family names follow NIST SP 800-53 Rev. 5. Which controls apply, and at what depth, depends on your class. Use FedRAMP's official baseline workbook for the control list. The evidence examples below are typical, not exhaustive.

| ID | Family | Typical evidence |
|---|---|---|
| AC | Access Control | Role definitions, access review records, least-privilege configuration exports, remote access settings |
| AT | Awareness and Training | Training content, completion records, role-based training for administrators |
| AU | Audit and Accountability | Logging configuration, log retention settings, sample audit events, alert rules, time synchronization |
| CA | Assessment, Authorization and Monitoring | Assessment reports, POA&M, continuous monitoring plan, interconnection agreements |
| CM | Configuration Management | Baselines, change tickets, infrastructure as code repos, inventory exports, scan results |
| CP | Contingency Planning | Contingency plan, backup configuration and restore test results, recovery time evidence |
| IA | Identification and Authentication | MFA configuration, password and key policies, identity provider exports, service account inventory |
| IR | Incident Response | Incident response plan, tabletop reports, incident tickets, reporting contacts |
| MA | Maintenance | Maintenance procedures, remote maintenance controls, maintenance logs |
| MP | Media Protection | Media handling policy, encryption at rest settings, disposal records |
| PE | Physical and Environmental Protection | Inherited evidence from the hosting provider; office physical access records if in scope |
| PL | Planning | System security plan, rules of behavior, architecture documents |
| PS | Personnel Security | Screening policy, onboarding and offboarding checklists, access agreements |
| RA | Risk Assessment | Risk assessment, vulnerability scan reports, remediation timelines, threat model |
| SA | System and Services Acquisition | Secure development lifecycle, code scanning results, vendor and supplier requirements |
| SC | System and Communications Protection | Network diagrams, firewall and segmentation rules, TLS and cryptographic settings, key management |
| SI | System and Information Integrity | Patch records, malware protection, file integrity monitoring, alerting and response |
| SR | Supply Chain Risk Management | Supplier inventory, software bill of materials, vendor risk assessments |

## Evidence tips

- Prefer **automated, repeatable evidence** (configuration exports, scanner reports, pipeline logs) over screenshots.
- Record for each item: what it proves, the date collected, who collected it, and where it lives.
- Keep evidence in a private system; link to it from the tracker.
