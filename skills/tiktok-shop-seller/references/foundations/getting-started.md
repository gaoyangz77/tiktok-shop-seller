# Getting started

Goal: take a merchant from a fresh install to a first useful task in their own
agent. Signing in and connecting a shop come first. After that
the merchant chooses what to work on; the unattended AI services and payment come
up only when the merchant wants them or a tool reports they are needed.

1. [Sign in](#sign-in)
2. [Connect a TikTok Shop](#connect-a-tiktok-shop)
3. [Choose what to work on](#choose-what-to-work-on)
4. [Turn on services](#turn-on-services), only when the merchant wants unattended work
5. [Plans and payment](#plans-and-payment), only when asked or blocked

## Sign in

Follow [connection and authentication](connection-and-authentication.md): ask
whether they need a new account, then connect and log in yourself; the merchant
approves once and acts in the browser.
New merchants register on the page that opens; existing users sign in with the
account they already use on the web app. In the new chat, confirm with one
`ecom_list_shops` call and go straight on to connecting a shop if the list is
empty. If the tools are missing because the merchant stayed in the old chat,
ask them to open a new one with a
[handoff message](connection-and-authentication.md#handoff-message); do not
work around it.

## Connect a TikTok Shop

Needed when `ecom_list_shops` returns no shop, or the merchant wants another one.

1. Ask which country the shop sells in. US shops use a dedicated application;
   other markets share a global one. Ask whether it is a cross-border seller
   account only if the merchant indicates so (`sellerType: CROSS_BORDER`);
   otherwise the default is local.
2. Call `ecom_start_shop_authorization` with that `market`. It returns
   `authorizationUrl` and `expiresAt`.
3. Open the link at once in the merchant's default browser when the host can
   (Codex on macOS: `open '<authorizationUrl>'`, with approval if the sandbox
   blocks it), and also show it as a clickable link in case nothing opened. The
   link is on a `tkcopilot.com` page, works once, and must be opened within
   about five minutes; the TikTok sign-in that follows must finish within about ten minutes of the
   link being created. Tell the merchant to sign in to TikTok Shop on that page
   and approve now. Only the merchant's own browser may open it: never open it
   in a browser you control (computer use, browser automation) and never ask
   for TikTok credentials or codes.
4. If the merchant reports an expired or used link, or comes back later than
   that, call the tool again for a fresh one and open it the same way. Do not
   reuse an old link.
5. After the merchant says they finished, call `ecom_list_shops` and confirm the
   new shop by name and region. Historical data is synchronised in the
   background after authorization, so early reads may be incomplete; say so
   rather than reporting "no orders" or "no creators".
6. Do not stop at "connected". Go on to
   [Choose what to work on](#choose-what-to-work-on).

## Choose what to work on

Use this after a shop is connected, and whenever the merchant says something
open-ended such as "下一步", "继续" or "接下来做什么" without a handoff message
that names the task. Never pick the task for them, and do not steer them to
turning on a service first: every task below works with the AI services off.

Ask what they want to do first, offering the common TikTok Shop operations:

| Option (merchant's words) | Workflow |
| --- | --- |
| 上新商品 | [Publish listings](../product-management/publish-listings.md) |
| 改商品：价格、标题、图片、上下架 | [Revise listings](../product-management/revise-listings.md) |
| 处理被拒或受限的商品 | [Resolve listing issues](../product-management/resolve-listing-issues.md) |
| 看库存、缺货和补货 | [Stock and replenishment](../inventory-management/assess-stock-and-replenishment.md) |
| 回复买家消息、处理投诉和差评 | [Customer service](../customer-service/index.md) |
| 处理退货退款 | [Returns and refunds](../order-management/process-returns-and-refunds.md) |
| 查没发货或没送到的订单和样品 | [Delivery exceptions](../order-management/resolve-delivery-exceptions.md) |
| 回复达人、审批样品申请 | [Affiliate](../affiliate/index.md) |
| 找达人、发合作邀约 | [Affiliate](../affiliate/index.md) |
| 看销售表现、查销量下滑原因 | [Sales review](../store-performance/review-sales-performance.md) |
| 整理产品知识（使用说明、问答） | [Product Knowledge](../product-management/manage-product-knowledge.md) |

Show the whole list. If the host's choice card holds only a few options, write
the list as numbered text instead and let the merchant answer with a number or
in their own words; anything else they name is fine too. If they want buyers or
creators handled around the clock without asking each time, explain the matching
service and offer to [turn it on](#turn-on-services). If a tool reports a missing
entitlement, see [plans and payment](#plans-and-payment).

## Turn on services

Two services make TK Copilot's cloud AI work a shop on its own, day and night, with
no computer or agent running. They are set per shop. Reading and manual work do not
need them. AI work uses the credits of the merchant's plan.

Turning one on starts real messages to real people. Never turn it on as a setup
step or to make a tool work. Before `ecom_update_shop`, tell the merchant what the
AI will start doing and that it uses credits, and get a clear yes for the named
shops. Pass `shopIds` and an `updateMask` that names only the paths below.

- **AI Customer Service** (`customerServiceSettings.enabled: true`): the cloud AI
  answers the shop's buyers automatically. Turning it on also has TikTok assign
  chats to the shop's owner account. First offer to write the shop's facts and tone
  (`customerServiceSettings.businessPrompt`) and its refund and return rules
  (`customerServiceSettings.afterSaleRules`); with no rules the AI hands refund
  decisions to a person.
- **AI Affiliate** (`affiliateServiceSettings.enabled: true`): the cloud AI replies
  to creators, reviews sample applications and follows up on collaborations.
  - The first time, the merchant turns it on themselves on the web app (达人 →
    达人规则 / Creators → Creator rules), because that page asks them to confirm the
    protected-creator list: creators the AI must never contact. Before that the tool
    refuses with `AFFILIATE_PROTECTED_LIST_CONFIRMATION_REQUIRED`; send them to the
    page and do not retry before they say it is done.
  - Kinds of work the merchant wants to keep go in
    `affiliateServiceSettings.disabledScopes`: `SAMPLE_REVIEW`, `CREATOR_REPLY`,
    `PROACTIVE_FOLLOW_UP`. At least one must stay with the AI.
  - Ask for the minimum expected sales units a creator must be predicted to reach
    before a sample is approved, and set
    `affiliateServiceSettings.decisionThresholds.minExpectedSalesUnits`. It is empty
    until someone sets it; never choose a number for the merchant.
- **Warehouse stock** (`wmsSettings.enabled`): only when the merchant uses a
  connected third-party warehouse system. It needs a plan that includes it.

Do not set `affiliateServiceSettings.deviceId`: it is a leftover field.

Re-read the shop with `ecom_get_shop` after the update and report what is on. While
a service is on, the cloud AI has that work: this agent helps with what the merchant
names and does not work the same inbox in parallel. Turning a service off uses the
same path with `false`; conversations and creator data keep syncing.

## Plans and payment

Merchants using this Skill have the same account, plan and credits as on the web
app. Every account starts on the Free plan, which has a monthly credit allowance;
there is no separate trial. Unattended AI work and campaign planning use credits;
this agent's reads and direct actions do not by themselves.

- `ecom_get_billing_status` shows the account's plan and credits. One plan and one
  credit allowance cover the whole account and every connected shop; nothing is sold
  per shop. `plan` has the level (`COPILOT_FREE` is the Free plan), its `features` and
  `validUntil`. `credits` has this month's allowance, used and remaining credits, and
  `periodEnd`, when the allowance resets. `pausedFeatures` lists features that are
  switched on but not in the plan, so they do not run.
- At zero credits the cloud AI stops until `periodEnd` or an upgrade. Tell the
  merchant if a service they rely on is affected.
- A tool error "Upgrade required: …" names what the current plan does not include.
  Read the billing status, explain it, and let the merchant decide whether to
  upgrade.
- No tool can buy, renew or upgrade a plan. The account owner does it on the web app:
  sign in with the same account and open 套餐与积分 / Plan & credits at
  `https://app.tkcopilot.com/account/billing`. Prices are there too; do not quote
  prices or credit amounts from memory.
- Never pay, enter card details, or open a payment page for the merchant. After they
  say they paid, call `ecom_get_billing_status` again to confirm.

## After the first task

Offer to record the merchant's answers (preferred tone, refund and sample
limits) in `STORE.md` as described in
[workspace and data ownership](workspace-and-data-ownership.md).
