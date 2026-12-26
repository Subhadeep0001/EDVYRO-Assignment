
# Threat Model - College Student Login Portal
Name: Subhadeep Mondal

## 1. System Overview
This is a college portal where students login to see marks, attendance and notices. Users are Students, Teachers and Admin.

## 2. Data Flow Diagram
Student -> Login Page -> Server -> Database

Trust Boundary: Between Login Page and Server, because user data enters the system here.

## 3. STRIDE Threat Analysis
| Threat | Example | Risk |
|---|---|---|
| Spoofing | Using another student's password | High |
| Tampering | Changing marks in database | High |
| Repudiation | Student denies submitting assignment | Medium |
| Information Disclosure | Student personal data leak | High |
| Denial of Service | Portal down during form fillup | Medium |
| Elevation of Privilege | Student gets admin access | High |

## 4. Hardening Plan
- Strong password and OTP for login
- Encrypt passwords in database
- Only admin can change marks
- Regular database backup
- Limit login attempts to stop brute force


##DataFlow Diagram
```mermaid
flowchart LR
    Student --> LoginPage[Login Page]
    LoginPage --> Server
    Server --> Database
```
