"""The Cebu Coliseum content calendar, 12 Dec 2026 to 15 Feb 2027.
Edit here, then run build.py: it writes site/posts.js and renders every graphic.

Fields: id, date (YYYY-MM-DD), time, phase, pillar, fmt (Post, Carousel, Reel, Story), t (template),
g (graphic fields), cap (caption), cta, needs (what must be confirmed before it goes out)."""

TICKETS = "https://pinamatts.github.io/techsocials/cebu-coliseum/jason-scheff/?src=fb"
SITE = "https://pinamatts.github.io/techsocials/cebu-coliseum/?src=fb"
BOOK = "https://pinamatts.github.io/techsocials/cebu-coliseum/?src=fb#plan"
TAGS_SHOW = "#JasonScheffCebu #CebuColiseum #ChicagoTheBand #ValentinesInCebu"
TAGS_VENUE = "#CebuColiseum #CebuCity #SinceNineteen62"

PHASES = [
  {"k": "back", "name": "The arena is back", "from": "2026-12-12", "to": "2026-12-14", "goal": "Reintroduce the renewed Coliseum before the concert is announced, so the page has warm followers when tickets drop."},
  {"k": "announce", "name": "Announce and on-sale", "from": "2026-12-15", "to": "2026-12-18", "goal": "One loud moment: the announcement, then tickets. Every channel points at the on-sale date and time."},
  {"k": "gift", "name": "A Valentine date for Christmas", "from": "2026-12-19", "to": "2026-12-31", "goal": "Sell tickets as the Christmas gift: the Valentine's date that fits in a text message."},
  {"k": "build", "name": "January build", "from": "2027-01-01", "to": "2027-01-31", "goal": "Steady reasons to buy: the songs, the seats, the night out, paydays on the 15th and 30th, groups and companies."},
  {"k": "count", "name": "Countdown", "from": "2027-02-01", "to": "2027-02-12", "goal": "Urgency: days left, sections filling, everything a ticket holder needs on the night."},
  {"k": "after", "name": "After the show", "from": "2027-02-13", "to": "2027-02-15", "goal": "Thank the crowd, collect their photos, point them at the next event and the booking calendar."},
]

PILLARS = {
  "show": {"name": "The concert", "share": "55%", "why": "Sells tickets. Announce, on-sale, songs, countdown, know-before-you-go."},
  "venue": {"name": "The renewed arena", "share": "20%", "why": "Most of Cebu still remembers the old Coliseum. Show the renewal so people trust the night."},
  "book": {"name": "Book the arena", "share": "15%", "why": "The Coliseum's year-round income: graduations (March to May), company events, games."},
  "people": {"name": "Cebu's memories", "share": "10%", "why": "Six decades of graduations, games and concerts. Comments and shares grow the page for free."},
}

P = []
def post(id, date, time, phase, pillar, fmt, t, g, cap, cta="", needs=()):
    P.append(dict(id=id, date=date, time=time, phase=phase, pillar=pillar, fmt=fmt, t=t, g=g, cap=cap.strip(), cta=cta, needs=list(needs)))

# ---------- The arena is back ----------
post("01", "2026-12-12", "19:00", "back", "venue", "Post", "venue",
  dict(img="arena-live", kicker="Cebu Coliseum", h="Cebu's arena<br>is <em>back.</em>", sub="Renewed from the roof down. Concerts, graduations, games and company events, downtown on Sanciangko Street."),
  f"""Cebu's arena is back. 🏟️

New seats, a new roof, centralized air-conditioning and a FIBA-approved floor. The Coliseum you remember, renewed for the next sixty years.

See the arena, the seat plan and what's coming: {SITE}

{TAGS_VENUE}""", SITE)

post("02", "2026-12-13", "12:00", "back", "people", "Post", "venue",
  dict(img="1962", kicker="1 August 1962", h="Where Cebu has gathered for <em>six decades.</em>", sub="Fights, games, graduations and concerts. What's your Coliseum memory?", tone="archive"),
  f"""1 August 1962. The Cebu Coliseum is finished, downtown on Sanciangko Street.

Since then: boxing nights, basketball, graduations, concerts. Generations of Cebuanos have a story from inside these walls.

What's yours? Tell us in the comments: the year, the event, who you were with. We'll share our favourites. 👇

{TAGS_VENUE}""")

