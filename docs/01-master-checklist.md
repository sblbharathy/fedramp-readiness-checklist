# Master checklist

Tick items as you go. Items marked **(verify)** are areas where rules are changing or sources disagree.

## Phase 0: Decide and scope
- [ ] Name an accountable executive and a program lead
- [ ] Decide type, class and path (`00-path-selection.md`)
- [ ] Confirm the first federal customer or sponsor and their data types
- [ ] Complete FIPS 199 impact categorization with the customer (verify who decides)
- [ ] Define the **authorization boundary**: every component that stores, processes or transmits federal data
- [ ] Draw data flow and network architecture diagrams, including every external connection
- [ ] List all external services you depend on and their own FedRAMP status
- [ ] Confirm the service is (or will be) listed in the FedRAMP Marketplace **(verify)**

## Phase 1: Prerequisites
- [ ] Hosting on infrastructure that already holds a suitable FedRAMP certification
- [ ] US-based support and data location requirements understood
- [ ] Personnel screening policy for staff with administrative access
- [ ] FIPS-validated cryptography in use where required
- [ ] Multi-factor authentication for all privileged and remote access
- [ ] Central logging with retention that meets the class requirements
- [ ] Vulnerability scanning covering operating systems, containers, web applications and databases

## Phase 2: Inventory and baselines
- [ ] Integrated inventory of hardware, software, services and data stores, kept current
- [ ] Hardened configuration baselines (for example CIS) for each component type
- [ ] Infrastructure as code for repeatable builds
- [ ] Approved software and dependency list; supply chain risk process (SR family)
- [ ] Network segmentation and boundary protections documented and tested

## Phase 3: Implement controls
Work family by family using `02-control-families.md` and track in `tracker/family-tracker.csv`.
- [ ] Access Control (AC)
- [ ] Awareness and Training (AT)
- [ ] Audit and Accountability (AU)
- [ ] Assessment, Authorization and Monitoring (CA)
- [ ] Configuration Management (CM)
- [ ] Contingency Planning (CP)
- [ ] Identification and Authentication (IA)
- [ ] Incident Response (IR)
- [ ] Maintenance (MA)
- [ ] Media Protection (MP)
- [ ] Physical and Environmental Protection (PE), inherited where possible
- [ ] Planning (PL)
- [ ] Personnel Security (PS)
- [ ] Risk Assessment (RA)
- [ ] System and Services Acquisition (SA)
- [ ] System and Communications Protection (SC)
- [ ] System and Information Integrity (SI)
- [ ] Supply Chain Risk Management (SR)
- [ ] Customer Responsibility Matrix drafted: what you do, what you inherit, what the customer does

## Phase 4: Documentation (see `03-package-documents.md`)
- [ ] System Security Plan (or the 20x equivalent: Key Security Indicator documentation / Security Decision Record) **(verify)**
- [ ] Policies and procedures for each control family
- [ ] Incident response, contingency and configuration management plans
- [ ] Rules of behavior, user guide and privacy documents
- [ ] Every document has an owner, version, review date and approval

## Phase 5: Test before the assessor does
- [ ] Internal control walkthrough with evidence for each control or indicator
- [ ] Vulnerability scans clean or documented with remediation dates
- [ ] Penetration test of the boundary and applications
- [ ] Tabletop incident response and a contingency plan test
- [ ] Plan of Action and Milestones (POA&M) created for every open finding
- [ ] Select an independent assessor recognized by FedRAMP **(verify)**

## Phase 6: Assessment and submission
- [ ] Assessment plan agreed with the assessor
- [ ] Assessment performed; findings reviewed
- [ ] Assessment report received; POA&M updated
- [ ] Submit through the required FedRAMP process; do not use a third party to apply on your behalf
- [ ] Respond to FedRAMP or agency review comments

## Phase 7: After certification
- [ ] Continuous monitoring schedule running (`04-continuous-monitoring.md`)
- [ ] Significant change notification process in place
- [ ] Incident reporting path tested
- [ ] Annual independent assessment scheduled
- [ ] Marketplace listing details kept current
