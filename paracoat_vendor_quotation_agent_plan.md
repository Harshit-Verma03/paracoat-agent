Paracoat | Management proposal | 7 December 2026
# AI-assisted vendor quotation agent

## Executive summary
I propose that Paracoat build an AI-assisted procurement workflow that helps employees request supplier quotations. An employee describes the items and requirements once. The system creates a structured request for quotation (RFQ), finds suitable suppliers from Paracoat’s approved vendor list, drafts separate emails, and tracks responses. A person reviews and approves the supplier list and messages before sending. Supplier selection and purchase commitments follow Paracoat’s existing approval process.

## Example request and workflow
“Please request quotations for 10 adjustable office chairs for our Bengaluru office. Ask suppliers for unit price, taxes, delivery charges, warranty, and quotation validity.”

1. The employee enters a request in a secure web app or approved company chat.
2. The agent confirms the item, quantity, specifications, delivery location, and deadline. It asks questions when important information is missing.
3. The system matches the request to active, approved suppliers by category, location, and purchasing rules, and explains why each supplier qualifies.
4. The agent prepares a separate email for each supplier with consistent requirements and questions.
5. An authorized employee reviews suppliers, recipients, and full email text and approves sending.
6. The system records delivery, tracks replies, and can prepare reminders. Later versions can extract quote details, flag gaps, and compare responses with links to their sources.
7. An authorized employee decides how to proceed under Paracoat’s purchasing approval process.

## Recommended releases

### Release 1 - Prepare and send RFQs
- Verified supplier directory with contacts, categories, locations, and active or approved status.
- Plain-language requests, clarification questions, and editable structured RFQs.
- Explainable supplier matching and authorized review of the supplier list.
- Supplier-specific email drafts with approval required before sending.
- Approval and send history, delivery failures, deadlines, and follow-up status. Replies may be recorded manually at first.

### Release 2 - Receive and compare quotes
- Connect a designated procurement mailbox and link replies and attachments to the correct RFQ.
- Process common PDF, spreadsheet, and document formats after security checks.
- Extract price, currency, taxes, delivery, lead time, warranty, validity, payment terms, and exclusions.
- Link each extracted detail to its source, flag uncertainty, and present a comparison for human review.

### Release 3 - Integrate and expand
- Connect Paracoat’s procurement or finance system where useful and approved.
- Add policy-based approval routing, budget checks, categories, and reporting.
- Expand automation after reviewing pilot results and obtaining policy approval.

## Technology required
- Secure web application for requests, reviews, approvals, tracking, and quote comparison.
- Backend service and relational database for users, suppliers, RFQs, approvals, and quote records. PostgreSQL or Paracoat’s existing managed database are options.
- Approved AI model for understanding requests, drafting emails, and helping extract quote terms. A controlled service validates its output.
- Email integration through Microsoft Graph or Gmail API, depending on Paracoat’s email platform, using a designated mailbox and restricted permissions.
- Workflow service or job queue for approvals, sending, reminders, retries, and reply processing.
- Encrypted document storage, malware scanning, company sign-in, access controls, secure credentials, audit records, and monitoring.

## AI responsibilities and controls
AI handles language tasks such as understanding requests, drafting messages, and identifying possible quote details. Software rules decide which suppliers qualify, who can approve, and whether an email can be sent. The AI does not select a supplier or commit Paracoat to a purchase.

- Use Paracoat’s supplier directory as the source of truth. The agent must not invent vendors or contacts.
- Ask for missing specifications instead of guessing. Require employee approval before sending in the initial release.
- Keep each supplier’s identity and commercial terms private from other suppliers.
- Link extracted quote details to sources and send unclear or conflicting information for review.
- Use company sign-in, least-privilege access, encryption, retention rules, and audit history.
- Treat supplier emails and attachments as untrusted content. Scan files and prevent embedded instructions from changing system behavior.
- Provide a manual path for failed sends, unmatched replies, unreadable files, or AI service outages.

## Implementation plan

### Phase 1 - Discovery
Confirm Paracoat’s email, cloud, identity, supplier data, procurement process, approval rules, and data handling requirements. Choose the pilot category and location, verify suppliers, and agree on an RFQ template.

### Phase 2 - Pilot
Build request intake, clarification, supplier matching, email drafts, human review, approved sending, and audit records. Start with one category, one location, a small user group, and verified suppliers. Staff can record replies manually.

### Phase 3 - Quote handling
Connect supplier replies, process common quote documents, extract terms with source links, and provide comparison and exception review. Check accuracy with human-reviewed examples.

### Phase 4 - Expansion
Integrate with procurement or finance systems where useful. Add categories and reporting based on pilot results and Paracoat’s policies.

## Team and ongoing ownership
The work needs a Procurement owner, a supplier directory owner, engineering support for the application and integrations, an AI or platform specialist, and review from IT/Security and Finance. Assign ongoing owners for supplier data, email templates, approval rules, AI changes, support, and incidents.

## Measuring the pilot
Set a baseline and measure time from request to approved RFQ, eligible supplier coverage, supplier response rate, email corrections, send failures, bounces, duplicate sends, policy exceptions, quote extraction accuracy, user feedback, procurement effort, and security or privacy incidents. Consider savings alongside response quality, speed, policy compliance, and data accuracy.

## Decisions needed
1. Which category and location should be piloted?
2. Where is Paracoat’s approved supplier directory, and who maintains it?
3. Which email, cloud, identity, and purchasing systems does Paracoat use?
4. Who can request, approve, send, and make the final purchase decision?
5. What information can the approved AI service process, and what records must be retained?

## Recommended next step
I recommend a discovery meeting with Procurement, IT/Security, and Finance to confirm the pilot, supplier list, mailbox, approver, and data rules.