post("03", "2026-12-14", "19:00", "back", "venue", "Carousel", "split",
  dict(a="reno-floor", b="court-stage", la="2025", lb="Today", h="Renewed from the <em>roof down.</em>", sub="Reopened 6 September 2025"),
  f"""Before and after. ➡️ Swipe.

In 2025 the University of Cebu renewed the Coliseum: the old floor came up, new seats went in, a new roof went on, and the whole arena got centralized air-conditioning. It reopened on 6 September 2025.

Slide 1: the floor coming up. Slide 2: the arena today. Slides 3 to 5: the crew, the new seats, the jumbotron.

{TAGS_VENUE}""", needs=["Carousel slides 3 to 5 come from the renovation photos already on file"])

# ---------- Announce and on-sale ----------
post("04", "2026-12-15", "19:00", "announce", "show", "Post", "poster",
  dict(ribbon="Announcing", line="Live in Cebu", foot="Tickets soon · Every seat reserved"),
  f"""ANNOUNCING. 🎺

Jason Scheff, the voice of Chicago for 31 years, live at Cebu Coliseum.
📅 Friday, 12 February 2027. Valentine's weekend.

The songs you slow-danced to, sung by the man who sang them with Chicago from 1985 to 2016. No need to fly to Manila: he's coming to Cebu.

Tickets go on sale [DAY, DATE, TIME]. Turn on notifications for this page so you're first in line.

{TAGS_SHOW}""", needs=["Producer's go-ahead to announce", "On-sale date and time", "Official artist photo (press kit)"])

post("05", "2026-12-16", "12:00", "announce", "show", "Post", "seatmap",
  dict(h="Every chair <em>numbered.</em><br>Pick yours.", sub="The Coliseum's own seating plan. Choose your exact seat, pay by GCash, Maya or card, and your ticket lands on your phone."),
  f"""No guessing where you'll sit. 🎟️

Every one of the Coliseum's box seats is on the map with its real row and number. Tap a section, choose your exact chairs, side by side, and pay by GCash, Maya or card. Your ticket arrives on your phone.

Tickets open [DAY, DATE, TIME]: {TICKETS}

{TAGS_SHOW}""", TICKETS, needs=["On-sale date and time", "Ticket system live with the Coliseum's merchant account"])

post("06", "2026-12-17", "19:00", "announce", "book", "Post", "booking",
  dict(h="Graduation season <em>fills first.</em>", sub="Planning a 2027 commencement? March to May dates go early. See what's open and send your details in a minute.", img="commencement"),
  f"""Schools: graduation season fills first. 🎓

The Coliseum seats families in the Lower and Upper Box with the graduates on the floor, under centralized air-conditioning, with a stage and LED backdrop.

See which March to May dates are open and send your details. The team replies with a quote within one working day: {BOOK}

#CebuColiseum #Graduation2027 #CebuSchools""", BOOK)

post("07", "2026-12-18", "12:00", "announce", "show", "Post", "poster",
  dict(ribbon="On sale now", line="Live in Cebu", foot="Tickets from ₱[PRICE] · No booking fee", hot=True),
  f"""TICKETS ARE ON SALE. 🎟️

Jason Scheff of Chicago, live at Cebu Coliseum, Friday 12 February 2027.

✔️ Pick your exact seat on the arena map
✔️ GCash, Maya or card
✔️ Your ticket on your phone, no printing
✔️ No booking fee

Get yours: {TICKETS}

{TAGS_SHOW}""", TICKETS, needs=["Ticket prices", "On-sale date", "Payments live"])

# ---------- Christmas ----------
post("08", "2026-12-19", "19:00", "gift", "show", "Post", "gift",
  dict(h="Give a Valentine date <em>this Christmas.</em>", sub="Two seats. One night. The love songs a generation slow-danced to."),
  f"""13th month pay is in. The best gift this Christmas is a date. 🎁

Two seats to Jason Scheff of Chicago, Friday 12 February 2027, Valentine's weekend at Cebu Coliseum.

It's on your phone a minute after you pay, so you can wrap it, text it, or keep it a surprise until Noche Buena.

{TICKETS}

{TAGS_SHOW} #ChristmasGift""", TICKETS, needs=["On sale"])

