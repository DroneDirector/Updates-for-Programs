# Ledgerly Pro changelog

## Unreleased

## 1.0.104 (PC 1.0.92) — 1 January 2027
- Attaching a receipt no longer replaces an amount or supplier you entered yourself. Use "Read the numbers from the receipt again" to take the numbers from the receipts.
- A receipt in another currency is no longer counted as your own currency when the exchange rate can't be fetched: the amount stays empty and the app says so.
- Several receipts on one expense: every attached PDF and picture is read and their totals are added up (each in its own currency, converted with the rate on its own date). "Read details from receipt" also adds up all receipts on older expenses.

## 1.0.100 (PC 1.0.90) — 26 December 2026
- Receipts: only the real total is read now (the "Total" line) — never years, dates, quantities or the subtotal. Fixes totals like "2026".
- Receipts and PDFs in many languages: English, the Nordic languages, German, French, Spanish, Italian, Portuguese, Dutch, Polish, Czech, Finnish, Estonian, Turkish, Russian, Greek, Japanese, Chinese, Korean and Hindi — total, VAT, date and currency.

## 1.0.97 (PC 1.0.88) — 26 December 2026
- Receipts: the app now reads the numbers straight from PDF files (supplier, date, total, VAT and currency), also on PC. Scanned PDFs and photos are read with text recognition (OCR) — on the phone with on-device reading, and on PC with Windows' built-in text recognition. English dates like "November 25, 2026" are understood.
- Pick several receipts at once and choose "One expense per file" — each file becomes its own expense with its numbers filled in.
- Expenses in other currencies: pick USD, EUR, GBP and more; the amount is converted with the rate on the receipt date and both amounts are shown — the local amount (DKK) in lists and at the top, with the original currency under it. Invoices in another currency also show their DKK value.
- Statistics: new "Money by currency" card — money received and spent in each currency, kept in its own currency, with a switch to see it all in DKK. Works on old expenses too — open one, pick its currency or press "Read the numbers from the receipt again".

## 1.0.91 (PC 1.0.82) — 26 December 2026
- Expenses and bills: attach PDF files as receipts (every page is kept), and pick several photos or files at once.
- Invoices, quotes and sales receipts: add several photos or PDFs as attachments at once.

## 1.0.89 (PC 1.0.80) — 25 December 2026
- One side menu: the blue menu is now hidden by default — press ☰ to slide it out. It has every part of the app (everything from the old grey menu), and the grey menu is gone.
- Shorter name in the side menu: "Cash flow" instead of "Cash-flow forecast", so the menu isn't so wide.

## 1.0.85 (PC 1.0.76) — 25 December 2026
- A small "Protect your account" tip on Home recommends two-step verification (with backup codes) and Help from Pixel Norma until they're on — with Take me there and Don't show again.
- Fixed: turning on "Help from Pixel Norma if I'm locked out" failed with a security error.

## 1.0.82 (PC 1.0.73) — 25 December 2026
- Backup to the Ledgerly server (EU, Ireland): full encrypted backups of all your data, the 5 newest kept, restore or delete from the app — with a short note on how safe it is. Automatic daily backup can go to the server too (works on every Android phone and PC).
- Help if you're locked out: turn on the rescue key and your key is split in two — a rescue code you keep and a locked half on the server. Support can release the server half for 24 hours after checking it's you; support never sees your data.
- Security-question recovery now locks for 1 hour, then 1 day, then 1 week after repeated wrong answers, and you're told the next time you open the app if support or a reset changed your account.
- Privacy & security page explaining what is stored and where.
- Danish and Faroese texts for all the new screens.

