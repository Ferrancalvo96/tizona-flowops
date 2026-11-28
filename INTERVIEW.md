# Interview walkthrough
1. Start the app and submit a pricing request, refund, ambiguous request and partnership inquiry.
2. Replay an event using /docs with the same ID, then change the message to demonstrate conflict handling.
3. Run pytest and explain the simulated provider failure test.
4. Run the benchmark and explain why keyword matching misses partnership intent, and why LLM confidence needs calibration.
5. Explain next steps: validate the live LLM on a held-out dataset, measure manual baseline, add reviewer approval, connect CRM and durable outbox.

Application note (adapt after personally running and reviewing the project):
I developed an inquiry automation prototype with authenticated intake, classification, routing, idempotent persistence and an audit dashboard, using AI-assisted development. The synthetic rules benchmark revealed a missed partnership inquiry; the system routes uncertain cases and simulated provider failures to review. The next step is a held-out LLM evaluation and measured manual-versus-automated handling time.