post("09", "2026-12-20", "19:00", "gift", "show", "Post", "song",
  dict(song="Will You Still Love Me?", year="1986", note="Chicago's top-ten ballad, with Jason Scheff on lead vocal"),
  f"""1986. A new voice at the front of Chicago, and a ballad that went top ten: "Will You Still Love Me?" 🎶

That voice was Jason Scheff's. On 12 February he's at Cebu Coliseum.

Who did you slow-dance with to this one? Tag them. 👇

{TICKETS}

{TAGS_SHOW}""", TICKETS, needs=["Check chart claim against a source before posting"])

post("10", "2026-12-21", "19:00", "gift", "show", "Carousel", "info",
  dict(h="Your seat in <em>three taps.</em>", rows=[["Pick", "Tap a section on the arena map and choose your exact chairs."], ["Pay", "GCash, Maya or card. Seats are held for 8 minutes while you pay."], ["Show", "Your ticket opens on your phone. The QR code changes, so screenshots can't be copied."]]),
  f"""Buying your seat takes about a minute. 📱

1️⃣ Pick: tap a section on the arena map, choose your exact chairs
2️⃣ Pay: GCash, Maya or card (we hold your seats for 8 minutes)
3️⃣ Show: your ticket is on your phone, with a live QR code that can't be screenshotted and resold

{TICKETS}

{TAGS_SHOW}""", TICKETS, needs=["Confirm the 8-minute hold and live QR are in the final system"])

post("11", "2026-12-23", "12:00", "gift", "show", "Post", "gift",
  dict(h="Last-minute gift? <em>It fits in a text.</em>", sub="No shipping. No wrapping. Two seats on their phone tonight.", stub="Admit two"),
  f"""Still short one gift? 🎄

No shipping, no traffic, no wrapping paper. Two seats to Jason Scheff of Chicago, on their phone tonight.

{TICKETS}

{TAGS_SHOW} #LastMinuteGift""", TICKETS, needs=["On sale"])

post("12", "2026-12-24", "18:00", "gift", "people", "Post", "greeting",
  dict(h="Maayong <em>Pasko!</em>", sub="From all of us at Cebu Coliseum. Thank you for sixty-four years of gathering here."),
  f"""Maayong Pasko, Cebu! ⭐

From all of us at the Coliseum: thank you for sixty-four years of games, graduations and concerts. See you in 2027.

{TAGS_VENUE}""")

post("13", "2026-12-27", "19:00", "gift", "show", "Post", "artist",
  dict(big="31", unit="years", h="at the front of <em>Chicago.</em>", facts=[["1985", "Joins Chicago on lead vocals and bass"], ["2016", "Steps away after 31 years"], ["2027", "Live at Cebu Coliseum, 12 Feb"]]),
  f"""Thirty-one years. 🎸

Jason Scheff joined Chicago in 1985 on lead vocals and bass, stepping into Peter Cetera's place, and stayed until 2016.

On 12 February 2027, he brings those songs to Cebu.

{TICKETS}

{TAGS_SHOW}""", TICKETS)

post("14", "2026-12-29", "19:00", "gift", "show", "Post", "poll",
  dict(h="Which Chicago song <em>is yours?</em>", opts=["The first-dance song", "The breakup song", "The road-trip song", "The one Mama played"]),
  f"""Every Chicago fan has one song that's theirs. 💬

Is it the first-dance song? The breakup song? The road-trip song? The one Mama played on Sunday mornings?

Tell us the title and the story in the comments. 👇

{TAGS_SHOW}""")

post("15", "2026-12-31", "18:00", "gift", "show", "Post", "statement",
  dict(kicker="Happy New Year", h="Your first date of 2027: <em>12 February.</em>", sub="Jason Scheff of Chicago · Cebu Coliseum"),
  f"""Happy New Year, Cebu! 🎆

Already have your first date of 2027? 12 February, Cebu Coliseum, Jason Scheff of Chicago.

{TICKETS}

{TAGS_SHOW}""", TICKETS)

