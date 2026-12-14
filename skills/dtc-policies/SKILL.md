---
name: dtc-policies
description: Cross-brand Shopify DTC store policy & legal compliance skill. Covers dual-layer policy design (PDP trust copy vs. full legal page), four-pillar policy separation, US FTC/Magnuson-Moss warranty compliance, and anti-abuse chargeback defense.
scope: generic
version: "1.0"
updated: 2026-12-14
---

# Shopify DTC Store Policies & Compliance Playbook

This skill provides a reusable framework for designing, auditing, and maintaining customer-facing store policies on high-ticket or made-to-order Shopify DTC storefronts.

## 1. Four-Pillar Policy Architecture (Zero Overlap)

Keep store policies cleanly separated so customers and support teams never face conflicting rules:

| Policy | Scope & Responsibility | Typical Boundary |
|---|---|---|
| **Return & Cancellation Policy** | Pre-production cancellation window, post-cutoff adjustment fees, carrier/merchant errors upon delivery, non-custom returns | Delivery errors within initial window (e.g., 30 days) with merchant-paid standard shipping |
| **Shipping & Fulfillment Upgrade** | Processing/transit timelines, carriers, PO Box rules, transit loss/delay/damage, optional priority handling upgrades | Fulfillment & transit issues only; never promise measurement remakes inside shipping add-ons |
| **Measurement / Fit Protection** | Optional paid coverage for customer self-measurement errors on custom items | Strict dimension thresholds, photo verification, retail-price upgrade diffs, lifetime household caps |
| **Product Warranty** | Post-delivery manufacturing defects in materials and workmanship | Separates soft/fabric goods (longer or lifetime coverage) from mechanical/motorized items (shorter fixed term) |

## 2. Dual-Layer Copy Strategy (Conversion vs. Legal)

1. **PDP / Cart Layer (Conversion-First)**:
   - Write from the customer's perspective with warm, plain-English reassurance.
   - Avoid walls of legal exclusions on product pages; keep only a concise 1-line summary and a direct link to the full policy page (required for US FTC pre-sale availability).
2. **Dedicated Policy Page Layer (Defense-First)**:
   - Include effective date, legal entity name, exact definitions, claim verification steps, and cross-policy routing links.
   - Never copy competitor phrasing verbatim; rewrite structure and value propositions around the brand's own manufacturing workflow.

## 3. US Warranty & Consumer Compliance Checklist

When drafting or auditing a US-facing warranty (`Magnuson-Moss Warranty Act` / FTC rules):

- **Define "Lifetime"**: State explicitly what "lifetime" means (e.g., *for as long as the original purchaser owns the product*).
- **Never use "Full" on a Limited Warranty**: Avoid marketing phrases like *"Full Protection"* or *"Full Warranty"* when exclusions or customer-paid shipping apply.
- **Implied Warranties**: Do not claim to *"supersede all other warranties"* without qualification; limit implied warranties in duration to the written warranty period and include state-specific rights disclosures.
- **Cost Transparency**: Separate *"materials and labor at no charge"* from customer-paid shipping, removal, and reinstallation costs; avoid contradictory *"completely free"* phrasing.
- **Defect Boundaries**: Define manufacturing defects as flaws present when leaving the workroom, and list natural material characteristics (e.g., weave slubs, dye-lot variance, tolerance ranges) as non-defects.
- **Fallback Remedy & Coverage Clock**: State whether repaired/replaced items continue the original warranty clock (no reset), and provide a refund fallback if repair/replacement is not possible.

## 4. Anti-Abuse & Chargeback Defense Rules

- **Production Cutoff**: Define a clear review window (e.g., hours after order placement) after which cancellation/modification fees apply and optional protection fees become non-refundable.
- **Upgrade Pricing**: Specify that size-upgrade price differences are calculated on **regular retail price** without promo stacking.
- **Household Caps**: Enforce lifetime limits across shipping address, account, email, phone, and billing details.
- **Original Item Disposition**: Retain the right to require return (with prepaid label), charitable donation receipt, or customer disposal before shipping a replacement.
- **Commercial / Trade Orders**: Do not leave commercial use unaddressed; direct commercial/trade buyers to confirm project-specific terms in writing, with a defined default cap if unconfirmed.

## 5. Delivery & Approval Gate

- Provide **US English** customer-facing copy ready for Shopify Pages, paired with a **concise internal summary** highlighting risks and cross-policy impacts.
- Never publish or overwrite live storefront policy pages without explicit user confirmation.
