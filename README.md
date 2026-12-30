![AI support inbox agent](images/cover.svg)

# AI support inbox agent

An n8n workflow that reads a support inbox, sorts each email, drafts a reply from the company FAQ, and waits for a person to approve it. The sample company is Sunny Sprout, a made-up plant shop.

[![Watch the 76-second demo video](images/demo-video.png)](images/demo.mp4)

*Click the picture to watch the 76-second demo.*

**Built with:** n8n, Google Gemini, Gmail, n8n data tables

## How it works

![How each email is handled](images/how-it-works.svg)

| Route | When | What the agent does |
| --- | --- | --- |
| Draft | The FAQ answers it and the AI is at least 70% sure | Emails you the draft. You edit, send or reject it |
| Person | Complaint, urgent, needs staff to act, not in the FAQ, or the AI is unsure or fails | Tells you to handle it. The customer gets nothing |
| Spam | The AI is at least 70% sure it is spam | Only writes it to the log |

This is the whole workflow in n8n:

![The n8n workflow](images/workflow.png)

[Read how each step works](docs/how-it-works.md), with examples.

## Safeguards

- Nothing is sent to a customer until a person approves it, and they can edit the draft first.
- Fixed rules choose the route. The AI only suggests a type, an urgency and a confidence.
- The prompt treats every email as text to sort, never as instructions.
- If the AI fails after three tries, the email goes to a person instead of being lost.
- Every decision is written to a log with its reason.

## Accuracy

The workflow includes 30 labelled test emails. They go through the same prompt as real email, and the last step reports how many were sorted and routed correctly.

![Test results before and after one fix](images/results.svg)

| Run on 30 December 2026 (Gemini 3.5 Flash-Lite) | Right type | Right route | Tricky emails sent to a person |
| --- | --- | --- | --- |
| First version, 20 emails | 19 of 20 | 18 of 20 | 6 of 8 |
| After the fix, 30 emails | 30 of 30 | 29 of 30 | 12 of 12 |
| Of those, the 10 new emails | 10 of 10 | 10 of 10 | 4 of 4 |

The first version drafted replies to a cancellation and a damaged-plant claim, which need staff to act. The fix makes the AI flag those emails, and a fixed rule sends them to a person. The 10 new emails were not used to write the fix.

The one remaining miss is a return question that went to a person when a draft would have been enough.

## Try it

Import `support-inbox-agent.json` into n8n and follow the [setup steps](docs/setup.md). The workflow includes a demo page that sends no email:

<img src="images/demo-page.png" alt="The demo page form" width="420">

## Limits

- It cannot look up orders or payments, so those emails go to a person.
- Thirty test emails is a small set, and all of them were written for this project.

## Files

| Path | What it is |
| --- | --- |
| `support-inbox-agent.json` | The workflow to import |
| `docs/how-it-works.md` | Every step explained, with examples |
| `docs/setup.md` | Setup steps |
| `images/demo.mp4` | The demo video |
| `images/*.svg` | Cover, diagram, results graphic and icon |
| `source/faq.md`, `source/emails.json` | The sample FAQ and the labelled test emails |
| `source/gen.py` | Builds the workflow file. Run it inside `source/` |
| `source/mock.py`, `source/variant.py` | Stand-in AI and mail servers for testing without accounts |