# ---------- January ----------
post("16", "2027-01-03", "19:00", "build", "show", "Carousel", "seatmap",
  dict(h="Lower Box or <em>Upper Box?</em>", sub="Lower Box, rows A to H: closest to the floor. Upper Box, rows I to N: the full view, the best price.", legend=True),
  f"""Where should you sit? A quick guide. 🗺️

🟡 Lower Box, rows A to H: closest to the floor and the stage
🔵 Upper Box, rows I to N: the whole arena in view, the best price
🎤 Floor: right in front of the stage

Every seat is numbered, and you choose the exact one: {TICKETS}

{TAGS_SHOW}""", TICKETS, needs=["Floor layout from the producer", "Final tier names and prices"])

post("17", "2027-01-05", "19:00", "build", "venue", "Post", "venue",
  dict(img="arena-empty", kicker="Renewed 2025", h="Cool air. <em>New seats.</em>", sub="Centralized air-conditioning and new seats in every box. Bring a jacket, not a fan."),
  f"""Remember fanning yourself through a whole game at the old Coliseum? 😅

Not anymore. The renewed arena has centralized air-conditioning and new seats throughout. Bring a jacket, not a fan.

{SITE}

{TAGS_VENUE}""", SITE)

post("18", "2027-01-07", "19:00", "build", "show", "Post", "song",
  dict(song="What Kind of Man Would I Be?", year="1989", note="Another Chicago ballad led by Jason Scheff"),
  f"""1989: "What Kind of Man Would I Be?" 🎶

Another Chicago ballad with Jason Scheff singing lead. Five weeks from now, he sings in Cebu.

{TICKETS}

{TAGS_SHOW}""", TICKETS, needs=["Check lead vocal credit and year against a source", "Ask the producer if the song is in the Cebu set"])

post("19", "2027-01-09", "12:00", "build", "book", "Post", "booking",
  dict(h="Kick off 2027 <em>together.</em>", sub="Company assemblies, sales rallies and awards nights. Stage, screens and air-conditioning, downtown.", img="court-stage"),
  f"""Planning your company's 2027 kickoff? 🏢

The Coliseum holds your whole team under one roof: stage and screens for keynotes and awards, centralized air-conditioning, downtown where everyone can get to.

See open dates and send your details: {BOOK}

#CebuColiseum #CompanyEvents #CebuBusiness""", BOOK)

post("20", "2027-01-12", "19:00", "build", "show", "Post", "statement",
  dict(kicker="Barkada night", h="Four seats. <em>Side by side.</em>", sub="The seat map picks the best block together for you."),
  f"""Going with the barkada? 👯

Choose how many tickets and the seat map finds the best seats together, side by side. No splitting up across the arena.

{TICKETS}

{TAGS_SHOW}""", TICKETS)

post("21", "2027-01-14", "19:00", "build", "show", "Post", "countdown",
  dict(n="4", unit="weeks", note="Payday treat: two seats, one night."),
  f"""Four weeks to go, and payday is tomorrow. 💸

Treat yourselves: two seats, one Valentine's night with the voice of Chicago.

{TICKETS}

{TAGS_SHOW}""", TICKETS)

post("22", "2027-01-16", "19:00", "build", "venue", "Post", "venue",
  dict(img="facade", kicker="Getting there", h="Downtown. <em>Off Colon.</em>", sub="128 Sanciangko St. Ride-hail drop-off at the front, jeepney routes a short walk away."),
  f"""Getting to the Coliseum is easy. 📍

128 Sanciangko St., Pahina Central, Cebu City. Ride-hail and taxis drop off at the front. Jeepney routes to Colon and Carbon pass a short walk away.

There's no parking inside, so plan drop-off or nearby pay parking.

Map: https://maps.google.com/?q=10.2967879,123.8954955

{TAGS_VENUE}""")

post("23", "2027-01-19", "19:00", "build", "show", "Post", "statement",
  dict(kicker="Tag them", h="Who would you <em>slow-dance with?</em>", sub="Jason Scheff of Chicago · 12 February · Cebu Coliseum"),
  f"""One question: who would you slow-dance with to Chicago? 💛

Tag them. Then maybe buy two seats.

{TICKETS}

{TAGS_SHOW}""", TICKETS)