## 1.0.79 (PC 1.0.70) — 25 December 2026
- Deadlines: VAT, tax return, invoices, bills and loan payments in one list, with phone notifications 7 days before, a couple of days before and on the day.
- Customer portal (on/off, off by default): one link per customer with all their invoices and quotes as PDFs and how to pay.
- Accept quotes online (on/off, off by default): send a quote as a link; when the customer accepts with their name it becomes an invoice by itself.
- Smart categories: a supplier gets the category it had last time. Duplicate warning when the same receipt seems to be entered twice.
- Private withdrawals & deposits, Loans (interest booked as expense, balance left) and Vehicles (fuel, service, odometer, cost per km).
- Payroll: employees and salary slips with Faroese A-tax, ALS, parental benefits, AM, health insurance, broadcast licence and pension (2026 rates, editable); book as expense.
- Travel allowance and home office calculators that book the deduction.
- Archive with search across all years, and a warning before deleting anything that must be kept for 5 years.
- Automatic daily backup into a folder you choose (e.g. Google Drive or OneDrive), encrypted, one file per weekday.
- Revenue goal, this year against last year and unusual-expense alerts.
- Gift cards (sell and use on invoices), packages (several lines in one tap), card statement import (match card payments with receipts), and stock value on 31 December.
- Asset register: equipment written off over several years (month by month); the tax return uses the depreciation (line 241/341) instead of the full cost.
- Tax reserve: how much to keep aside for VAT and income tax right now, month by month.
- Cash-flow forecast page: money coming in and going out over 30/60/90 days, with a curve.
- Bank reconciliation: set a starting balance, tick off the lines you see on the bank statement and see the difference.
- Year-end checklist and Monthly close: step-by-step checks (receipts, drafts, bank, VAT, assets, loss carried forward, tax return, locking).
- Budgets per expense category, with bars and "over budget" on Home.
- Customers can have their own prices and a standing discount; suppliers get bank details, "Spent in total" and where the numbers come from.
- "Paid with my own money" on expenses, and a page showing what the company owes you.
- Export to spreadsheet (CSV) on Expenses and on every "Where the numbers come from" page.
- The widget shows overdue invoices in a stronger red.
- Back button in the green header on every page you've come to from another page — it takes you back to where you were.
- The close button (power), search and sync now sit in the green header on every page, not only on Home.
- "Where the numbers come from": fold out a list of the invoices, credit notes and expenses behind every number — on each VAT quarter, the tax return, Reports (VAT and profit & loss), Expenses and each customer's "Earned in total". Tap a line to open it; long lists can be opened on a separate page.

## 1.0.71 (PC 1.0.62) — 15 December 2026
- VAT returns and tax returns: print (network printer), save as PDF or save as picture. Signature on the form: blank, your name in normal letters, or in handwriting.
- TAKS tax return (form S01) for every year on the official form, with the year, the deadline and the children's birth year changing by themselves. The running year is filled in live — every new sale or expense updates it.
- VAT returns are filled in live too: the running quarter shows the numbers so far.
- Tax country & forms (Settings): the Faroe Islands (TAKS) is the default with both forms built in. Pick another country to see its tax department, upload its VAT form and its yearly form (PDF or photo) — the app reads them, finds the boxes and fills in your numbers; any box can be moved.
- TAKS VAT returns (form M03): every quarter of every year filled in automatically from your invoices and expenses on the official TAKS form — view, share, print or save. Shows the deadline for each quarter; fuel tax (6) can be entered by hand; the DKK 250 fee can be turned off if you submit on Vinnugluggin.
- Accountant package (Reports → Accountant package): one zip for a whole year or any quarter (Q1–Q4), with the VAT and profit & loss report, every invoice and credit note as PDF, spreadsheets, and all receipt photos
- Home screen widget: now also shows this month's income, and has "New invoice" and "New expense" buttons
- Weekly summary (Settings → E-mail, off by default): every Monday an e-mail to yourself with last week's money received, invoices sent and expenses, what's outstanding and overdue, and what's due this week. "Send this week's summary now" lets you see it straight away
- Attachments on invoices: add photos, drawings, timesheets or PDFs when editing an invoice, and they're added as extra pages at the end of its PDF
- Google Play version: every release also builds a Google Play version (.aab) that updates through Google Play, as Play requires. The normal APK keeps its own updater as before
- Two-step verification (Settings → Security & privacy → Two-step verification, off by default) now gives you a QR code to scan, and works with Google Authenticator, Microsoft Authenticator, Authy, 1Password, Bitwarden, Proton Pass, Apple Passwords and any other authenticator app. When you turn it on you get 9 one-time backup codes to copy, save or share. If you lose your authenticator app, sign in with your password and a backup code; two-step verification is then switched off so you can set it up again. You can make 9 new codes at any time, which stops the old ones from working
- Updates: a new version is found straight after it's published. Before, GitHub's download servers could show the old version for up to 5 minutes
- About (Settings → Updates): shows only the version number, without the build number

## Unreleased
- Updates: a new "Test connection" button (Settings → Updates) checks step by step that the device can find the update server, download and read the update information, and reach the update file, and shows ✓ or ✗ with the reason for each step
- Updates: when checking fails, the app now says exactly why (update server not found, no answer, secure connection failed, update information missing or unreadable) instead of "Try again when you're online"

