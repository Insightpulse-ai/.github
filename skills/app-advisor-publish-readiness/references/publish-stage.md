# Publish Stage Reference

This reference keeps the skill body short. Use it when a task needs the detailed
Partner Center and App Advisor publish-stage gates.

## App Advisor Interpretation

Microsoft App Advisor frames the marketplace journey as:

1. `Discover`
2. `Build`
3. `Publish`
4. `Grow`

For InsightPulseAI's internal advisor model, the operating discipline remains:

1. `Grow`
2. `Publish`
3. `Build`
4. `Discover`

The publish-stage skill should therefore:

- understand Microsoft's forward stage labels
- preserve the repo's reverse decision discipline
- avoid treating the App Advisor surface as certification or authority

## Commercial Readiness Gate

For transactable publication, treat these as hard prerequisites:

- Publisher agreement accepted
- Billing profile linked
- Tax profile submitted and validated
- Payout or payment profile configured
- Payout and tax profile assignment completed
- Required Partner Center role coverage present
- No unresolved enrollment blockers

Recommended normalized fields:

```yaml
partner_center:
  publisher_agreement_accepted: false
  billing_profile_linked: false
  tax_profile_status: missing # missing|pending_validation|complete|action_required
  payout_profile_status: missing # missing|configured|action_required
  profile_assignment_status: incomplete # incomplete|complete
  enrollment_blockers_count: 0
  owner_role_coverage: false
  tax_id_present: false
  commercial_readiness: blocked # blocked|ready|unknown
```

Interpretation rules:

- `pending_validation` means not yet publish-ready for transactable flows
- `billing_profile_linked = false` blocks commercial purchases and transactable readiness
- `owner_role_coverage = false` blocks tax or payout remediation
- `enrollment_blockers_count > 0` means the operator should return blockers, not a publish claim

## Packaging Readiness Gate

Track separately from commercial readiness:

- offer and plan metadata complete
- screenshots and logos present
- privacy, support, and terms URLs present
- security and compliance evidence attached where required
- fulfillment contract and webhook posture defined
- preview validation evidence captured
- approval evidence recorded

Do not treat packaging completeness as proof that Partner Center commercial gates are green.

## Automation Surface Matrix

Use this order of preference:

1. `Partner Center REST API`
   - primary automation surface for backend-safe publication workflows
2. `Repo-local backend/CLI/MCP-safe modules`
   - wrap REST calls, policy, approval, and logging here
3. `Archived .NET SDK`
   - reference-only; not a strategic dependency
4. `Community Java SDK / PowerShell`
   - optional helper tooling only; not production authority

Hard rules:

- never call Partner Center APIs from extension UI code
- keep billing, metering, payout, publish, and customer mutations approval-gated
- add correlation IDs and redact tokens, customer identifiers, and invoice data in logs

## Output Expectations

A valid publish-readiness response should always include:

- stage
- offer plane
- readiness verdict
- normalized commercial readiness fields
- packaging readiness summary
- blockers
- next actions
- no-mutation statement
