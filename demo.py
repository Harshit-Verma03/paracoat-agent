"""Command-line preview for the Paracoat procurement demo.

For the full approval and demo outbox workflow, run `python3 app.py`.
"""
import sys
import app


def draft(request):
    parsed = app.parse_request(request)
    missing = [name for key, name in (("qty", "quantity"), ("item", "product")) if not parsed.get(key)]
    if missing:
        return "Please specify the " + " and ".join(missing) + "."
    vendors = app.matches(parsed)
    if not vendors:
        return f"No approved demo vendors match {parsed['item']}" + (f" in {parsed['city']}" if parsed.get("city") else "") + ". No email drafts created."
    lines = [f"{len(vendors)} vendor-specific email previews (not sent):"]
    for vendor in vendors:
        lines.extend([
            "", "---", f"To: {vendor['email']}", f"Supplier: {vendor['name']}",
            f"Subject: Quotation request | {parsed['qty']} {parsed['item']}",
            "", app.quotation_body(vendor['name'], parsed),
        ])
    return "\n".join(lines)


if __name__ == "__main__":
    app.init_db()
    print(draft(" ".join(sys.argv[1:]) or "I want to buy 10 chairs"))