## Unreleased
- Statistics (side bar and menu, next to Reports): curves and charts for income, expenses and profit per month, profit over time, money received against invoiced, and how customers pay (on time or late, days to get paid, overdue now and over time). Also each customer's payment habits, which weekday customers pay, top customers, new customers, invoices per month, quotes won, where the money goes, and time tracked. Tap any curve to see that month's numbers. Choose 3 months, 6 months, 12 months, 2 years or all time
- Thank-you e-mail (Settings → E-mail, off by default): when an invoice is paid in full, the customer automatically gets a thank-you with the paid invoice, carrying the PAID stamp, attached
- Search: the search field is now coloured like the rest of the app, with bright, easy-to-read text
- Layout: long names in page headers now use two lines instead of being cut off, icons on cards are clearly visible in dark mode, a customer's history shows "Invoice INV-1001" instead of repeating the customer's name, and there's room under the last button on the customer page
- Customer page: a new "Earned in total" card shows how much that customer has paid you, all time. The "Invoiced" card's icon is now clearly visible in dark mode

## Unreleased
- Expenses: 60 standard expense categories, the same ones the big invoicing and bookkeeping programs use: goods for resale, freight, IT and hardware, utilities, cleaning, flights, hotels, parking, car lease, salaries, pension, accounting, legal fees, licences, payment fees, depreciation and more. A "Find a category" box helps you pick quickly. Existing companies get the new categories added automatically, and their own categories are kept
- Customers: under each customer in the list, "Earned in total" shows how much that customer has paid you, all time

## Unreleased
- Profit by customer and project (Reports → Profit by customer): income minus expenses, mileage and your own time per customer or per project, with margin and what each hour actually earned. Enter your hourly cost to count your time
- Period lock (Settings → Period lock, or "Reported? Lock everything up to …" under the VAT report): once a period is reported, nothing dated in it can be created, changed or deleted. Payments dated later, e-mails and signatures still work. Locking and unlocking ask for your password
- Customer signature: on any quote, proposal or invoice, tap "Customer signs on this device", hand over the phone and let the customer sign with a finger. The signature, name and date go on the PDF, and a quote can be marked accepted at the same time
- Global search: one search box (🔍 on the home screen, at the top of the side bar and in the menu) finds invoices, customers, items, expenses, bills, projects and payment links by name, number, amount, tag or note

## Unreleased
- PAID stamp: paid invoices and receipts get a green ink stamp that looks like a real rubber stamp, with a thick double border, worn and uneven ink, and the date of payment, slightly tilted. On by default; switch it off under Settings → Templates & branding → Green PAID stamp

## Unreleased
- Favourites: tap the star on a customer or item to keep it at the top of lists and pickers. There's also a "★ Favourites" filter on Customers
- Customer notes and tags: give customers your own tags (e.g. "VIP", "Pays late") under Notes & tags, filter the customer list by tag, and search by tag or note
- Duplicate: a duplicate icon at the top of every invoice and document. It asks "Are you sure you wish to duplicate this invoice?" (Yes / No) and then makes a new draft copy with today's date
- Badges and Activity log: the filter buttons at the top now show the right names

## Unreleased
- Updates now come from a new public place (the "Ledgerly Pro" folder of Updates-for-Programs). From this version on, Settings → Updates keeps working as before

## Unreleased
- Badges (Settings → Badges): a silent page of milestones and good habits. Nothing ever pops up. 37 badges in five groups (Milestones, Good habits, Customers & sales, Time & projects, Craft), each with up to 10 tiers from Bronze to Eternal. Every tier earns points, and the points give your level, from Newcomer to Tycoon. Shows the date each tier was earned and your progress to the next one. Switch them off completely in Settings → Preferences
- App lock: after Ledgerly Pro has been fully closed (swiped away, closed window or power button) it always asks you to unlock when you open it again. Minimizing doesn't, unless "Also lock when minimized" is switched on (Settings → Security & privacy)
- Unlock pattern: draw a pattern of dots to unlock (Settings → Security & privacy → Unlock pattern), next to app PIN, password, fingerprint/face (where the device has it) and the device's screen lock. The lock screen lets you switch between them

