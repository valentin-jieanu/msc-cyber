# Unit 7 – Security Risk Assessment Report

Launch into Computing · formative activity, December 2026. Scenario: cloud file sharing in a 250-person engineering consultancy, built on the tutor's report template.

Files: [Word](2026-12-07_security-risk-assessment-report.docx) · [PDF](2026-12-07_security-risk-assessment-report.pdf)

## 1. Executive Summary

This report assesses the security risks of a cloud storage application used by a 250-person engineering consultancy. It rates five threats by likelihood and impact, using a qualitative scale adapted from NIST SP 800-30 (NIST, 2012), and recommends three controls. The highest risks come from stolen credentials and over-shared files, not from the provider's platform.

## 2. System Overview

Staff use a software-as-a-service platform, comparable to Dropbox Business, through browsers, sync clients and mobile apps. Files sync to laptops and phones, and users share folders with clients through external links. Sign-in uses the company's identity provider, but some legacy accounts still use local passwords. The provider secures the infrastructure; the company owns identities, sharing settings and endpoints. The data includes client intellectual property and employee records, so a breach has contractual and UK GDPR consequences.

## 3. Identified Threats and Vulnerabilities

| # | Threat | Vulnerability | Likelihood | Impact | Risk |
|---|---|---|---|---|---|
| 1 | Credential phishing | Legacy accounts without MFA or conditional access; DMARC not enforced, so internal senders can be spoofed | High | High | **High** |
| 2 | Over-sharing and insider misuse | "Anyone with the link" sharing on by default; no access recertification, so privileges accumulate (RBAC drift) | High | High | **High** |
| 3 | Malware and ransomware through sync | No sandboxing of shared files before sync; encrypted files sync back to the cloud without immutable versioning | Medium | High | **High** |
| 4 | Data loss from lost devices or stolen sessions | Sync cache without full-disk encryption or MDM; long-lived OAuth tokens that cannot be revoked remotely | Medium | Medium | **Medium** |
| 5 | Account takeover through password reset | Reset by email or SMS OTP, open to SIM swapping and mailbox compromise; no FIDO2/passkey recovery | Low | High | **Medium** |

Phishing ranks highest because one stolen password exposes everything the user can see. Nielson (2023) argues that such failures follow predictable human biases, so controls must tolerate user error rather than rely on training alone.

## 4. Recommendations

1. **Phishing-resistant MFA (risks 1, 5).** Enforce FIDO2 keys or passkeys for sign-in and password reset, retire password-only accounts and enforce DMARC. MFA applies defence in depth: a stolen password alone no longer grants access (Nielson, 2023).
2. **Least-privilege sharing (risks 1, 2).** Disable public links, expire external links after 30 days, grant access by project group, and review access quarterly and on role changes. This limits what a compromised account or insider can reach (Nielson, 2023).
3. **Encryption and malware defence (risks 3, 4).** Encrypt synced devices, enforce MDM with remote wipe and token revocation, sandbox shared files before sync, and keep immutable version history. Encryption protects confidentiality but not integrity (Nielson, 2023), so ransomware recovery depends on versions and backups.

## 5. Conclusion

The main risks lie in how people and accounts use the cloud storage, not in the platform itself. The three controls reduce the likelihood of the high-rated risks and limit the impact of the rest, protecting client trust and UK GDPR compliance at modest cost.

## References

NIST (2012) *Guide for conducting risk assessments*. NIST Special Publication 800-30 Revision 1. Gaithersburg, MD: National Institute of Standards and Technology. Available at: https://doi.org/10.6028/NIST.SP.800-30r1 (Accessed: 7 December 2026).

Nielson, S.J. (2023) *Discovering cybersecurity: a technical introduction for the absolute beginner*. Berkeley, CA: Apress.
