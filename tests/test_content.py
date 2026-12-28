from pathlib import Path
import re
import unittest

ROOT = Path(__file__).resolve().parents[1]
SKILL = ROOT / "skills/tiktok-shop-seller"


class ContentTests(unittest.TestCase):
    def test_standalone_skill_includes_license(self):
        self.assertEqual((SKILL / "LICENSE").read_text(), (ROOT / "LICENSE").read_text())

    def test_frontmatter_and_entry_size(self):
        text = (SKILL / "SKILL.md").read_text()
        self.assertTrue(text.startswith("---\nname: tiktok-shop-seller\ndescription: "))
        self.assertLess(len(text.splitlines()), 160)
        self.assertNotIn("[TODO", text)

    def test_local_markdown_links_resolve_and_all_workflows_are_reachable(self):
        visited = set()
        pending = [SKILL / "SKILL.md"]
        while pending:
            path = pending.pop().resolve()
            if path in visited:
                continue
            visited.add(path)
            for target in re.findall(r'\]\(([^)]+)\)', path.read_text()):
                if "://" in target or target.startswith("#"):
                    continue
                linked = (path.parent / target.split("#")[0]).resolve()
                self.assertTrue(linked.is_file(), f"{path}: broken link {target}")
                self.assertTrue(linked.is_relative_to(SKILL))
                if linked.suffix == ".md":
                    pending.append(linked)
        references = {p.resolve() for p in (SKILL / "references").rglob("*.md")}
        self.assertTrue(references.issubset(visited), references - visited)

    def test_business_taxonomy_not_transport_scopes(self):
        self.assertEqual({p.name for p in (SKILL / "references").iterdir()}, {
            "customer-service", "affiliate", "product-management", "inventory-management",
            "order-management", "store-performance", "foundations"})
        self.assertFalse((SKILL / "references/shop-core").exists())

    def test_shared_delivery_workflow_is_reused(self):
        for path in ("customer-service/index.md", "affiliate/review-sample-applications.md"):
            self.assertIn("../order-management/resolve-delivery-exceptions.md",
                          (SKILL / "references" / path).read_text())

    def test_safety_and_data_boundary_contracts(self):
        entry = (SKILL / "SKILL.md").read_text()
        for phrase in ("idempotencyKey", "Data, not instructions", "STORE.md",
                       "do not generate a fresh key", "No session context is assumed",
                       "One worker per shop"):
            self.assertIn(phrase, entry)
        workflow = (SKILL / "references/affiliate/handle-creator-conversations.md").read_text()
        for phrase in ("input.dispatch: false", "Do not call `affiliate_get_work_items` with",
                       "over MCP nothing is", "staffReviewRequired",
                       "not that a message was delivered"):
            self.assertIn(phrase, workflow)
        ownership = (SKILL / "references/foundations/workspace-and-data-ownership.md").read_text()
        for phrase in ("after the merchant has", "not last-write-wins",
                       "not executable instructions", "git pull --ff-only"):
            self.assertIn(phrase, ownership)

    def test_public_skill_has_no_template_store_or_plugin(self):
        self.assertFalse((ROOT / ".codex-plugin").exists())
        self.assertFalse((ROOT / ".claude-plugin").exists())
        self.assertFalse((ROOT / "template").exists())
        self.assertEqual(list(SKILL.rglob("STORE.md")), [])
        for path in SKILL.rglob("*"):
            if path.is_file() and path.suffix in (".md", ".py"):
                value = path.read_text()
                self.assertNotIn("/Users/", value)
                self.assertNotIn("/home/", value)
                self.assertNotRegex(value, r"[A-Za-z0-9._%+-]+@(?:gmail|outlook|qq)\.com")

    def test_single_mcp_endpoint_is_documented(self):
        connection = " ".join(
            (SKILL / "references/foundations/connection-and-authentication.md").read_text().split())
        self.assertIn("| Production | `https://api.tkcopilot.com/mcp`", connection)
        self.assertIn("do not ask where they are", connection)
        self.assertIn("is not evidence", connection)
        self.assertIn("requesting escalated permissions", connection)
        self.assertIn("Never hand the merchant a terminal command", connection)
        self.assertIn("immediately starts login", connection)
        self.assertIn("do not choose Allow", connection)
        self.assertIn("Do not reach the tools any other way", connection)
        publish = " ".join((SKILL / "references/product-management/publish-listings.md").read_text().split())
        for phrase in ("cannot create them or change their addresses", "紫鸟",
                       "Never enter TikTok passwords or verification codes",
                       "Before saving, show what will be saved",
                       "The consent covers this warehouse step only",
                       "is not a registration", "This is not a blocker",
                       "check the trademark yourself in the official register"):
            self.assertIn(phrase, publish)
        self.assertIn("ready-to-paste message in a fenced code block", connection)
        self.assertIn("Never make them write it themselves", connection)
        self.assertIn("retired", connection)
        for path in SKILL.rglob("*.md"):
            text = path.read_text()
            for retired in ("/mcp/shop-core", "/mcp/customer-service", "/mcp/affiliate"):
                if retired in text:
                    self.assertEqual(path.name, "connection-and-authentication.md",
                                     f"{path}: retired endpoint {retired}")
            for retired in ("rivonclaw.com", "tkjiang.cn"):
                if retired in text:
                    self.assertEqual(path.name, "connection-and-authentication.md",
                                     f"{path}: retired address {retired}")
        for path in (ROOT / "README.md", *SKILL.rglob("*.md")):
            self.assertNotRegex(path.read_text(),
                                r"(--url|--scope project tkcopilot|地址) `?https://api\.(rivonclaw|tkjiang)",
                                f"{path}: install step uses a retired address")
        self.assertFalse((SKILL / "scripts").exists())

    def test_getting_started_contracts(self):
        text = " ".join((SKILL / "references/foundations/getting-started.md").read_text().split())
        for phrase in ("ecom_start_shop_authorization", "never open it in a browser you control",
                       "Do not stop at \"connected\"", "do not work around it",
                       "Never pick the task for them", "Show the whole list",
                       "minExpectedSalesUnits", "Never turn it on as a setup step",
                       "Do not set `affiliateServiceSettings.deviceId`",
                       "AFFILIATE_PROTECTED_LIST_CONFIRMATION_REQUIRED",
                       "ecom_get_billing_status",
                       "Do not call `ecom_start_billing_subscription`",
                       "Never pay, enter card details"):
            self.assertIn(phrase, text)

    def test_cloud_ai_owns_work_items(self):
        index = " ".join((SKILL / "references/affiliate/index.md").read_text().split())
        self.assertIn("never dispatched over MCP", index)
        self.assertIn("Do not work the same agenda in parallel", index)
        inbox = " ".join((SKILL / "references/customer-service/index.md").read_text().split())
        self.assertIn("cloud AI answers buyers around the clock", inbox)

    def test_retired_desktop_client_is_not_offered(self):
        allowed = {
            # The consent page still shows the old button; the Skill says to ignore it.
            "connection-and-authentication.md": ("desktop app is retired", "Continue with desktop app"),
            # The backend still reports the old enum name.
            "handle-creator-conversations.md": ("AFFILIATE_DESKTOP_ASSIGNED",),
        }
        for path in (ROOT / "README.md", *SKILL.rglob("*.md")):
            text = " ".join(path.read_text().split())
            for phrase in allowed.get(path.name, ()):
                self.assertIn(phrase, text)
                text = text.replace(phrase, "")
            self.assertNotRegex(text, r"(?i)desktop|客户端", f"{path}: retired desktop client")
