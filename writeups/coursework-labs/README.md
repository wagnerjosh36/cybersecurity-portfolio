# Coursework Lab Notes

These summaries describe hands-on coursework completed in guided NETLAB/NDG environments. They are learning records, not independent assessments of real organizations. Lab instructions, versions, and topology may vary.

## Security operations

### Vulnerability assessment - NDG Security+ v4, Lab 06: Vulnerability Checks with OpenVAS
**Objective:** Practice configuring and running a vulnerability scan in a designated lab network.  
**Work:** Set up the scanner target and scan task, reviewed findings, and considered how severity, affected services, and remediation guidance inform prioritization.  
**Takeaway:** A scanner finding needs validation and context; severity alone does not establish business risk.  
**Evidence to add:** Redacted scan summary, scope and date, selected finding analysis, and remediation rationale. Do not include vulnerable public IPs or credentials.

### Network detection - NDG CySA+, Lab 19: Creating Rules and Testing Snort IDS
**Objective:** Learn how IDS rules describe traffic patterns and how alerts are validated.  
**Work:** Created or reviewed a Snort rule in the lab and observed its behavior against provided traffic.  
**Takeaway:** Rule syntax, direction, protocol, and content conditions affect what is detected; test results need packet and environment context.  
**Evidence to add:** A self-authored sanitized rule, a brief explanation of each field, and a redacted alert screenshot if permitted by course policy.

### Network monitoring - NDG CySA+, Lab 20: Network Intrusion Detection with OSSIM
**Objective:** Explore how network alerts and event information appear in a security monitoring platform.  
**Work:** Followed the lab workflow to review alerts and associated event context.  
**Takeaway:** Analysts need to correlate related events and distinguish noteworthy activity from noise before escalating.

### Host hardening - NDG CySA+, Lab 07
**Objective:** Apply foundational host security controls in a lab environment.  
**Takeaway:** Hardening is a series of measurable configuration choices; document the baseline, change, and validation result for each control.

### Log review - NDG CySA+, Lab 09: Working with Log Data
**Objective:** Inspect log data and use it to identify relevant activity.  
**Takeaway:** A useful investigation records timestamps, sources, filters, and interpretation so another analyst can reproduce the review.

### Incident response - NDG CySA+, Lab 17: Incident Response Procedures
**Objective:** Practice following an organized response process.  
**Takeaway:** Preserve evidence, record decisions, assign roles, and keep response actions tied to the incident scope.

## Digital forensics

### Forensic imaging - NDG Forensics v2, Lab 01: Creating a Forensic Image
**Objective:** Create a forensic image in the provided training environment.  
**Takeaway:** Acquisition procedure, source identification, verification, and documentation support the reliability of later analysis.

### Chain of custody - NDG Forensics v2, Lab 21
**Objective:** Practice documenting evidence handling.  
**Takeaway:** Record who handled evidence, when, why, and how; keep identifiers and integrity checks with the record.

### Memory forensics - NDG CySA+, Lab 10: Memory Forensic Analysis
**Objective:** Examine a memory-forensics workflow in a guided case.  
**Takeaway:** Volatile data can reveal process and session context, but conclusions depend on acquisition quality and tool interpretation.

### Deleted data recovery - NDG Security+ v4, Lab 25: Using Autopsy for Forensics and Lost Data Recovery
**Objective:** Use Autopsy to examine provided evidence and locate recoverable files.  
**Takeaway:** Recovery findings need to be tied to the evidence source and documented with appropriate chain-of-custody care.

## Additional system and networking labs

- Security+ v4 Lab 05: Analyzing Types of Attacks and Mitigation Techniques
- Security+ v4 Lab 07: Performing Active Reconnaissance
- Security+ v4 Lab 08: Identifying and Analyzing NIDS/HIDS Alerts
- Security+ v4 Lab 09: Virtualization and Group Policy Objects
- Security+ v4 Lab 12: Setting Up a Load Balancer
- Security+ v4 Lab 24: Performing Backups
- Security+ v4 Lab 20: Linux Account Management
- CySA+ labs listed above

For each lab, add a separate note with the environment and date, task performed, issue encountered, troubleshooting steps, result, and one improvement you would make next time. Include only screenshots and artifacts you are permitted to share; remove personal identifiers and course answer keys.