## Unreleased
- Customer statements: on any customer, "Customer statement" makes a PDF of every invoice, credit note and payment with a running balance, the open invoices and an aging overview, which you can share, print or e-mail straight to the customer (in their language)
- Bank import: choose a CSV or CAMT.053 file from your net bank, and Ledgerly Pro matches the payments in to invoices and payment links (by number, amount and name) and the payments out to supplier bills. Check the matches and record them all in one tap
- Activity log: every created, changed, sent, paid or deleted invoice, customer, expense and setting is logged with who did it and when. Synced with shared companies, and found in the menu and under Settings
- Automatic payment reminders (Settings → Automatic payment reminders, off by default): new optional friendly note a few days before the due date, and firmer wording each time ("Reminder", "2nd reminder", "Final notice")
- Menu: Sales, Invoices, Pay links, Payments, Bank, Recurring, Billing, Expenses and Reports now stand together in both the side bar and the pull-out menu, and Settings is at the very bottom of the side bar
- On tablets and PC the pull-out menu opens only from the ☰ in the side bar, not from the button next to your company name
- Expense: the camera no longer opens by itself; it opens only when you tap "Take photo"
- Print: a Print button under Reports and in the Export menu of every document opens your printer dialog
- Home chart: tap a bar (or its label) to see received, spent and result for that period
- Home chart: choose daily, weekly, monthly, every 2–5 months or yearly next to the chart title; the bars and totals change accordingly
- Home: the number cards line up with equal heights, and Received and Spent show how many payments and expenses
- "Item" shortcut on the Home screen: add a product or service to your price list in one tap
- Power button on the Home screen: asks "Are you sure?" and then closes Ledgerly Pro completely
- After installing an update the old app is closed fully, so "Open" starts the new version
- Full screen on phones and tablets: the Android bars are hidden; swipe from the top or bottom to see them, tap the app to hide them again (Settings → Preferences)
- Text drawn on the background now follows the theme: white in dark mode, dark in light mode
- 20 new professional designs (24 in total): Corporate, Elegant, Swiss, Bold, Studio, Ledger, Nordic, Heritage, Fresh, Consultant, Architect, Monochrome, Banner, Premium, Tech, Boutique, Slate, Folio, Horizon and Signature — all on white and ink-friendly
- Every design works for invoices, quotes, proposals, credit notes, sales receipts and purchase orders, with the right headline amount for each (amount due, credit amount, order total, amount paid); credit notes show the original invoice
- Preview the designs as invoice, quote, credit note, receipt or purchase order in Settings → Templates
- Side menu with every part of the app: Customers, Items, Quotes, Invoices, Sales receipts, Payment links, Payments received, Recurring invoices, Credit notes, Expenses, Time tracking, Projects, Reports, Advanced billing and Settings
- Users: invite your accountant or colleagues by e-mail with a role (Admin, Accountant, Staff, View only) — the company stays end-to-end encrypted and appears in their own company list
- Time tracking: start/stop timer, log hours, hourly rates, and bill unbilled time to customers with one tap
- Sales receipts for sales paid on the spot
- Payment links: ask for money without an invoice, with MobilePay, PayPal and bank links and QR codes
- Online payment on invoices: MobilePay and PayPal QR codes and links on the PDF and in e-mails, plus a bank-transfer QR for EUR invoices
- Payments received: every payment in one list, per year
- Advanced billing: subscription plans, progress invoices for big jobs, and customer credit from credit notes
- Activation page in Settings (product key; placeholder until the licence server is ready)
- Shortcuts in the left navigation bar on tablets and PC: Invoices, Time, Pay links, Payments, Projects, Items, Recurring, Reports, Billing
- Easier-to-read buttons: white text on blue
- Settings: Usage stats, Preferences (date format, opening screen, image upload resolution), Taxes (your own tax rates), PDF template options (logo, text size, paper size, footer, signature line, payment QR codes)

