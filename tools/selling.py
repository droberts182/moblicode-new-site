"""What experience is worth to the customer, page by page, plus the closing offer at the foot of each page.
build.py puts EDGE after the first section of a page (or after the section numbered in AFTER), and CLOSE at the end.
Keep every claim true: no invented numbers, clients, results or guarantees."""
from details import ps, ul, ol, cards, table

def two(*c): return cards(*c).replace('pg-cards', 'pg-cards two', 1)
def proof(text): return f'<p class="proof-line">{text}</p>'

EDGE = {
'services': [
 ('What an experienced developer saves you', ps('The expensive mistakes in an app project rarely look like mistakes when they’re made. They’re an early choice that seemed fine, and that costs months to undo. Knowing which choices those are is what you’re hiring.') + two(
   ('Money, by building the right thing first','We help you separate what the first version needs from what can wait. The cheapest feature is the one you find out you don’t need.'),
   ('Time, by seeing problems early','Payments, permissions, store rules and old data cause trouble late in a project if nobody raises them. We raise them during the scope, when a change costs a conversation.'),
   ('Rework, by choosing tools that last','Our founder has watched mobile tools come and go for nearly two decades. We build on the ones Apple and Google support themselves, so your app isn’t tied to a passing trend.'),
   ('Worry, by having one team to call','The app, the server, the design and the store launch are all ours. If something goes wrong, nobody points at someone else.')) + proof('See it in practice: <a href="/work/">apps we’ve worked on</a>, from a federal travel app with millions of downloads to software that runs whole houses.')),
],
'ios-app-development': [
 ('What nearly two decades of mobile experience brings', ps('Apple’s platforms have changed enormously since the early days of the App Store: new languages, new screen sizes, new rules, new ways to pay. A developer who has worked through those changes knows how to build an app that’s ready for the next one.') + two(
   ('It feels right in the hand','People can’t always say why an app feels cheap. It’s the slight delay, the odd gesture, the keyboard covering the button. We know where to look for those things.'),
   ('It survives real life','A call arrives halfway through a payment. The signal drops in an elevator. Storage is full. We plan for these moments, because your customers will have them.'),
   ('It’s built for review','We know what Apple asks for and design around it from the first week, so launch isn’t where you discover a problem.'),
   ('It’s ready for new iPhones','Using Apple’s own tools the way they’re intended means yearly iOS updates are usually maintenance and not a rebuild.')) + proof('Proof you can hold: <a href="/work/mytsa/">MyTSA</a>, the official TSA app for iPhone, has been downloaded millions of times.')),
],
'android-app-development': [
 ('Why experience matters more on Android', ps('Android gives you the widest reach and the most ways for an app to go wrong. Much of what separates a dependable Android app from a frustrating one never appears in a tutorial. You learn it from real phones and real users.','Our founder has been at it since before the first Android phone went on sale. An early app, FriendPolls, let people poll their friends about anything from favorite activities to hobbies. It scored in the 75th percentile in <a href="https://android-developers.googleblog.com/2008/05/android-developer-challenge-round-i.html" target="_blank" rel="noopener">Google’s first Android Developer Challenge</a> in 2008.') + two(
   ('We know where apps break','Battery savers that delay alerts, permissions that changed between versions, cameras that behave differently. We check these before your customers find them.'),
   ('Your app belongs on Android','Android owners notice an iPhone design squeezed onto their phone. We use the menus, gestures and habits they already know.'),
   ('One plan for both platforms','Because we build iPhone apps too, we design the backend and features so both apps share the work and stay in step.'),
   ('A calmer launch','Google’s forms, testing rules and account checks take time. We start them early, so they don’t hold up your release date.')) + proof('In the store now: <a href="/work/sober-manager/">Sober Manager</a>, a native Kotlin app that owners, staff and residents each use differently.')),
],
'business-app-development': [
 ('You’re hiring judgment, not just code', ps('Many developers can build the screen you describe. The value of an experienced one is in the questions that come first: why is this done three times, who really needs to approve it, and what happens on the day it goes wrong?') + two(
   ('We learn the job before we design it','We ask how the work happens on a bad day as well as a good one. The exceptions are what break most business software.'),
   ('We build for the person in the field','Big buttons, few steps and no signal required. If it’s slower than paper, your team won’t use it, and you’ll have paid for nothing.'),
   ('We protect what you already have','Your existing records can usually come with you, and the software you like can stay where a connection is possible.'),
   ('We plan for growth','More staff, a second location or a new service shouldn’t mean starting again. That’s decided in how the data is designed on day one.')) + proof('We’ve done this for a business with a lot of moving parts. <a href="/work/sober-manager/">Sober Manager</a> replaces spreadsheets, group texts and paper logs with one system for beds, rent, shift notes and messages.')),
],
'ai-app-development': [
 ('Experience with AI, and with everything around it', ps('Connecting an app to an AI service takes an afternoon. Making it useful, affordable and safe for your customers is an engineering job, and that’s where nearly two decades of building software shows.') + two(
   ('We’ve put it in front of real people','AI is live in apps we’ve built: a mindfulness guide in a mental-health app, and an assistant that answers managers’ questions about their houses.'),
   ('We’ll tell you when not to use it','If a simple search or a button would do the job better, we’ll say so. You save the build and the monthly bill.'),
   ('We keep costs under control','The right model for each task, limits per person and saved answers. You’ll have an estimate before you commit.'),
   ('We guard your data and your name','The assistant only sees what the person asking is allowed to see, and it’s tested on awkward questions before your customers ask them.')) + proof('See both: <a href="/work/launch-to-wellness/">Launch to Wellness</a> and <a href="/work/sober-manager/">Sober Manager</a>.')),
],
'backend-development': [
 ('The part where experience matters most', ps('You can redesign a screen in a day. A poorly planned database can hold a business back for years. It’s also the part a client can’t see, so it helps to have someone who has built these systems and lived with the results.') + two(
   ('It stays fast as you grow','A search that’s instant with a hundred records can crawl with a hundred thousand. We design for the number you’re hoping for.'),
   ('It keeps private things private','Every request is checked on the server. A clever customer changing a web address shouldn’t see anyone else’s account.'),
   ('It gets money right','Payments fail, repeat and get refunded. We handle each case, so your records match what customers were really charged.'),
   ('It can be handed over','Widely used tools, clear structure and accounts in your name. You stay with us because it’s working, not because you’re stuck.')) + proof('One example: <a href="/work/recruitfluency/">RecruitFluency</a> runs two phone apps, two web tools, subscriptions and automated email from a single backend.')),
],
'game-development': [
 ('What experience adds to a small game', ps('Most game ideas are fun to describe. Far fewer are fun to hold. An experienced developer gets to that answer quickly, and spends your budget on the parts players notice.') + two(
   ('The fun is tested first','You play a rough version before paying for art and levels. If the idea needs to change, that’s the cheapest moment to find out.'),
   ('It stays smooth','We know what makes a game stutter or a phone run hot, and we build around it from the beginning.'),
   ('It’s finished properly','Pausing for a phone call, saving progress and restoring a purchase aren’t exciting. Players leave bad reviews when they’re missing.'),
   ('It’s ready to sell','We help you choose how to charge, prepare the store listing and get through review.')) + proof('Made in-house: <a href="/work/gravball/">Gravball HD</a>, with its physics, levels, menus and art all produced by us.')),
],
'los-angeles-app-development': [
 ('Senior experience, without the big-agency price', ps('At a large agency, the experienced people may win the work while someone junior does it. Here, the experience is in the work itself.') + two(
   ('A founder who builds','Moblicode was founded by a Georgia Tech graduate with a computer science background, who scored in the 75th percentile in Google’s first Android Developer Challenge in 2008.'),
   ('A direct line','You talk to the people making your app. Questions get a real answer, often on the same call.'),
   ('Competitive, fair pricing','No layers of account management to pay for. You get a fixed quote and can see what it covers.'),
   ('The full range of skills','Design, iPhone, Android, backend, web tools and store launch, so you don’t have to assemble a team yourself.')) + proof('Clients rate us 5.0 on Google and Yelp. <a href="/reviews/">Read what they say</a>.')),
],
'industries': [
 ('New to your industry, or not, experience carries over', ps('Our work already spans federal travel, mental health, college sports, housing and games. That range is useful to you: a problem that’s new in your field has often been solved in another.') + two(
   ('We ask better questions, sooner','Who can see this? What if they’re offline? What does the law say? We know which answers change the design.'),
   ('We respect the rules','Health privacy, NCAA contact windows and store policies have all shaped apps we’ve worked on. We plan for rules at the start.'),
   ('We bring ideas you haven’t seen','Combining live reports with past patterns helps travelers in an airport line. It could work just as well in your waiting room.'),
   ('We speak plainly','You’re the expert in your business. We explain our side in words that let you make the decisions.'))),
],
'app-store-submission': [
 ('Why have an experienced team handle your launch', ps('You only get one first impression in the store. A rejection in launch week, or a crash in the first reviews, is hard to recover from. Most of these problems are predictable if you’ve been through the process before.') + two(
   ('We check before Apple and Google do','We compare your app with the current rules before it’s submitted and fix what a reviewer is likely to question.'),
   ('We speak their language','When a reviewer has a concern, a clear, specific reply matters. We write it and deal with the follow-up.'),
   ('We help people choose you','Your name, subtitle and first screenshots do the selling. We write them for customers, with the words they search for.'),
   ('We set it up to be yours','Accounts, certificates and listings belong to your company, so you’re never held hostage by a developer.')) + proof('Already have a finished app that keeps getting rejected? <a href="/#contact">Send us the message from Apple or Google</a> and we’ll tell you what we think it needs.')),
],
'why-build-a-mobile-app': [
 ('Getting these results takes the right build', ps('None of those benefits come from simply having an app. They come from an app people keep. Whether yours is one of them depends on decisions that an experienced developer has made many times before.') + two(
   ('Choosing the reason to come back','We look for the one thing your customers do often, and build the app around that.'),
   ('Making the first minute count','No long forms, no wall of permissions. People see why it’s useful straight away.'),
   ('Sending messages people welcome','Notifications can bring customers back or get you deleted. We design them to be worth reading.'),
   ('Measuring what matters to you','We agree what success looks like before we build, so you can see whether the app is paying for itself.'))),
],
'about': [
 ('What that experience means for your project', two(
   ('You benefit from lessons already learned','Rules change, platforms change, and good ideas don’t always work. A long career teaches you to see that coming, and you get the benefit without paying for the lessons.'),
   ('You get a real engineer','A computer science background means decisions about data, speed and security come from understanding, not guesswork.'),
   ('You hear the truth early','It takes confidence to tell a client that a favorite feature isn’t worth the money. We’d rather do that than take your money for it.'),
   ('You get modern work','Long experience only helps if it’s current. We build with SwiftUI, Jetpack Compose and today’s AI tools, with <a href="/ai-development/">real architecture and code review</a> behind them.')) + proof('The work speaks for itself: <a href="/work/">see featured projects</a>.')),
],
'faq': [
 ('What you’re paying for', ps('Two quotes can look alike and buy very different things. Here’s what an experienced developer’s price includes that a cheaper one may leave out.') + table(('What you get','Why it saves you money'),
   ('Advice on what not to build','Every feature you skip is one you don’t pay to build, test and maintain'),
   ('A scope written in plain English','Fewer misunderstandings, which are a common reason for going over budget'),
   ('Sound structure from the start','The second version builds on the first, so you don’t pay for it twice'),
   ('Testing on real devices','Problems are fixed before they turn into refunds and bad reviews'),
   ('Someone who can be reached afterward','A small issue stays small')) + ps('The lowest quote can be the right one. Before you accept it, ask what happens when something breaks, and who fixes it.')),
],
'work': [
 ('What this work means for your app', ps('These projects are very different from one another, and that’s the point. Each one tested a skill that yours may need.') + table(('If your app needs to…','We’ve done it in'),
   ('Work for the general public, with no instructions','<a href="/work/mytsa/">MyTSA</a>'),
   ('Handle a sensitive subject with care','<a href="/work/launch-to-wellness/">Launch to Wellness</a>'),
   ('Serve several kinds of user and take subscriptions','<a href="/work/recruitfluency/">RecruitFluency</a>'),
   ('Run a business from end to end, with payments','<a href="/work/sober-manager/">Sober Manager</a>'),
   ('Use AI in a live product','<a href="/work/launch-to-wellness/">Launch to Wellness</a> and <a href="/work/sober-manager/">Sober Manager</a>'),
   ('Feel fast and look original','<a href="/work/gravball/">Gravball HD</a>'))),
],
'reviews': [
 ('Why clients come away happy', ps('Good reviews come from the way a project is run. Experience helps here too, because we’ve learned what makes clients nervous and what puts them at ease.') + two(
   ('No surprises on price','A fixed quote, agreed in writing before the build.'),
   ('No long silences','Something new to try every two weeks.'),
   ('No jargon','Every choice explained with its cost and its benefit.'),
   ('No yes-men','If an idea won’t work, you’ll hear it from us before you hear it from your customers.'))),
],
'work/mytsa': [
 ('What it takes to build for millions', ps('A small flaw in an app used by a few people is an annoyance. In an app with millions of downloads, it’s thousands of frustrated travelers. Working at that scale teaches habits we bring to every project, whatever its size.') + two(
   ('Nothing needs explaining','If a person in a hurry can’t work it out in seconds, the design isn’t finished.'),
   ('Every phone counts','Old models, large text and weak airport signal are normal conditions, not special cases.'),
   ('Accuracy is everything','People make real decisions from what’s on the screen, so it has to be clear and current.'),
   ('Your brand is on the line','An official app speaks for the organization behind it. Yours will speak for your business.'))),
],
'work/launch-to-wellness': [
 ('Why a project like this needs experience', ps('An AI chatbot is easy to demonstrate and hard to get right, above all for people who may be having a difficult day. The skill is in the judgment around it.') + two(
   ('Knowing where AI should stop','Good limits are designed, tested and written down. They don’t appear by themselves.'),
   ('Making technology feel calm','Fewer choices, gentle wording and no clutter take more care than adding features.'),
   ('Keeping people at the center','The app supports the care team’s work and makes it easier to reach them.'),
   ('Building for two platforms','Clients get the same support on iPhone and Android.'))),
],
'work/recruitfluency': [
 ('Why it takes an experienced team', ps('Many developers can build one app. A platform is different: several products that have to agree with one another every second of the day. That’s a job for people who can see the whole system.') + two(
   ('One source of truth','Two phone apps and two web tools share a single backend, so nobody sees yesterday’s information.'),
   ('Rules built in','NCAA contact windows are enforced by the system and don’t rely on someone’s memory.'),
   ('Paying customers from day one','Subscriptions work across Apple and Google, with several tiers.'),
   ('Work that runs itself','Outreach to thousands of coaches happens automatically, instead of eating someone’s evenings.'))),
],
'work/sober-manager': [
 ('What this could look like in your business', ps('You may not run a sober living home. If you have people, places, payments and paperwork, you have the same problem, and we’ve already solved it once.') + table(('In Sober Manager','In your business'),
   ('A live board of every bed','Every vehicle, room, job or piece of equipment'),
   ('Online rent','Invoices, deposits or memberships'),
   ('Shift notes and incident reports','Job notes, inspections or handovers'),
   ('House chat','Team or customer messages that don’t depend on personal phones'),
   ('An AI assistant for managers','Answers from your own records, without digging'))),
],
'work/gravball': [
 ('What a game proves about a developer', ps('Games are where weak engineering has nowhere to hide. Physics, graphics, touch and sound all happen at once, and players feel the smallest delay. A developer who can make that smooth can make your app smooth.') + two(
   ('Technical skill','Physics and drawing at 60 frames a second on iPad.'),
   ('Creative range','Logo, menus and in-game art, all designed in-house.'))),
],
}
# Which section EDGE follows, counting from 1. The default is the first.
AFTER = {'work/mytsa': 2, 'work/launch-to-wellness': 2, 'work/recruitfluency': 2, 'work/sober-manager': 2, 'work/gravball': 2}

