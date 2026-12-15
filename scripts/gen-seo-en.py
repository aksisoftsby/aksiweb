#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
gen-seo-en.py — halaman layanan per kota (EN) untuk promosi
custom website development dan custom application development.

Jalankan: python3 scripts/gen-seo-en.py
Output : _seo_articles_en/*.md  (100 halaman: 50 kota x 2 layanan)

Fakta yang dipakai hanya: zona waktu, aturan daylight saving, mata uang,
dan nama undang-undang privasi. Tidak ada klaim klien, jumlah proyek,
rating, atau jaminan hasil.
"""
import hashlib
import os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "_seo_articles_en")

WIB_START, WIB_END = 9, 17
WIB_UTC = (WIB_START - 7, WIB_END - 7)

C = []


def add(name, slug, country, cslug, code, region, std, dst, tznote, cur, law, lawnote):
    C.append(dict(name=name, slug=slug, country=country, country_slug=cslug,
                  code=code, region=region, std=std, dst=dst, tznote=tznote,
                  currency=cur, law=law, lawnote=lawnote))


AU = ("Australia", "/en/australia/", "AU")
for name, slug, region, std, dst, note, lawnote in [
    ("Sydney", "sydney", "New South Wales", 10, 11,
     "Daylight saving runs from the first Sunday in October to the first Sunday in April.",
     "If you handle personal information about people in Australia, the Privacy Act applies whatever country the code was written in."),
    ("Melbourne", "melbourne", "Victoria", 10, 11,
     "Daylight saving runs from the first Sunday in October to the first Sunday in April.",
     "The federal Privacy Act covers Victoria as well, so a supplier outside Australia is still bound by the notices you publish."),
    ("Brisbane", "brisbane", "Queensland", 10, None,
     "Queensland keeps UTC+10 all year and does not observe daylight saving.",
     "Queensland follows the federal Privacy Act, so the data-handling questions are the same as in other Australian states."),
    ("Perth", "perth", "Western Australia", 8, None,
     "Western Australia keeps UTC+8 all year and does not observe daylight saving.",
     "Perth is the Australian city closest to Surabaya in working hours, which usually means same-day answers rather than next-day ones."),
    ("Adelaide", "adelaide", "South Australia", 9.5, 10.5,
     "Daylight saving runs from the first Sunday in October to the first Sunday in April.",
     "South Australia uses a half-hour offset, so the overlap sits between the Sydney and Perth figures."),
    ("Canberra", "canberra", "Australian Capital Territory", 10, 11,
     "Daylight saving runs from the first Sunday in October to the first Sunday in April.",
     "Public-sector buyers in Canberra often ask for a written data-handling statement before the first invoice."),
    ("Gold Coast", "gold-coast", "Queensland", 10, None,
     "Queensland keeps UTC+10 all year and does not observe daylight saving.",
     "The Gold Coast shares Brisbane's clock, so the working day does not shift between summer and winter."),
    ("Hobart", "hobart", "Tasmania", 10, 11,
     "Daylight saving runs from the first Sunday in October to the first Sunday in April.",
     "Tasmania follows the southern daylight-saving calendar, which moves the overlap by an hour twice a year."),
    ("Darwin", "darwin", "Northern Territory", 9.5, None,
     "The Northern Territory keeps UTC+9:30 all year and does not observe daylight saving.",
     "Darwin's half-hour offset gives a slightly longer overlap than Brisbane and a shorter one than Perth."),
    ("Newcastle", "newcastle-au", "New South Wales", 10, 11,
     "Daylight saving runs from the first Sunday in October to the first Sunday in April.",
     "Newcastle runs on Sydney's clock, so the overlap numbers are identical to the state capital."),
]:
    add(name, slug, *AU, region, std, dst, note, "AUD",
        "the Privacy Act 1988 and the Australian Privacy Principles", lawnote)

NZ = ("New Zealand", "", "NZ")
for name, slug, region, note in [
    ("Auckland", "auckland", "Auckland Region", "New Zealand daylight saving runs from the last Sunday in September to the first Sunday in April."),
    ("Wellington", "wellington", "Wellington Region", "New Zealand daylight saving runs from the last Sunday in September to the first Sunday in April."),
    ("Christchurch", "christchurch", "Canterbury", "New Zealand daylight saving runs from the last Sunday in September to the first Sunday in April."),
]:
    add(name, slug, *NZ, region, 12, 13, note, "NZD", "the Privacy Act 2020",
        "The Privacy Act 2020 applies to any organisation handling personal information about people in New Zealand, wherever the servers sit.")

UK = ("the United Kingdom", "/en/united-kingdom/", "GB")
for name, slug, region in [
    ("London", "london", "England"), ("Manchester", "manchester", "England"),
    ("Birmingham", "birmingham", "England"), ("Leeds", "leeds", "England"),
    ("Glasgow", "glasgow", "Scotland"), ("Edinburgh", "edinburgh", "Scotland"),
    ("Bristol", "bristol", "England"), ("Liverpool", "liverpool", "England"),
    ("Sheffield", "sheffield", "England"), ("Nottingham", "nottingham", "England"),
    ("Cambridge", "cambridge", "England"), ("Oxford", "oxford", "England"),
]:
    add(name, slug, *UK, region, 0, 1,
        "British Summer Time runs from the last Sunday in March to the last Sunday in October.",
        "GBP", "the UK GDPR and the Data Protection Act 2018",
        "Under the UK GDPR you are the controller and we act as a processor, which is why the scope lists a data-processing agreement.")

US = ("the United States", "/en/united-states/", "US")
for name, slug, region, std, dst, note in [
    ("New York", "new-york", "New York", -5, -4, "Eastern Time switches to daylight saving in March and back in November."),
    ("Boston", "boston", "Massachusetts", -5, -4, "Eastern Time switches to daylight saving in March and back in November."),
    ("Atlanta", "atlanta", "Georgia", -5, -4, "Eastern Time switches to daylight saving in March and back in November."),
    ("Miami", "miami", "Florida", -5, -4, "Eastern Time switches to daylight saving in March and back in November."),
    ("Chicago", "chicago", "Illinois", -6, -5, "Central Time switches to daylight saving in March and back in November."),
    ("Houston", "houston", "Texas", -6, -5, "Central Time switches to daylight saving in March and back in November."),
    ("Dallas", "dallas", "Texas", -6, -5, "Central Time switches to daylight saving in March and back in November."),
    ("Austin", "austin", "Texas", -6, -5, "Central Time switches to daylight saving in March and back in November."),
    ("Denver", "denver", "Colorado", -7, -6, "Mountain Time switches to daylight saving in March and back in November."),
    ("Phoenix", "phoenix", "Arizona", -7, None, "Arizona keeps UTC-7 all year and does not observe daylight saving."),
    ("Los Angeles", "los-angeles", "California", -8, -7, "Pacific Time switches to daylight saving in March and back in November."),
    ("San Francisco", "san-francisco", "California", -8, -7, "Pacific Time switches to daylight saving in March and back in November."),
    ("Seattle", "seattle", "Washington", -8, -7, "Pacific Time switches to daylight saving in March and back in November."),
    ("Portland", "portland", "Oregon", -8, -7, "Pacific Time switches to daylight saving in March and back in November."),
    ("San Diego", "san-diego", "California", -8, -7, "Pacific Time switches to daylight saving in March and back in November."),
]:
    add(name, slug, *US, region, std, dst, note, "USD",
        "state privacy laws, with no single federal statute",
        "There is no single federal privacy statute in the US, so the scope names the states whose laws apply to your customers.")

CA = ("Canada", "", "CA")
for name, slug, region, std, dst, note in [
    ("Toronto", "toronto", "Ontario", -5, -4, "Eastern Time switches to daylight saving in March and back in November."),
    ("Vancouver", "vancouver", "British Columbia", -8, -7, "Pacific Time switches to daylight saving in March and back in November."),
    ("Calgary", "calgary", "Alberta", -7, -6, "Mountain Time switches to daylight saving in March and back in November."),
    ("Montreal", "montreal", "Quebec", -5, -4, "Eastern Time switches to daylight saving in March and back in November."),
]:
    add(name, slug, *CA, region, std, dst, note, "CAD", "PIPEDA",
        "PIPEDA applies across Canada, and Quebec adds its own Law 25 requirements for businesses serving Quebec residents.")

add("Dublin", "dublin", "Ireland", "/en/europe/", "IE", "Leinster", 0, 1,
    "Irish Standard Time runs from the last Sunday in March to the last Sunday in October.",
    "EUR", "the GDPR",
    "Ireland applies the GDPR directly, with the Data Protection Commission as the supervisory authority.")

for name, slug, region in [("Berlin", "berlin", "Berlin"), ("Munich", "munich", "Bavaria"), ("Hamburg", "hamburg", "Hamburg")]:
    add(name, slug, "Germany", "/en/europe/", "DE", region, 1, 2,
        "Central European Summer Time runs from the last Sunday in March to the last Sunday in October.",
        "EUR", "the GDPR and the German Federal Data Protection Act",
        "German buyers usually want the processing agreement signed before the first line of code, not after launch.")

for name, slug, region in [("Amsterdam", "amsterdam", "North Holland"), ("Rotterdam", "rotterdam", "South Holland")]:
    add(name, slug, "the Netherlands", "/en/europe/", "NL", region, 1, 2,
        "Central European Summer Time runs from the last Sunday in March to the last Sunday in October.",
        "EUR", "the GDPR and the Dutch UAVG",
        "The GDPR applies directly in the Netherlands, with the Dutch data protection authority as supervisor.")


def fmt_offset(o):
    sign = "+" if o >= 0 else "-"
    o = abs(o)
    h = int(o)
    m = int(round((o - h) * 60))
    return "UTC%s%d" % (sign, h) + (":%02d" % m if m else "")


def fmt_hour(x):
    h = int(x)
    m = int(round((x - h) * 60))
    return "%02d:%02d" % (h, m)


def overlap(o):
    start = max(WIB_UTC[0], WIB_START - o)
    end = min(WIB_UTC[1], WIB_END - o)
    if end <= start:
        return None
    return dict(hours=end - start,
                local=(max(WIB_START, WIB_UTC[0] + o), min(WIB_END, WIB_UTC[1] + o)),
                wib=(start + 7, end + 7))


def hours_label(h):
    whole = int(h)
    mins = int(round((h - whole) * 60))
    return "%dh %dm" % (whole, mins) if mins else "%dh" % whole


def pick(key, n):
    h = int(hashlib.md5(key.encode()).hexdigest(), 16)
    return h % n


def tz_sentence(c):
    if c["dst"] is None:
        return "%s runs on %s all year." % (c["name"], fmt_offset(c["std"]))
    return "%s runs on %s during daylight saving and %s outside it." % (
        c["name"], fmt_offset(c["dst"]), fmt_offset(c["std"]))


def table(c):
    rows = []
    pairs = [("Summer (daylight saving)", c["dst"]), ("Winter (standard time)", c["std"])]
    if c["dst"] is None:
        pairs = [("All year", c["std"])]
    for label, o in pairs:
        ov = overlap(o)
        if ov:
            rows.append("| %s | %s–%s | %s–%s | %s |" % (
                label, fmt_hour(ov["local"][0]), fmt_hour(ov["local"][1]),
                fmt_hour(ov["wib"][0]), fmt_hour(ov["wib"][1]), hours_label(ov["hours"])))
        else:
            rows.append("| %s | no shared hour | no shared hour | 0 |" % label)
    head = ("| Season | %s | Surabaya (WIB) | Shared hours |\n"
            "| --- | --- | --- | --- |" % c["name"])
    return head + "\n" + "\n".join(rows)


def best_overlap(c):
    ov = overlap(c["dst"]) if c["dst"] is not None else overlap(c["std"])
    if ov is None:
        ov = overlap(c["std"])
    return ov


def overlap_answer(c):
    ov = best_overlap(c)
    if not ov:
        return ("There is no shared working hour. The project runs async-first, with a written "
                "handover note at the end of every Surabaya working day.")
    return ("The working days overlap for %s: %s–%s in %s is %s–%s in Surabaya." % (
        hours_label(ov["hours"]), fmt_hour(ov["local"][0]), fmt_hour(ov["local"][1]),
        c["name"], fmt_hour(ov["wib"][0]), fmt_hour(ov["wib"][1])))


INTRO_WEB = [
    "A custom website is built around the way a business actually sells, not around a theme with your logo dropped in. For a {city} company the practical questions are the same as anywhere: what a visitor needs to see before they trust you, which pages carry the sales conversation, and who updates the copy afterwards.",
    "Most {city} businesses do not need a bigger website, they need a clearer one. The build starts from the decision a customer makes — request a quote, book a call, compare two products — and works backwards to the pages that support it.",
    "A website is the part of the sales process that answers questions while nobody is at the desk. For {city} companies working with a supplier eight time zones away, it also has to be fast on a phone and honest about what happens next.",
    "The cheapest website is the one that does not need rebuilding in eighteen months. For {city} buyers that usually means a page structure tied to how enquiries actually arrive, and a build that stays readable to whoever edits it next.",
    "Every {city} business already has a website, or a social page standing in for one. The question is whether it answers the three things a buyer checks before making contact: what you do, who you do it for, and what happens after they send a message.",
    "A {city} company hiring outside the country wants the same things as one hiring down the road: a clear scope, a fixed price, and someone who answers. The difference is that all three have to be written down before the first invoice.",
]

INTRO_APP = [
    "A custom application earns its cost when an off-the-shelf tool forces a workaround every day. For a {city} business the usual trigger is a spreadsheet that three people edit, a field team that cannot see stock, or a process that lives in someone's head.",
    "The apps we build for {city} companies are small on purpose: one job, done properly, with the data stored where you can reach it. Android and web, one code path for the parts that overlap.",
    "Before any screen is drawn, the scope lists the modules and who uses each one. That list is what gets priced, and it is also what keeps a {city} project from growing quietly in the background.",
    "Software bought off the shelf is priced for everyone, which is why it fits nobody exactly. A {city} team that has already bent a generic tool into shape usually knows which three screens it actually needs.",
    "The first question is not Android or web, it is where the work happens. A {city} business with people on site needs offline storage; one with people at desks needs a browser and a clean export.",
    "An app that replaces a paper form is a small project. An app that replaces a process, with roles, stock and reporting, is a different budget. Sorting the two apart early is most of the value of the first call.",
]

CITY_LINE = [
    "{city} is in {country} ({region}). {tz} {note}",
    "{city}, {region}, {country}. {tz} {note}",
    "{city} sits in {region}, {country}. {tz} {note}",
]
CITY_LINE_SAME = [
    "{city} is in {country}. {tz} {note}",
    "{city}, {country}. {tz} {note}",
]

OVERLAP_EXTRA = [
    "The table below uses a 09:00–17:00 working day in both places and ignores lunch, because a shared hour nobody uses is not an overlap.",
    "Both columns assume a normal 09:00–17:00 day. Daylight saving moves the {city} side twice a year, which is why there are two rows.",
    "The numbers are plain arithmetic on a 09:00–17:00 day, not a promise about response times.",
    "Read the table as the window when both offices are open, nothing more. What happens inside it is decided by the process below.",
]

OVERLAP_EXTRA_ZERO = [
    "The table below is short, and that is the point: on a normal 09:00–17:00 day the two offices never share an hour.",
    "Both columns assume a normal 09:00–17:00 day. In every time zone across {country} the result is the same: no shared hour.",
]

OVERLAP_PARA = {
    "zero": [
        "There is no hour when both working days are open. That is not a reason to add night calls: the build runs async-first, with a written handover note at the end of each Surabaya working day so the {city} team reads it at the start of theirs.",
        "No overlap at all. Instead of shifting someone's evening, the project moves on written handovers: what changed today, what is blocked, what we need from you, posted before Surabaya logs off.",
        "The two working days do not touch. The answer is a fixed daily note rather than a standing late-night call, and a scope specific enough that nobody has to guess what was agreed.",
    ],
    "small": [
        "One or two shared hours is not a working relationship on its own, so the project runs async-first. Each Surabaya working day ends with a written note: what changed, what is blocked, what we need from you.",
        "Two hours is enough for a weekly review, not for daily decisions. Everything else goes into the handover note, which is why the note is treated as a deliverable rather than a courtesy.",
        "With this little overlap, meetings are the expensive part. We keep one short call a week and put everything else in writing, time-stamped, in the same thread.",
    ],
    "medium": [
        "Three to five shared hours is workable for reviews, not for running the whole project on calls. The build is async-first: questions go out with the handover note at the end of the Surabaya day, and the answers are waiting when {city} starts.",
        "That window is enough for a design review or a demo. It is not enough to run the project by conversation, so decisions are written into the handover note the same day they are made.",
        "An overlap of this size suits a standing call and a demo. The rest of the day runs on written updates, which also leaves a record of why something changed.",
    ],
    "large": [
        "That is enough for a daily call if you want one. We still write the decisions down, because a call that only exists in memory is not a decision.",
        "This is close enough to a normal working day that a daily stand-up is realistic. The written note stays anyway: it is how a new person catches up without asking.",
        "With this much overlap the project can run like a local one — same-day answers, same-day fixes. The handover note stays as the record.",
    ],
}


def bucket(ov):
    if ov is None:
        return "zero"
    h = ov["hours"]
    if h < 3:
        return "small"
    if h < 6:
        return "medium"
    return "large"


ANGLE_WEB = [
    ("Quoting and enquiries",
     "If the website's job is to produce quotes, the form is the product. We build it with the fields you actually price from, route it to the right inbox, and send a copy to the customer so nobody wonders whether it arrived."),
    ("Catalogues that stay current",
     "A catalogue is only useful if it can be updated without a developer. Products, categories and filters are structured from the start, so adding an item is a form, not a code change."),
    ("Booking and appointments",
     "Appointment pages fail when they offer a time the business cannot serve. We connect the page to the calendar you already use, or build a simple slot table that you control."),
    ("Trust before the first call",
     "Case studies, real photos and a named contact do more than a stock hero image. The build leaves room for proof that gets updated, not a testimonials block frozen at launch."),
    ("Multi-language sites",
     "A second language is a content project with a technical tail: translated metadata, hreflang, and a review pass by someone who speaks it. It is scoped as its own line item."),
    ("Migrating an old site",
     "Redirects matter more than the redesign. The old URLs are mapped before launch so the pages that already rank keep their traffic instead of starting over."),
    ("Forms that reach a human",
     "A contact form that lands in an inbox nobody reads is a lost lead. We route enquiries to a named address, add a messaging fallback, and test the whole path before handover."),
    ("Speed on a phone",
     "Most first visits happen on a phone with a weak connection. Static pages, compressed images and no page-builder bloat are the difference between a visitor and a bounce."),
    ("Content you can edit",
     "If you will change prices weekly, you get an editing screen for prices. If the copy changes twice a year, a developer edit is cheaper than a CMS nobody logs into."),
    ("Local search basics",
     "A business profile, consistent opening hours and pages that name the areas you serve. Nothing exotic, and it is usually what decides whether you appear at all."),
    ("Payments and deposits",
     "Taking a deposit online means choosing a provider, handling failed payments and writing a refund rule. It is a scope line, not a checkbox."),
    ("Handover without lock-in",
     "Source files, accounts and a short document explaining the parts you will actually change. If you leave, the next developer starts from something readable."),
]

ANGLE_APP = [
    ("Field data collection",
     "Inspections, deliveries and readings happen where the signal is bad. The app stores locally and syncs when the phone finds a network, so a day's work is never typed twice."),
    ("Stock that matches the shelf",
     "Stock apps fail when the count drifts. We build a simple adjustment trail so every change has a reason and a name against it."),
    ("Offline-first by default",
     "When the work happens away from a desk, the local database is the source of truth and the server is the sync target, not the other way round."),
    ("Roles and permissions",
     "Who can see cost prices, who can void a sale, who can export. Roles are listed in the scope, because retrofitting them is expensive."),
    ("Barcode and printing",
     "Scanning and receipt printing depend on the hardware you already own. We test against your device rather than assume a generic driver."),
    ("Replacing spreadsheets",
     "The spreadsheet works because everyone knows it. The app has to keep the columns people rely on, then add the checks a spreadsheet cannot enforce."),
    ("Photos and evidence",
     "Site photos with timestamps, notes and a reference number. Useful for claims, and the reason many field apps exist in the first place."),
    ("Reporting for the office",
     "The app collects; the office needs a summary. A simple export or dashboard is scoped with the app, not promised later."),
    ("Google Play release",
     "Store listings need a privacy policy, screenshots and accurate data-safety answers. Preparing them is part of the release, not an afterthought."),
    ("Sync conflicts",
     "Two people editing the same record offline is a design problem, not a bug. The scope decides who wins and what the other person sees."),
    ("Device range",
     "Old Android phones are still in use. The build is checked on the versions your team actually carries, not just the newest emulator."),
    ("Maintenance after launch",
     "Android updates break things eventually. A maintenance agreement is optional and priced separately, so there is no automatic monthly fee."),
]

SCOPE_WEB = [
    ("Structure before design", "The page list is agreed first: home, services, proof, contact, plus whatever the sales conversation needs. A design without a page list is decoration."),
    ("Pages generated, not assembled", "The site is built as static HTML rather than rendered by a database on every request. It loads fast on a phone, the hosting bill stays small, and there is no admin login to attack."),
    ("English first, second language priced apart", "Translation adds metadata, hreflang and a review pass by someone who speaks the language. It is a separate line, not a hidden extra."),
    ("Contact routing that works", "Forms reach an inbox someone reads, with a messaging or booking option for buyers who prefer it."),
    ("On-page SEO written in", "Titles, descriptions, headings, internal links and a sitemap are written when the page is built, not patched in six months later."),
    ("Handover you can act on", "Source files, hosting and domain in your name, plus a short document covering the parts you will actually change."),
    ("Analytics that answer a question", "A small set of events tied to enquiries, not a dashboard nobody opens. It is set up once and explained at handover."),
    ("Accessibility basics", "Contrast, labelled form fields, keyboard navigation and readable type sizes. It also happens to be what search engines read."),
    ("A sensible weight budget", "Images are compressed and fonts are limited, so a page opens on a mid-range phone over mobile data."),
    ("A staging link and real review rounds", "You see the work on a URL, not in a status email. Revision rounds are counted in the scope."),
]

SCOPE_APP = [
    ("Module list first", "Each screen and each data flow is listed and priced. Nothing is estimated per hour, because hourly estimates reward the wrong behaviour."),
    ("Android or web, chosen on purpose", "A phone app when the work happens away from a desk; a browser when people need a keyboard and a bigger screen. Sometimes both, sharing one API."),
    ("Offline storage and sync", "Local data and a defined sync step, so a dropped connection does not lose a sale or an inspection."),
    ("Accounts and roles", "Login, roles and an audit trail for the actions that matter, kept as simple as the process allows."),
    ("Testing on real devices", "Not just an emulator. The build is checked on the screen sizes and Android versions your users actually carry."),
    ("Release under your account", "The Play Console account stays in your name, with the listing, privacy policy and data-safety form prepared before submission."),
    ("Data you can get out", "An export or a documented database schema, so the data is not trapped in an app you no longer control."),
    ("Privacy policy and store answers", "Both are written from the permissions the app actually requests, which is why they are drafted after the module list is fixed."),
    ("Crash reporting, if you want it", "Optional and explicit. It is a scope line, not something switched on by default."),
    ("Source handover", "The repository, the build steps and the signing setup are documented so another developer can continue."),
]

PROCESS_WEB = [
    [("Brief and scope", "You send the brief in English. We return a written scope: page list, what is included, what is not, price and dates."),
     ("Structure and design", "Wireframe of the page order, then the visual design. One review round here saves three later."),
     ("Build", "Pages, components, forms and SEO. Progress is visible on a staging URL, not described in a status email."),
     ("Review and handover", "Revision rounds from the scope, then the site goes live on your hosting with the source handed over.")],
    [("Scope in writing", "A page list, the inclusions, the exclusions, the price and the dates. You approve it before anything is built."),
     ("Wireframe, then design", "The order of the pages is settled before colour and type, because structure is what makes a site sell."),
     ("Build and show", "The site goes up on a staging URL early and stays there while it fills in, so feedback is about the real thing."),
     ("Launch and hand over", "DNS, redirects, forms and analytics checked on the live domain, then the source and accounts handed to you.")],
    [("First call", "Thirty minutes to understand what the site has to do and who it has to convince. No deck."),
     ("Written scope", "You get the page list and the price in one document. If the budget does not fit, the scope shrinks, not the quality."),
     ("Design and build", "One review round on structure, one on design, then the build with a staging link you can open any time."),
     ("Handover", "Launch checklist, redirect map, source files and a walkthrough recording you can send to a colleague.")],
]

PROCESS_APP = [
    [("Discovery", "Who uses the app, what they do in it, and what the current workaround costs. Output: a module list with a price against each block."),
     ("Prototype", "Screen flow and a clickable prototype before code, so the argument about the flow happens while it is still cheap."),
     ("Build", "Modules in the agreed order, with a working build on a test device from the first week."),
     ("Release", "Release build, store listing, privacy policy and data-safety answers, submitted under your own developer account.")],
    [("Module list", "Every screen and data flow is written down and priced. That document is the contract, not a proposal that changes later."),
     ("Clickable prototype", "You tap through the flow before a line of production code exists. Changes here cost minutes instead of weeks."),
     ("Build in slices", "Each slice is usable on a test device. You can show it to the people who will actually use it while it is still easy to change."),
     ("Store submission", "Screenshots, privacy policy, data-safety answers and a release build, submitted under your account.")],
    [("Map the work", "A short discovery session: who does what today, where it breaks, and which parts are worth automating first."),
     ("Agree the slices", "The module list is ordered so the most painful part ships first, not the easiest part."),
     ("Build and test", "Working builds on real devices throughout, with the test notes shared in the same thread as the handover note."),
     ("Launch and document", "Release, store listing, and a short document covering the build, the signing keys and how to ship an update.")],
]

PRICE_WEB = [
    "Starting prices are published on the <a href=\"/en/pricing/\">pricing page</a>: IDR 2,500,000 for a landing page or brochure site, IDR 4,500,000 for a company site with a service structure, IDR 7,500,000 for a larger site with a CMS and a second language. Prices are in Indonesian rupiah and payments are made via PayPal; each invoice states the amount and the currency, and the terms are written into the scope you approve.",
    "The published starting points are IDR 2,500,000, IDR 4,500,000 and IDR 7,500,000 depending on whether you need a landing page, a company site, or a larger build with a CMS and a second language. The figure for your scope is confirmed in writing before work starts. Invoices are in Indonesian rupiah, paid via PayPal, with the currency stated on each one.",
    "Three starting points are listed on the <a href=\"/en/pricing/\">pricing page</a> — IDR 2,500,000, IDR 4,500,000 and IDR 7,500,000 — and they map to a landing page, a company site, and a larger site with a CMS. What moves a quote up is listed separately rather than folded into a total. Payment is via PayPal, invoiced in Indonesian rupiah.",
]

PRICE_APP = [
    "Published starting points are on the <a href=\"/en/pricing/\">pricing page</a>: IDR 12,000,000 for a custom system MVP with up to five core modules, IDR 15,000,000 for an Android app MVP with up to eight screens. Larger builds are estimated per module. Prices are in Indonesian rupiah and payments are made via PayPal; each invoice states the amount and the currency.",
    "An Android app MVP starts at IDR 15,000,000 for up to eight screens; a custom system MVP starts at IDR 12,000,000 for up to five modules. Anything beyond that is estimated module by module, so the number grows with the scope rather than with the hours. Invoices are in Indonesian rupiah, paid via PayPal.",
    "The <a href=\"/en/pricing/\">pricing page</a> lists IDR 12,000,000 for a custom system MVP and IDR 15,000,000 for an Android app MVP. Both are starting points tied to a module count, not an hourly rate. Payment is via PayPal, invoiced in Indonesian rupiah with the currency stated on each invoice.",
]

LOCAL_WEB = [
    "In {country} the relevant privacy rules are {law}. {lawnote} If the site collects names, emails or phone numbers, the privacy notice and the data-handling answers are part of the build, not an afterthought. Quotes can be issued in {currency} where you prefer it, with the rupiah figure stated alongside.",
    "The privacy framework that applies to your visitors is {law}. {lawnote} That shapes the cookie notice, the retention wording and what the contact form is allowed to store. Quotes are available in {currency} with the rupiah figure alongside, and the invoice currency is fixed in the scope.",
    "Your customers are covered by {law}. {lawnote} In practice that means a privacy notice written for your site, not a copied template, and a contact form that collects only what you will use. Pricing can be quoted in {currency} with the rupiah equivalent shown.",
]

LOCAL_APP = [
    "The privacy rules that apply to your users are {law}. {lawnote} An app that stores personal data needs a privacy policy and an accurate data-safety declaration in the store listing; both are prepared as part of the release. Quotes can be issued in {currency} with the rupiah figure alongside.",
    "Your users are covered by {law}. {lawnote} That decides what the app may store on the device, what leaves it, and what the store listing has to declare. Quotes are available in {currency}, with the invoice currency fixed in the scope.",
    "The applicable framework is {law}. {lawnote} The store listing, the privacy policy and the in-app notice all have to agree with each other, which is why they are drafted together at the end of the build. Pricing can be quoted in {currency} alongside the rupiah figure.",
]

FAQ_WEB = [
    ("How much does a custom website cost for a {city} business?",
     "Published starting prices are IDR 2,500,000 for a landing page or brochure site, IDR 4,500,000 for a company site with a service structure, and IDR 7,500,000 for a larger site with a CMS and a second language. A written quote restates the figure for your scope before work starts."),
    ("How do you handle the time difference with {city}?",
     "{overlap} Decisions are written into the handover note, so nothing depends on someone remembering a call."),
    ("Do we need a company in Indonesia to work with you?",
     "No. The contract and the scope are in English, invoices are issued by PayPal, and the work is delivered to accounts you own."),
    ("Who owns the domain and hosting?",
     "You do. Domain and hosting are paid directly to the provider in your name, and we work inside accounts you control."),
    ("Can you work with our existing designer or marketing agency?",
     "Yes. We build a finished design, or work alongside an agency that keeps the brand and content side."),
    ("What happens if the scope changes mid-project?",
     "It is priced as a change before it is built. Small wording changes are absorbed; a new page or module gets its own line in the scope."),
    ("Do you write the copy?",
     "We can draft page copy from a brief, or build around copy you supply. Either way, the page structure is agreed before the words are written."),
    ("What do we get at handover?",
     "The source files, the hosting and domain accounts in your name, and a short document covering the parts you will edit yourself."),
]

FAQ_APP = [
    ("How much does a custom app cost for a {city} business?",
     "A custom system MVP starts at IDR 12,000,000 for up to five core modules. An Android app MVP starts at IDR 15,000,000 for up to eight screens. Larger integrations are estimated per module after the discovery call."),
    ("Do you publish the app under our account?",
     "Yes. The Google Play developer account stays in your name. We prepare the release build, the listing, the privacy policy and the data-safety answers, then submit under your account."),
    ("How do you handle the time difference with {city}?",
     "{overlap} Each Surabaya working day ends with a written note, so progress does not depend on a call."),
    ("Does the app work offline?",
     "When the work happens away from a desk, yes: data is stored locally and synced when the connection returns. That decision is made in the scope, not bolted on later."),
    ("What happens after release?",
     "The source and the release process are handed over. Maintenance is a separate agreement, so there is no automatic monthly fee after the build."),
    ("Can the app talk to our existing system?",
     "Usually, if that system has an API or a database you can export from. The integration is scoped as its own module with its own price."),
    ("Which Android versions do you support?",
     "It depends on the phones your team carries. The supported range is written into the scope after we check the devices in use."),
    ("Who owns the code?",
     "You do, once the final invoice is settled. The repository and signing keys are handed to you at the end of the build."),
]

HEADINGS = [
    dict(overlap="The time difference, in numbers", scope="What the build covers",
         process="How a project runs", price="Price and payment",
         local="Local details worth knowing", work="Related work"),
    dict(overlap="Working hours with {city}", scope="Scope",
         process="Delivery in four steps", price="What it costs",
         local="Rules that apply to your project", work="Work you can look at"),
    dict(overlap="How the day overlaps", scope="Included in the build",
         process="The process", price="Published prices",
         local="Compliance notes", work="Examples"),
    dict(overlap="Overlap with Surabaya", scope="What you get",
         process="From brief to handover", price="Cost",
         local="Local requirements", work="Recent projects"),
]

PORTFOLIO_WEB = [
    ("Toko Grosir Best", "/en/portfolio/tokogrosirbest/", "a wholesale store with 48 products, category pages and an order flow"),
    ("EventMedia.id", "/en/portfolio/eventmedia/", "an event catalogue with a vendor directory and paid listings"),
    ("Surendo", "/en/portfolio/surendo/", "a company profile for an energy business, with a product catalogue"),
    ("YOTarpaulin", "/en/portfolio/yoterpal/", "a manufacturer site with a product range and messaging enquiries"),
]

PORTFOLIO_APP = [
    ("Kokoh App Bangunan", "/en/portfolio/kokoh/", "an offline point-of-sale app for a building-materials store"),
    ("Bimbel Offline", "/en/portfolio/bimbelhub/", "a tutoring management app that runs with no internet permission at all"),
    ("Kasir Stok", "/en/portfolio/kasirstok/", "a cashier and stock app for small shops, released on Google Play"),
    ("DeviceScope", "/en/portfolio/devicescope/", "a device-information app published on Google Play"),
]


def desc_web(c):
    return ("Custom website development for %s businesses: page list and price agreed in writing, "
            "static-first build, PayPal invoicing." % c["name"])


def desc_app(c):
    return ("Custom application development for %s businesses: module list, written price, Android or web, "
            "released under your account." % c["name"])


def yaml_str(s):
    return '"' + s.replace("\\", "\\\\").replace('"', '\\"') + '"'


def build_page(c, kind, i, siblings):
    key = "%s-%s" % (kind, c["slug"])
    ov = best_overlap(c)
    h = HEADINGS[pick(key + "-head", len(HEADINGS))]
    intro = (INTRO_WEB if kind == "website" else INTRO_APP)[pick(key + "-intro", 6)].format(city=c["name"])
    same_region = c["region"].lower() == c["name"].lower()
    city_pool = CITY_LINE_SAME if same_region else CITY_LINE
    city_line = city_pool[pick(key + "-city", len(city_pool))].format(
        city=c["name"], region=c["region"], country=c["country"], tz=tz_sentence(c), note=c["tznote"])
    if bucket(ov) == "zero":
        extra = OVERLAP_EXTRA_ZERO[pick(key + "-extra0", len(OVERLAP_EXTRA_ZERO))].format(country=c["country"])
    else:
        extra = OVERLAP_EXTRA[pick(key + "-extra", len(OVERLAP_EXTRA))].format(city=c["name"])
    para = OVERLAP_PARA[bucket(ov)][pick(key + "-para", 3)].format(city=c["name"])
    angle = (ANGLE_WEB if kind == "website" else ANGLE_APP)[pick(key + "-angle", 12)]
    scope_pool = SCOPE_WEB if kind == "website" else SCOPE_APP
    start = pick(key + "-scope", len(scope_pool))
    scope = [scope_pool[(start + n) % len(scope_pool)] for n in range(6)]
    process = (PROCESS_WEB if kind == "website" else PROCESS_APP)[pick(key + "-proc", 3)]
    price = (PRICE_WEB if kind == "website" else PRICE_APP)[pick(key + "-price", 3)]
    local = (LOCAL_WEB if kind == "website" else LOCAL_APP)[pick(key + "-local", 3)].format(
        country=c["country"], law=c["law"], lawnote=c["lawnote"], currency=c["currency"])
    portfolio = PORTFOLIO_WEB if kind == "website" else PORTFOLIO_APP
    pstart = pick(key + "-work", len(portfolio))
    works = [portfolio[(pstart + n) % len(portfolio)] for n in range(2)]
    faq_pool = FAQ_WEB if kind == "website" else FAQ_APP
    fstart = pick(key + "-faq", len(faq_pool))
    faq = []
    for n in range(5):
        q, a = faq_pool[(fstart + n) % len(faq_pool)]
        faq.append((q.replace("{city}", c["name"]),
                    a.replace("{overlap}", overlap_answer(c)).replace("{city}", c["name"])))

    body = []
    body.append(intro)
    body.append(city_line)
    body.append("### " + h["overlap"].format(city=c["name"]))
    body.append(extra)
    body.append(table(c))
    body.append(para)
    body.append("### " + angle[0])
    body.append(angle[1])
    body.append("### " + h["scope"])
    body.append("\n".join("- **%s** — %s" % (t, d) for t, d in scope))
    body.append("### " + h["process"])
    body.append("\n".join("%d. **%s** — %s" % (n, t, d) for n, (t, d) in enumerate(process, 1)))
    body.append("### " + h["price"])
    body.append(price)
    body.append("### " + h["local"])
    body.append(local)
    body.append("### " + h["work"])
    body.append("\n".join("- [%s](%s) — %s." % (t, u, d) for t, u, d in works))

    if kind == "website":
        title = "Custom website development in %s" % c["name"]
        seo_title = "Custom website development, %s" % c["name"]
        h1 = "Custom website development for %s businesses" % c["name"]
        return front_matter(c, kind, title, seo_title, desc_web(c), h1,
                            "Custom website development", "a custom website",
                            "/en/services/custom-website-development/",
                            "Send a website brief", "/en/contact/?topic=website",
                            faq, siblings, "\n\n".join(body))
    title = "Custom app development in %s" % c["name"]
    seo_title = "Custom app development, %s" % c["name"]
    h1 = "Custom application development for %s businesses" % c["name"]
    return front_matter(c, kind, title, seo_title, desc_app(c), h1,
                        "Custom application development", "a custom app",
                        "/en/services/custom-application-development/",
                        "Send an app brief", "/en/contact/?topic=app",
                        faq, siblings, "\n\n".join(body))


def front_matter(c, kind, title, seo_title, desc, h1, service_label, service_short,
                 service_url, cta_text, cta_url, faq, siblings, body):
    if len(desc) > 152:
        desc = desc[:149].rsplit(" ", 1)[0] + "..."
    country_name = {"the United States": "United States", "the United Kingdom": "United Kingdom",
                    "the Netherlands": "Netherlands"}.get(c["country"], c["country"])
    lines = ["---", "layout: seo-article-en", "title: %s" % yaml_str(title),
             "seo_title: %s" % yaml_str(seo_title), "description: %s" % yaml_str(desc),
             "title_h1: %s" % yaml_str(h1), "city: %s" % yaml_str(c["name"]), "slug: %s" % yaml_str(c["slug"]),
             "region: %s" % yaml_str(c["region"]), "country_name: %s" % yaml_str(country_name),
             "country_code: %s" % yaml_str(c["code"]), "country_url: %s" % yaml_str(c["country_slug"]),
             "service_key: %s" % kind, "service_label: %s" % yaml_str(service_label),
             "service_short: %s" % yaml_str(service_short), "service_url: %s" % yaml_str(service_url),
             "cta_text: %s" % yaml_str(cta_text), "cta_url: %s" % yaml_str(cta_url),
             "permalink: /en/%s/%s/" % ("custom-website-development" if kind == "website" else "custom-application-development", c["slug"]),
             "lang: en", "faq:"]
    for q, a in faq:
        lines += ["  - q: %s" % yaml_str(q), "    a: %s" % yaml_str(a)]
    lines.append("siblings:")
    for s in siblings:
        lines += ["  - url: %s" % yaml_str(s["url"]), "    title: %s" % yaml_str(s["title"])]
    lines += ["---", "", body.strip(), ""]
    return "\n".join(lines)


def main():
    os.makedirs(OUT, exist_ok=True)
    for f in os.listdir(OUT):
        if f.endswith(".md"):
            os.remove(os.path.join(OUT, f))

    for i, c in enumerate(C):
        sibs_web, sibs_app = [], []
        for j in range(1, 11):
            other = C[(i + j * 7) % len(C)]
            sibs_web.append({"url": "/en/custom-website-development/%s/" % other["slug"],
                             "title": "Custom website development in %s" % other["name"]})
            sibs_app.append({"url": "/en/custom-application-development/%s/" % other["slug"],
                             "title": "Custom app development in %s" % other["name"]})
        open(os.path.join(OUT, "website-%s.md" % c["slug"]), "w", encoding="utf-8").write(
            build_page(c, "website", i, sibs_web))
        open(os.path.join(OUT, "app-%s.md" % c["slug"]), "w", encoding="utf-8").write(
            build_page(c, "app", i, sibs_app))
    print("%d cities, %d pages -> %s" % (len(C), len(C) * 2, OUT))


if __name__ == "__main__":
    main()