post("24", "2027-01-21", "19:00", "build", "show", "Post", "info",
  dict(h="Treat your team <em>this Valentine's.</em>", rows=[["10+", "Group bookings for companies, clubs and families"], ["1", "One invoice and an official receipt"], ["Seats", "Blocks kept together in the section you choose"]]),
  f"""Rewarding your team this Valentine's? 🏢💛

Group bookings for companies, clubs and families: seats kept together, one invoice and an official receipt.

Message the page or email cebucoliseumcomplex@gmail.com with how many seats and which section.

{TAGS_SHOW}""", needs=["Group booking policy: minimum size, discount if any, who handles it"])

post("25", "2027-01-23", "12:00", "build", "people", "Post", "venue",
  dict(img="grads-stands", kicker="Graduated here?", h="Show us your <em>Coliseum photo.</em>", sub="Graduation, a game, a concert. Post it in the comments."),
  f"""Did you graduate at the Coliseum? 🎓 Watch a game? Your first concert?

Post your old photo in the comments with the year. We'll feature our favourites on the page.

{TAGS_VENUE} #ThrowbackCebu""")

post("26", "2027-01-26", "19:00", "build", "show", "Post", "countdown",
  dict(n="17", unit="days", note="Sections are filling. Pick yours while there's a choice."),
  f"""17 days. ⏳ Sections are filling, so pick your seat while you still have a choice.

{TICKETS}

{TAGS_SHOW}""", TICKETS, needs=["Real sales numbers before saying sections are filling"])

post("27", "2027-01-30", "12:00", "build", "show", "Post", "countdown",
  dict(n="13", unit="days", note="Payday. The date is set. Are your seats?"),
  f"""Payday, and 13 days to go. 💸

The date is set. Are your seats?

{TICKETS}

{TAGS_SHOW}""", TICKETS)

# ---------- Countdown ----------
post("28", "2027-02-01", "12:00", "count", "show", "Post", "statement",
  dict(kicker="February", h="Love month <em>starts here.</em>", sub="Eleven days to Jason Scheff of Chicago."),
  f"""It's February. 💛 Eleven days to the voice of Chicago at Cebu Coliseum.

{TICKETS}

{TAGS_SHOW}""", TICKETS)

post("29", "2027-02-02", "19:00", "count", "show", "Post", "countdown",
  dict(n="10", unit="days"),
  f"""10 days. 🎺

{TICKETS}

{TAGS_SHOW}""", TICKETS)

post("30", "2027-02-04", "19:00", "count", "show", "Carousel", "info",
  dict(h="Know before <em>you go.</em>", rows=[["[TIME]", "Gates open. The show starts at [TIME]."], ["ID", "Bring a valid ID. Small bags only, checked at entry."], ["Phone", "Your ticket is on your phone. Charge it."]]),
  f"""Know before you go. 📋

🚪 Gates open at [TIME], show at [TIME]
🪪 Bring a valid ID. Small bags only, checked at entry
📱 Your ticket is on your phone, so charge it
🚫 No outside food or drinks, no professional cameras

{TAGS_SHOW}""", needs=["Show time and gate time", "House rules confirmed by the Coliseum"])

post("31", "2027-02-05", "19:00", "count", "show", "Post", "countdown",
  dict(n="7", unit="days", note="One week. Valentine's weekend."),
  f"""One week. 💛

{TICKETS}

{TAGS_SHOW}""", TICKETS)

post("32", "2027-02-07", "19:00", "count", "show", "Post", "countdown",
  dict(n="5", unit="days"),
  f"""5 days to Jason Scheff of Chicago. 🎶

{TICKETS}

{TAGS_SHOW}""", TICKETS)

post("33", "2027-02-09", "19:00", "count", "show", "Post", "countdown",
  dict(n="3", unit="days", note="Plan your ride: drop-off at the front, no parking inside."),
  f"""3 days. 🚗 Plan your ride: drop-off is at the front on Sanciangko St., and there's no parking inside the Coliseum.

{TICKETS}

{TAGS_SHOW}""", TICKETS)

post("34", "2027-02-10", "19:00", "count", "show", "Post", "countdown",
  dict(n="2", unit="days", note="Last seats in some sections."),
  f"""2 days. 🎟️ Last seats in some sections.

{TICKETS}

{TAGS_SHOW}""", TICKETS, needs=["Real availability before saying 'last seats'"])

