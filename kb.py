"""Tiny knowledge base for a fictional budgeting app, PocketLedger.
`keywords` are regexes matched at a word start; used by the offline `rules` backend.
The `llm` backend gets the same entries pasted into its system prompt."""

SUPPORT = "support@pocketledger.example"

KB = [
    {"id": "about", "keywords": [r"what is pocketledger", r"what does pocketledger do"],
     "answer": "PocketLedger is a personal budgeting app: it tracks spending, sets monthly budgets and syncs with your bank."},
    {"id": "reset_password", "keywords": [r"password", r"login", r"log in", r"locked out", r"sign in"],
     "answer": "To reset your password, tap 'Forgot password' on the sign-in screen and follow the reset link we email you. The link expires after 30 minutes."},
    {"id": "plans", "keywords": [r"plan", r"pricing", r"price", r"cost", r"how much"],
     "answer": "PocketLedger has three plans: Free (1 bank connection), Plus ($4/month, unlimited connections and CSV export) and Family ($7/month, Plus for up to 5 people with shared budgets)."},
    {"id": "export", "keywords": [r"export", r"csv", r"download my data", r"report"],
     "answer": "Plus and Family users can export transactions to CSV from Settings > Data > Export. Choose a date range and tap 'Export CSV'."},
    {"id": "connect_bank", "keywords": [r"connect", r"link my bank", r"bank account", r"sync"],
     "answer": "To connect a bank, open Settings > Accounts > Add account, pick your bank and sign in through the secure bank window. Free plans can connect one bank."},
    {"id": "delete_account", "keywords": [r"delete my account", r"delete account", r"close my account", r"remove my account"],
     "answer": "Go to Settings > Privacy > Delete account. Deletion is permanent after a 14 days grace period, during which you can cancel it by signing in."},
    {"id": "refunds", "keywords": [r"refund", r"money back"],
     "answer": "Paid plans can be refunded within 30 days of purchase. Email " + SUPPORT + " with the email address on your account."},
    {"id": "cancel", "keywords": [r"cancel"],
     "answer": "You can cancel any time under Settings > Billing > Cancel plan. You keep paid features until the end of the billing period."},
    {"id": "currencies", "keywords": [r"currenc", r"euro", r"dollar", r"rupee", r"exchange rate"],
     "answer": "PocketLedger supports 30+ currencies. Set a default currency in Settings > General; foreign transactions are converted at the daily exchange rate."},
    {"id": "shared", "keywords": [r"share", r"partner", r"family", r"household", r"joint"],
     "answer": "Shared budgets are part of the Family plan. Open a budget, tap 'Invite' and add up to 4 other people by email."},
    {"id": "notifications", "keywords": [r"notif", r"push", r"alert", r"reminder"],
     "answer": "If notifications aren't arriving, check that they're enabled in your phone's system settings and in PocketLedger under Settings > Notifications."},
    {"id": "twofa", "keywords": [r"two-factor", r"two factor", r"2fa", r"authenticator", r"mfa"],
     "answer": "Yes. Turn on two-factor authentication under Settings > Security; any authenticator app works."},
    {"id": "security", "keywords": [r"\bsafe", r"secure", r"security", r"encrypt", r"hack", r"privacy"],
     "answer": "Bank connections are read-only and your data is encrypted in transit and at rest. We recommend turning on two-factor authentication under Settings > Security."},
    {"id": "billing_issue", "keywords": [r"charged twice", r"double charge", r"charged me", r"duplicate charge", r"wrong charge", r"billing"],
     "answer": "Sorry about the duplicate charge. Please email " + SUPPORT + " with the date and amount (never your full card number) and our billing team will fix it."},
]


def kb_as_text() -> str:
    return "\n".join(f"- [{e['id']}] {e['answer']}" for e in KB)
