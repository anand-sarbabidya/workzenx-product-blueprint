# B-1.4 Localization requirements inventory

Canonical rows: [data/localization_requirements.csv](../data/localization_requirements.csv). No technical implementation is selected.

| ID | Topic | Finding | Shared configuration or specialized |
| --- | --- | --- | --- |
| LOC-0001 | Languages | Official texts examined in Bangla, Japanese, Spanish, and Portuguese. A statute language is not automatically a software-language mandate | Language packs as configuration; legal language duties need specialist review |
| LOC-0002 | Right-to-left | RTL scripts need explicit direction. Arabic governs the Saudi regulation | Specialized presentation if RTL languages are offered |
| LOC-0003 | Time zones and daylight saving | IANA database changes when political bodies change offsets or DST | Shared configuration using maintained time-zone data |
| LOC-0004 | Currency precision | ISO 4217 covers codes and minor units of 100 or 1000 | Shared configuration after the minor-unit table is loaded |
| LOC-0005 | Weekends and holidays | Bangladesh weekly holiday is not a universal weekend. US federal overtime is not a weekend premium | Calendar configuration; holiday lists still missing |
| LOC-0006 | Address formats | Not examined | Insufficient evidence |
| LOC-0007 | Telephone numbers | E.164 is the international plan | Shared international format; national plans later |
| LOC-0008 | Identity documents | Passport and foreigner particulars differ by Japan, Bangladesh, and India sources | Specialized capture by jurisdiction |
| LOC-0009 | Invoice templates | Kenya eTIMS, Saudi XML clearance, Mexico lodging-tax complement, Singapore cent rounding | Specialized fiscal packages or integrations |
| LOC-0010 | Tax display | Singapore inclusive-price rule with a service-charge exception; Australia one-eleventh | Jurisdiction tax-display configuration |
| LOC-0011 | Measurement units | Not examined | Insufficient evidence |
| LOC-0012 | Terminology | Lodging terms differ by jurisdiction | Terminology packs |
| LOC-0013 | Regional workflows | Reporting, tax, and working-time workflows differ | Shared workflow configuration plus some government interfaces |
| LOC-0014 | Numbering | Kenya serial invoices from eTIMS examined | Specialized where mandated |

Shared configuration appears plausible for language selection, time zone, currency code, and terminology labels. Specialized packages, rules, or integrations appear more likely for fiscal invoicing, guest-report submission, identity-document capture, and RTL presentation. That distinction is a research observation, not an architecture decision.
