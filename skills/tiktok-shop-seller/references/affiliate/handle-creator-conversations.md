# Handle creator conversations

Goal: use the backend's assembled relationship agenda to find what needs a decision,
then carry out the merchant's decision with a direct action.

## Context and decision

1. Read STORE.md for merchant-approved communication, sample and commercial limits.
2. Inspect `affiliate_get_work_items` with `input.dispatch: false` and appropriate
   filters/limit. Read the assembled agenda before fetching individual records.
3. Work out who has the item before acting:
   - `staffReviewRequired: true`: a person decides. Bring it to the merchant.
   - `processingStatus: STAFF_REQUIRED` with `staffReviewRequired: false`: the AI
     has prepared an action that waits for approval on the web app's workbench
     (达人 → 工作台 / Creators → Workbench). Do not do the same thing directly.
   - `agentEligibilityReason: AFFILIATE_DESKTOP_ASSIGNED` (an old name) and none of
     the above: AI Affiliate is on and TK Copilot's cloud AI has it. Leave it
     unless the merchant asks for it by name.
   - `AFFILIATE_SERVICE_DISABLED`, `AFFILIATE_AI_SCOPE_DISABLED` or
     `AFFILIATE_ONBOARDING_INCOMPLETE`: the AI, or this kind of work, is not on. It
     waits for the merchant or this agent.
   - `CREATOR_PROTECTED` or `BUSINESS_DEVELOPER_HUMAN_ONLY`: the AI never contacts
     this creator. Act only on the merchant's explicit instruction.
4. Supplement only missing evidence using relationship, timeline, creator profile,
   contact state, product or sample tools. Distinguish creator ID, relationship ID,
   shop ID, product ID and sample record ID; they are not interchangeable.
5. Use the product-explanation, sample or follow-up workflow as applicable.

Do not call `affiliate_get_work_items` with `input.dispatch: true` or
`affiliate_resolve_work_item`. Both belong to the cloud AI: over MCP nothing is
dispatched, and resolving needs the snapshot that only a dispatched item carries.

## Act directly

- **Message:** `affiliate_send_creator_message` with a stable idempotency key, a
  verified relationship/shop and a supported channel.
- **Sample decision:** [review sample applications](review-sample-applications.md).
- Check the timeline right before acting. If the cloud AI or a teammate already
  replied or decided, stop and report that instead of adding a second action.

Select the channel the merchant asked for explicitly; do not invent
contact/account/provider IDs. Platform-native cards must refer to actual local
entity IDs for the destination shop. Do not mix cards belonging to different shops
or place them in email/WhatsApp. Only use attachments if a supported
staging/resource flow is actually available.

## Failure and completion

A revision conflict means re-read, then reconsider; do not simply substitute fresh
revision numbers into an old decision. When a decision requires merchant input, ask
and leave the item open; do not report it as handled.

An accepted request means the action was accepted, not that a message was delivered.
Check available delivery/relationship state and report known status. If the needed
status tool is not exposed, state that verification is pending. The work item
updates from the backend's records; there is no separate step to close it.
Never create duplicate sends to compensate for limited observability.
