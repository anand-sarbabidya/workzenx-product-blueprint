# B-1.4 Regional fiscal and financial requirement patterns

No final accounting module is specified. No regulatory compliance is claimed.

## Tax-system patterns

| Jurisdiction | Examined pattern | Status |
| --- | --- | --- |
| United Kingdom | Standard VAT 20%. Lodging notice distinguishes similar establishments and applies a long-stay reduced accommodation value from day 29 | Verified from official pages |
| Canada | GST/HST on short-term hotel-like accommodation, with exemptions. Rates differ by province. Nova Scotia HST 14% from 1 April 2025 | Verified |
| European Union | Member States may apply reduced rates of at least 5% to hotel and similar accommodation. Rates are not uniform | Verified as an EU option, not a Member State rate |
| Japan | Consumption tax standard rate 10% from 1 October 2019. Reduced 8% list does not include accommodation as a reduced food item | Verified for the national rate page. Municipal taxes not examined |
| Australia | Short-term commercial accommodation GST of one-eleventh of price. Long-term options. Holiday-apartment lease input-taxed | Verified from page updated 15 December 2022 |
| Singapore | GST 9% from 1 January 2024. Service charge included in the GST base. Invoice GST may be rounded to the nearest cent | Verified |
| United Arab Emirates | Standard VAT 5%. Hotel place of supply is where the service is performed, per an FTA-hosted translation | Rate verified from FTA FAQ. Decree translation partial |
| South Africa | Standard VAT 15%. Registration threshold change effective 1 April 2026 | Verified for the general VAT page |
| Kenya | VAT 16%. eTIMS invoice generation. VAT hotel definition includes several lodging forms. Tourism levy excluded from consideration under stated conditions | Page verified. Act PDF partial because of outstanding amendments |
| Bangladesh | FAQ states 15% standard VAT and 10% hotel supplementary duty, and also describes older reduced rates | Current hotel VAT unverified |
| India | Examined CBIC table shows 12% and 18% accommodation bands. Council release recommends later changes and says only notifications have legal force | Current enacted rate unverified |
| United States | NCSL reports state and local lodging or sales taxes on short-term rentals. Local taxes are omitted from its table | Partial. Not a rate inventory |
| Mexico | Local lodging taxes belong in the electronic-invoice complement | Complement verified. State rates not examined |
| Dubai | Fee text not retrieved | Unverified. No amount recorded |

## Inclusive and exclusive calculation

Singapore generally requires GST-inclusive public prices, with a stated exception for hotels that impose a service charge. Australia’s short-term instruction uses one-eleventh of the GST-inclusive price. Inclusive versus exclusive rules were not established for every jurisdiction.

## Invoicing, fiscal reporting, and interfaces

- Saudi Arabia: Phase 1 electronic generation from 4 December 2021; Phase 2 integration in notified waves; guideline describes XML clearance through FATOORA.
- Kenya: tax invoices serially numbered and generated from eTIMS; return and payment by the 20th of the following month.
- Mexico: CFDI complement for local lodging taxes.
- Bangladesh, India GST e-invoice, UAE e-invoice, and UK Making Tax Digital were not examined in this batch.

## Currency, payments, refunds

ISO 4217 provides currency codes and states that minor units may divide into 100 or 1000. The full minor-unit table was not downloaded. Bangladesh Bank documents domestic payment systems and named providers. Refund and reconciliation rules for gateways were not examined. PCI DSS full text remains `GAP-0003`.

## Software implication

Tax calculation, invoice content, and fiscal submission are jurisdiction configuration and, in some countries, government-interface problems. They are not yet specified as accounting modules.