post("35", "2027-02-11", "19:00", "count", "show", "Post", "countdown",
  dict(n="1", unit="day", note="Tomorrow. Charge your phone: your ticket lives there."),
  f"""Tomorrow. 💛 Charge your phone: your ticket lives there.

{TICKETS}

{TAGS_SHOW}""", TICKETS)

post("36", "2027-02-12", "10:00", "count", "show", "Post", "poster",
  dict(ribbon="Tonight", line="Live in Cebu", foot="Gates [TIME] · Show [TIME]", hot=True),
  f"""TONIGHT. 🎺💛

Jason Scheff of Chicago, live at Cebu Coliseum.
🚪 Gates [TIME] · 🎤 Show [TIME]

Last seats: {TICKETS}

{TAGS_SHOW}""", TICKETS, needs=["Show time and gate time"])

# ---------- After ----------
post("37", "2027-02-13", "12:00", "after", "people", "Carousel", "statement",
  dict(kicker="Thank you, Cebu", h="What a <em>night.</em>", sub="Post your photos and videos in the comments. We'll share our favourites."),
  f"""Thank you, Cebu. 💛

What a night. Post your photos and videos from the show in the comments and tag who you were with. We'll share our favourites this week.

{TAGS_SHOW}""", needs=["Show photos from our photographer for slides 2 to 10"])

post("38", "2027-02-15", "19:00", "after", "book", "Post", "booking",
  dict(h="Your event <em>next.</em>", sub="Concerts, graduations, games and company events. See which dates are open.", img="floor-chairs"),
  f"""After a night like that: what's next at the Coliseum? 🏟️

Promoters, schools and companies: see which dates are open and send your event details. The team replies with a quote within one working day.

{BOOK}

#CebuColiseum""", BOOK)

# ---------- Reels (briefs, each with a cover) ----------
REELS = [
  dict(id="R1", date="2026-12-12", time="20:00", phase="back", pillar="venue", title="From Colon Street to your seat in 30 seconds",
       brief="One continuous phone shot: Sanciangko St. facade, the lobby, the tunnel, the arena opening up. No music bed, natural sound. Text on screen: 'Cebu's arena is back.'"),
  dict(id="R2", date="2026-12-15", time="20:00", phase="announce", pillar="show", title="The announcement reel",
       brief="Producer's footage or official clip of Jason Scheff (ask for a 15 to 30 second tour teaser). End card: date, venue, on-sale time."),
  dict(id="R3", date="2027-01-10", time="20:00", phase="build", pillar="show", title="What your seat sees",
       brief="Film the stage view from Lower Box Group 5 row A, Group 1 row H and Upper Box Group 5 row N. Caption each with the section. Ends on the seat map."),
  dict(id="R4", date="2027-01-24", time="20:00", phase="build", pillar="people", title="'What's your Chicago song?' outside the Coliseum",
       brief="Vox pop on Sanciangko and Colon: ask passers-by their Chicago song, cut to the best five answers. Consent from everyone on camera."),
  dict(id="R5", date="2027-02-11", time="20:00", phase="count", pillar="show", title="Load-in day",
       brief="Timelapse of the stage going up, the sound check (if the producer allows), the chairs on the floor. Text: 'Tomorrow.'"),
  dict(id="R6", date="2027-02-14", time="20:00", phase="after", pillar="people", title="The night, in 45 seconds",
       brief="Crowd arriving, the first song, phones up, couples dancing in the aisles, the encore. Clear music rights with the producer before using show audio."),
]

STORIES = [
  ("Every post day", "Share the feed post to Stories with a link sticker to the ticket page."),
  ("On-sale day", "Countdown sticker set a week ahead; a 'Tickets are live' story at the exact minute."),
  ("Every Monday in January", "Poll: 'Lower Box or Upper Box?', 'Which song first?', 'Who's your date?'"),
  ("Last 10 days", "One story a day with the countdown graphic in 9:16."),
  ("Show day", "Gates, queue, stage, crowd: 8 to 12 stories through the night, saved to a 'Jason Scheff' highlight."),
]
