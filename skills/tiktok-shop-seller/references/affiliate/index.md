# Affiliate

Choose the merchant outcome:

- New or revised outreach goals: [plan and run outreach](plan-and-run-outreach.md).
- Creator replies and backend work items: [handle creator conversations](handle-creator-conversations.md).
- Sample approval/rejection: [review sample applications](review-sample-applications.md).
- Product explanation and creative education: [explain products](explain-products-to-creators.md).
- Existing relationship or collaboration follow-up: [follow up](follow-up-collaborations.md).

Work items are a read-only agenda for this agent: `affiliate_get_work_items` with
`dispatch: false` shows what is waiting and why. Only TK Copilot's cloud AI takes
work items; they are never dispatched over MCP. This agent acts through the direct
tools instead (messages, sample reviews, collaboration changes), which work for
every authorized shop.

AI Affiliate (`affiliateServiceSettings.enabled`, read it with `ecom_get_shop`)
decides who works the agenda:

- **Off:** nobody does until the merchant asks this agent or handles it on the web
  app.
- **On:** the cloud AI replies to creators, reviews samples and follows up by the
  shop's rules, except the kinds of work listed in `disabledScopes`, protected
  creators and creators of a person-only BD. Do not work the same agenda in
  parallel; act on what the merchant names or what is left to people.

Campaign invitations do not depend on this switch. To change it, see
[turn on services](../foundations/getting-started.md#turn-on-services). Shared
delivery, stock and product workflows remain separate references, not duplicated
Affiliate instructions.
