# Customer service

Choose by the buyer's outcome, not by tool namespace.

- Unanswered buyers, daily inbox triage, a specific buyer or ordinary product
  questions: [triage and reply](triage-and-reply.md).
- Complaints, negative reviews and recovery: [handle complaints](handle-complaints.md).
- Delivery evidence and correction: [delivery exceptions](../order-management/resolve-delivery-exceptions.md).
- Return/refund decisions: [returns and refunds](../order-management/process-returns-and-refunds.md).

Conversations are recorded for every authorized shop, and this agent can read and
answer them whether AI Customer Service is on or off. The switch
(`customerServiceSettings.enabled`, read it with `ecom_get_shop`) decides who
answers by default:

- **Off:** nothing answers buyers automatically. Pending conversations wait until
  the merchant asks this agent to work them or replies on the web app.
- **On:** TK Copilot's cloud AI answers buyers around the clock. Do not work
  through the inbox in parallel. Help with what the merchant names: a specific
  conversation, one handed off to a person, or the shop's rules.

To change the switch, see
[turn on services](../foundations/getting-started.md#turn-on-services).

Read the selected workflow only. Customer service reuses shared order/product tools;
do not look for the cloud AI's own session-bound or escalation tools.