## Batch 5
- Now called Ledgerly Pro, by Pixel Norma
- Several companies: keep up to 10 companies in one account, each with its own customers, invoices, expenses, settings and logo; switch in Settings → Companies or with the company button on the Home screen
- Projects / jobs: group quotes, invoices, expenses and trips per job and see invoiced, costs, profit and budget
- Mileage log: trips with distance, purpose and rate per km; counts as a cost in reports and can be billed to customers
- Send invoices, quotes and reminders straight from the app with your own e-mail account (Gmail, Outlook, iCloud, your web host…)
- "Seen" status: see when the customer has opened the e-mail
- Optional automatic payment reminders by e-mail, with optional reminder fee and late interest
- Multiple currencies on documents, with today's exchange rate fetched automatically; reports and tax use your own currency
- Stock: track stock on products, adjust it, and get low-stock warnings on the Home screen
- Suppliers, purchase orders and supplier bills: send orders, turn them into bills when the goods arrive, track due dates and mark bills paid
- Cash-flow forecast for the next 13 weeks from open invoices, recurring invoices and unpaid bills
- Year-end pack: one zip with the year's report, every document as PDF, spreadsheets and all receipt photos for your accountant
- Custom fields on customers and documents, optionally printed on the PDF
- Export documents as PDF, PNG, JPEG, e-invoice (Peppol BIS 3.0 UBL XML) or CSV
- Home-screen widget on the phone: outstanding, overdue and bills to pay, plus Scan receipt and New invoice buttons
- Every delete asks "Are you sure?" and needs your password
- App lock: your own app PIN, fingerprint or face (only where the device has it) and the device's screen lock; 5 wrong PINs signs you out
- Receipt photos and your logo are now encrypted on the device too
- Optional: delete temporary PDFs and exports after an hour and when you sign out
- Cloud space per account: see how much you use in Settings → Account & cloud; when an account is full, data still syncs and new receipt photos stay on the device
- Ledgerly Cloud keeps your devices in step automatically while the app is open

## Earlier
- Ledgerly for Windows: the same app on your PC — same screens, invoices, reports, languages and encryption; sign in with Ledgerly Cloud to work on the same data as your phone
- Windows: save, print and e-mail PDFs, file dialogs for backups, exports, logo and receipt images, and in-app updates via the Windows installer
- Phone and PC now share one code base, so new features come to both
- Reports: MVG return (output and input MVG, amount to pay or get back), profit & loss by category with month-by-month chart, cash in/out, unpaid invoices by age and customer, sales by customer
- Periods: this/last month, this/last MVG period (2 months by default, adjustable), quarter, this/last year or any dates
- Send reports to your accountant as a PDF or spreadsheet (CSV)
- The app in Danish and Faroese (Settings → App language; follows the phone by default)
- Invoices, quotes, proposals and credit notes in English, Danish or Faroese — set a default and choose per customer
- Much smaller app: the receipt-reading model is now downloaded once by Google Play services instead of being packed into the app
- New Expenses tab: log every expense with supplier, date, amount, MVG, payment method and category; filter by month or year and category
- Receipt photos: take a photo or pick from the gallery, several per expense, encrypted and synced
- Receipt scanning: the app reads the supplier, date, total and MVG from the photo, right on the phone
- Your own expense categories
- Products & services: save what you sell with price, unit and tax, add it to any document with one tap, or save a new line as a product
- Recurring invoices: weekly, monthly, quarterly, half-yearly or yearly, as drafts or ready to send; "Make recurring" on any invoice; "Create one now"
- Deposits: request a deposit on a quote or proposal; it's subtracted automatically from the final invoice
- Payment reminders: notifications before the due date and when overdue, plus a one-tap reminder e-mail with your own text
- Overview now shows money spent and the result for the year, and received vs spent per month
- Stays exactly where you were when you switch apps, rotate, or use split screen — no reload, no sign-out; unsaved edits are kept
- Split-screen and pop-up window support
- Forgot password: answer one of 3 security questions (chosen when creating the account) and set a new password in the app; works offline for phone-only accounts and on a new phone through Ledgerly Cloud
- Optional two-step verification for Ledgerly Cloud with an authenticator app (Google Authenticator, Microsoft Authenticator, Authy…)
- Ledgerly Cloud sign-up no longer needs a confirmation e-mail
- First version of Ledgerly: invoices, quotes, proposals and credit notes with your company logo
- Four professional PDF templates (Classic, Modern, Minimal, Executive) on white backgrounds, with seven accent colours
- Customers: add once, pick on any document; history and outstanding balance per customer
- Payments: record full or partial payments; overdue and partly-paid tracking; PAID stamp on settled invoices
- Tax (MVG) per line with 0 / 12.5 / 25 % or a custom rate; line and document discounts; tax summary per rate
- Send by e-mail with your own subject and message text, print, or share the PDF
- Account with encrypted storage (AES-256); optional Ledgerly Cloud with end-to-end encrypted sync
- App lock with fingerprint, face or phone PIN; hide amounts; block screenshots
- Encrypted backup files to Google Drive, OneDrive, Dropbox or the phone; full restore; CSV and PDF export
- In-app updates with delta patching: only the changed bytes are downloaded, rebuilt and checksum-verified on the phone (falls back to the full download)
- Light and dark mode; tablet layout with a side navigation rail
