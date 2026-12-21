# B-1.2 — Software category relationship map

Status: Discovery map only. Not a workzenX taxonomy.

Relationships are associative. Parent links in `software_categories.csv` are optional and incomplete by design.

```mermaid
flowchart TB
  subgraph CoreStay["Core stay and distribution"]
    PMS[CAT-001 PMS]
    CRS[CAT-002 CRS]
    CH[CAT-003 Channel Managers]
    ATTR[CAT-004 Content Attribute Modeling]
    BE[CAT-005 Booking Engines]
    INT[CAT-036 Hospitality Integration Platforms]
  end

  subgraph Commercial["Commercial optimization"]
    RMS[CAT-006 RMS]
    MI[CAT-007 Market Intelligence]
    PAR[CAT-008 Rate Parity]
    UP[CAT-009 Upselling]
    BI[CAT-033 Hospitality BI]
  end

  subgraph Guest["Guest relationship and journey"]
    CRM[CAT-010 Hospitality CRM]
    LOY[CAT-011 Loyalty]
    REP[CAT-012 Reputation Feedback]
    MSG[CAT-013 Messaging Contactless]
    KEY[CAT-014 Digital Key]
    IPTV[CAT-053 IPTV]
    WIFI[CAT-054 Guest Wi-Fi]
  end

  subgraph Ops["On-property operations"]
    HK[CAT-015 Housekeeping]
    MAIN[CAT-016 Hotel CMMS]
    COLLAB[CAT-017 Staff Collaboration]
    CONC[CAT-018 Concierge]
    SPA[CAT-019 Spa]
    POS[CAT-020 POS]
    SEM[CAT-021 Sales and Events]
    GOLF[CAT-022 Golf Leisure]
    CLUB[CAT-023 Membership Club]
    PARK[CAT-024 Parking]
    EMS[CAT-025 Energy]
    SUS[CAT-026 Sustainability]
    ALERT[CAT-027 Staff Alert]
  end

  subgraph FinancePay["Finance and payments"]
    PAY[CAT-028 Payments]
    ACCT[CAT-029 Hotel Accounting]
    BUD[CAT-030 Budgeting Forecasting]
    PROC[CAT-031 Procurement]
  end

  subgraph Workforce["Workforce"]
    HWFM[CAT-032 Hospitality WFM]
    HCM[CAT-039 HCM HRIS]
    PAYR[CAT-040 Payroll]
    WFM[CAT-041 Horizontal WFM]
    TNA[CAT-042 Time and Attendance]
    LMS[CAT-050 LMS]
  end

  subgraph Horizontal["Horizontal enterprise"]
    ERP[CAT-037 ERP]
    HCRM[CAT-038 Horizontal CRM]
    SCM[CAT-047 SCM WMS]
    EAM[CAT-046 EAM CMMS]
    EXP[CAT-045 Expense]
    BPM[CAT-043 BPM]
    PM[CAT-044 Project Work Mgmt]
    IAM[CAT-048 IAM]
    IPAAS[CAT-049 iPaaS]
  end

  subgraph Acquire["Acquisition tech"]
    CMS[CAT-051 Hotel CMS]
    META[CAT-052 Metasearch Ad Tech]
    RFP[CAT-055 Group RFP Meetings Intel]
  end

  PMS --- CRS
  PMS --- BE
  PMS --- CH
  CH --- ATTR
  PMS --- INT
  CRS --- CH
  BE --- CMS
  RMS --- MI
  RMS --- PAR
  RMS --- BI
  UP --- MSG
  CRM --- LOY
  CRM --- REP
  MSG --- KEY
  PMS --- HK
  HK --- COLLAB
  MAIN --- EAM
  SPA --- POS
  SEM --- RFP
  GOLF --- SPA
  PAY --- PMS
  PAY --- POS
  ACCT --- ERP
  PROC --- SCM
  HWFM --- WFM
  HWFM --- TNA
  HCM --- PAYR
  HCM --- LMS
  COLLAB --- BPM
  COLLAB --- PM
  INT --- IPAAS
  KEY --- IAM
  META --- BE
```

## Notable non-hierarchical overlaps

| Cluster | Categories | Investigation note |
| --- | --- | --- |
| Distribution stack | CAT-002, CAT-003, CAT-004, CAT-005 | Do not merge; packaging differs by vendor |
| Pricing intelligence | CAT-006, CAT-007, CAT-008, CAT-033 | Feature bleed is common |
| Guest digital arrival | CAT-013, CAT-014, CAT-009 | Often bundled commercially |
| Maintenance | CAT-016, CAT-046 | Hospitality CMMS vs enterprise EAM |
| Labor | CAT-032, CAT-041, CAT-042, CAT-040 | Vertical pack vs horizontal suite |
| Integration | CAT-036, CAT-049 | Hospitality-native platform vs generic iPaaS |
