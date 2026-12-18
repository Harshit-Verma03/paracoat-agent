# Paracoat Procurement Demo

A local end-to-end demo of requesting supplier quotations and tracking the purchase. It uses a fictional pool of 288 suppliers across eight cities and twelve product categories. The pool includes both approved and unapproved suppliers to demonstrate eligibility rules.

## Run

Requires Python 3.9 or later. No packages are needed.

```sh
python3 app.py
```

Open http://127.0.0.1:8000 and chat with the procurement assistant. Describe the item and quantity, then add a city or requirements if needed. The assistant repeats the request for confirmation before preparing supplier drafts. If the delivery city is missing, it searches all cities and asks suppliers to confirm delivery coverage and freight.

## How the demo works

1. Tell the assistant what you need, such as “I need ten ergonomic chairs for the Bengaluru office.” It asks for the product or quantity if either is missing.
2. Confirm the request. Groq extracts the item, quantity, city and any stated requirements when configured; otherwise, an offline parser handles common requests. The app maps supported wording to supplier directory categories.
3. The app selects approved matching suppliers and creates a separate quotation email draft for each one.
4. Check the suppliers you want to contact. Preview drafts or ask the assistant to edit a named supplier’s email, then say “send these emails.”
5. Ask the assistant to “record a quote” to open the quote screen. Enter supplier quotes, compare totals, and save an order from a recorded quote.

If Groq is unavailable, an offline parser handles common requests. Unsupported products or products with no eligible vendors get a clear message; no emails are created. Email sending is simulated unless Gmail demo settings are configured. In Gmail demo mode every individually composed message is sent only to the configured demo inbox, with the intended vendor labeled in the subject and message. Vendor addresses are never used as actual recipients.

Use **Supplier pool** to search the fictional records by name, product, city and approval status. Use **Requests & quotes** to revisit RFQs and **Sent demo emails** to inspect the local outbox.

All records are fictional and stored in `paracoat_demo.sqlite3`. Enter supplier replies manually. Gmail delivery uses the configured demo inbox.

## Configure Groq

Copy `.env.example` to `.env`, add your Groq API key, and keep the `.env` file private (it is excluded from Git).

```sh
cp .env.example .env
python3 app.py
```

The default Groq model is `qwen/qwen3.8-27b`. You can set `GROQ_MODEL` in `.env` to another model available to your account. The model only interprets the request; vendor eligibility always comes from the approved supplier directory, and human approval is required before demo sending.

### Optional Gmail demo delivery

To deliver the vendor-specific test messages to your own inbox, set `GMAIL_DEMO_TO`, `GMAIL_SENDER`, `GOOGLE_CLIENT_ID`, and `GOOGLE_CLIENT_SECRET` in `.env`. Configure a Google OAuth web client with the redirect URI `http://127.0.0.1:8000/oauth/callback`, enable the Gmail API, and set `GOOGLE_CLIENT_ID` and `GOOGLE_CLIENT_SECRET` in `.env`. Keep the client secret private. Restart the app, choose **Connect Gmail**, and approve the `gmail.send` permission. The app routes every message exclusively to `GMAIL_DEMO_TO`; it never sends to supplier addresses. OAuth tokens are stored in the ignored local file `.gmail_token.json`. Without OAuth setup, sending records messages in the local outbox.

## To move toward production

Connect the approved supplier master data, company authentication, and Paracoat’s authorized email platform. Add inbound reply processing, audit logs, role-based approvals, and ERP/purchase-order integration. Keep approval before any real supplier email is sent.
