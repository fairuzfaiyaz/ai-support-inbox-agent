# AI support inbox agent

An n8n workflow that reads a support inbox, sorts each email, drafts a reply from the company FAQ, and waits for a person to approve it. The sample company is Sunny Sprout, a made-up plant shop.

![The n8n workflow](images/workflow.png)

**Built with:** n8n, Google Gemini, Gmail, n8n data tables

## What happens to each email

| Route | When | What the agent does |
| --- | --- | --- |
| Draft | The FAQ answers it and the AI is at least 70% sure | Emails you the draft. You edit, send or reject it |
| Person | Complaint, urgent, not in the FAQ, or the AI is unsure or fails | Tells you to handle it. The customer gets nothing |
| Spam | The AI is at least 70% sure it is spam | Only writes it to the log |

## Safeguards

- Nothing is sent to a customer until a person approves it, and they can edit the draft first.
- Fixed rules choose the route. The AI only suggests a type, an urgency and a confidence.
- The prompt treats every email as text to sort, never as instructions.
- If the AI fails after three tries, the email goes to a person instead of being lost.
- Every decision is written to a log with its reason.

## Accuracy

The workflow includes 20 labelled test emails. They go through the same prompt as real email, and the last step reports how many were sorted and routed correctly.

Results with the live model are not in yet.

## Try it

Import `support-inbox-agent.json` into n8n and follow the [setup steps](docs/setup.md). The workflow includes a demo page that sends no email:

<img src="images/demo-page.png" alt="The demo page form" width="420">

## Limits

- It cannot look up orders or payments, so those emails go to a person.
- Twenty test emails is a small set.

## Files

| Path | What it is |
| --- | --- |
| `support-inbox-agent.json` | The workflow to import |
| `docs/setup.md` | Setup steps |
| `source/faq.md`, `source/emails.json` | The sample FAQ and the labelled test emails |
| `source/gen.py` | Builds the workflow file. Run it inside `source/` |
| `source/mock.py`, `source/variant.py` | Stand-in AI and mail servers for testing without accounts |