# heading, text, button
CLOSE = {
'services': ('Put nearly two decades of experience on your project.','Tell us what you’re trying to do. We’ll tell you what we’d build, what we’d leave out and what it would cost. The first conversation is free.','Get a free consultation'),
'ios-app-development': ('Let’s build an iPhone app you’re proud to show people.','Bring an idea, a sketch or an app that needs help. You’ll get honest advice on the first call and a competitive, fixed quote after it.','Talk about your iPhone app'),
'android-app-development': ('Reach Android users with an app that holds up.','Tell us who it’s for and which phones they use. We’ll recommend a sensible first version and give you a competitive, fixed quote.','Talk about your Android app'),
'business-app-development': ('Show us the spreadsheet you’d love to retire.','Describe the process that wastes the most time. On a free call, we’ll tell you whether an app would pay for itself and where we’d start.','Fix a process'),
'ai-app-development': ('Find out where AI would really help you.','Tell us the question your team answers all day, or the task nobody likes. We’ll say whether AI is the right tool, and what it would cost to build and run.','Ask about AI features'),
'ai-development': ('Get the speed of AI with a developer in charge.','Bring your idea, or the app you’ve started with an AI tool. We’ll tell you what’s sound, what’s risky and what it would take to finish it.','Talk to a developer'),
'backend-development': ('Build it once, on a foundation that lasts.','Starting fresh or struggling with a slow system? Tell us what it has to do. The first conversation is free, and the quote is fixed.','Plan your backend'),
'game-development': ('Tell us what the player does.','One sentence is enough to start. We’ll tell you how we’d test the idea, and what a playable version would cost.','Pitch your game'),
'los-angeles-app-development': ('Talk to a Los Angeles developer with real experience.','Call 747 755 1281 or send a note. You’ll speak with someone who builds apps, and the first consultation is free.','Start a project'),
'industries': ('Tell us how your business really works.','We’ll bring the technical experience. Together we’ll find the part of your day an app could improve most.','Start the conversation'),
'app-store-submission': ('Get your app out there, properly.','Whether we built it or someone else did, we can help you release it. Tell us where you’re stuck.','Get help launching'),
'why-build-a-mobile-app': ('Find out what an app could do for your business.','Tell us how customers buy from you or how your team works today. We’ll give you a straight answer on whether an app is worth it.','Get an honest opinion'),
'work': ('Your app could be the next one here.','Tell us what you want to build. You’ll get experienced advice from the first call, and a competitive, fixed quote.','Start a project'),
'work/mytsa': ('Need an app that works for everyone?','If your customers ask the same questions every day, we can help you answer them faster. The first conversation is free.','Talk about your app'),
'work/launch-to-wellness': ('Building something for people who need support?','We’ll help you plan the AI, the privacy and the people around it. The first conversation is free.','Talk about your app'),
'work/recruitfluency': ('Have a platform in mind?','Two kinds of user or five, we can help you decide who comes first and build the whole thing. The first conversation is free.','Talk about your platform'),
'work/sober-manager': ('Imagine your business running this way.','Tell us what’s in your spreadsheets, group texts and paper forms. We’ll tell you what one system could look like, and give you a competitive, fixed quote.','Talk about your business'),
'work/gravball': ('Have a game you can’t stop thinking about?','Tell us how it plays. We’ll help you find out whether it’s fun before you spend much on it.','Pitch your game'),
'reviews': ('Be the next happy client.','Tell us about your project. The first conversation is free, and you’ll know by the end of it whether we’re right for you.','Start a project'),
'about': ('Put this experience to work for you.','Tell us what you want to build. You’ll get honest advice, a clear plan and a competitive, fixed quote. The first conversation is free.','Start a project'),
'faq': ('Still wondering? Ask someone who’s done it.','A short call will answer more than a long page. It’s free, and you don’t need a finished plan.','Ask us anything'),
}
