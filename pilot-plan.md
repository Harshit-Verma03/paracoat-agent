# Paracoat quotation agent | First draft

## What the demo does
Run `python3 demo.py "10 chairs in Bengaluru"`. The sample directory has four fictional suppliers. Two approved chair suppliers serve Bengaluru. The other records represent a desk supplier and an unapproved chair supplier. The script prepares two separate email previews. Try “5 desks in Bengaluru” for one draft or “10 chairs in Pune” for a procurement referral. No credentials are needed. The demo uses a limited input format and has no email connection.

## How I propose to build the pilot
1. **Agree on sourcing rules.** Procurement chooses one category, verifies vendor names, contacts, product coverage, locations and approval status, and names the employee who approves messages.
2. **Add conversational intake.** Connect Gemini or Groq through a server-side adapter. Store the API key in a secret or environment variable. Confirm account access, quota and company data rules before choosing the provider. Ask the model to return item, quantity, specifications, destination and required date as structured fields. Validate them and ask the requester to confirm missing or ambiguous details.
3. **Add review and tracking.** A web screen shows the confirmed request, eligible suppliers and individual email drafts. Store requests, approvals and send status in a database. Supplier eligibility comes from the directory. Log recipient or content edits and require approval of the revised draft.
4. **Connect a test mailbox.** Select Microsoft Graph or Gmail according to Paracoat’s mail platform. Send approved drafts individually with an RFQ reference. Record the message identifier, prevent duplicate sends and flag failures for review.
5. **Handle replies.** Start with staff recording responses. Later, match replies by reference, extract commercial terms and display total cost with tax and freight. Link each figure to its source and flag missing costs. Procurement selects the supplier.
6. **Decide whether to expand.** Verify missing details trigger questions, inactive suppliers are excluded, sends require approval and retries do not duplicate emails. Compare staff effort, corrections and supplier response coverage with the current process.

## First decision
Review the demo email wording and supplier matching rules. Then confirm the pilot category, approver and mailbox provider before connecting live services.
