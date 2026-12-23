"""The wording of every page except the homepage."""
GOOGLE = 'https://maps.google.com/?cid=10446737999217897795'
YELP = 'https://www.yelp.com/biz/moblicode-san-fernando-valley-2'

from details import table

# Pixel sizes, so the page doesn’t jump while images load.
SIZE = {'mytsa-1': (562, 800), 'mytsa-2': (589, 1200), 'wellness-2': (540, 1068), 'wellness-3': (652, 1200), 'rfx-1': (540, 1118), 'rfx-2': (667, 976), 'gravball-1': (1080, 808), 'sober-1': (556, 1166), 'sober-2': (556, 1166)}

def sec(title, inner, tinted=False):
    return f'<section class="pg-sec{" tinted" if tinted else ""}"><div class="wrap narrow"><h2>{title}</h2>{inner}</div></section>'
def ps(*t): return ''.join(f'<p>{x}</p>' for x in t)
def ul(*t): return '<ul class="ticks">' + ''.join(f'<li><span>{x}</span></li>' for x in t) + '</ul>'
def cards(*c):
    return '<div class="pg-cards">' + ''.join(f'<article><h3>{f"<a href={chr(34)}{u}{chr(34)}>{t}</a>" if u else t}</h3><p>{d}</p></article>' for t, d, u in c) + '</div>'
def shots(*s):
    return '<div class="pg-shots">' + ''.join(f'<img src="/assets/web/{f}.webp" alt="{a}" width="{SIZE[f][0]}" height="{SIZE[f][1]}" loading="lazy">' for f, a in s) + '</div>'

# Client reviews. Only real ones: copy the words exactly, and link to where they were posted.
# To add one: quote('The exact words.', 'Name', 'Google review', GOOGLE)
def quote(words, who, where, link):
    return f'<figure class="quote"><blockquote>“{words}”</blockquote><figcaption><b>{who}</b><a href="{link}" target="_blank" rel="noopener">{where}</a></figcaption></figure>'
def story(text, who, where, link):
    """A review in our own words, not in quotation marks."""
    return f'<figure class="quote told"><p>{text}</p><figcaption><b>{who}</b><a href="{link}" target="_blank" rel="noopener">Read the full {where}</a></figcaption></figure>'
REVIEWS = ('<div class="quotes">'
  + quote('He created a fantastic product that was exactly what I asked for', 'Larisa Krichevsky', 'Google review', GOOGLE)
  + story('Came to us with an idea for a college recruiting app and no coding background. The review describes plain-language explanations of every choice, honest pushback when a request wouldn’t work, and a smooth path into the App Store.', 'Elliot Mark Leonard', 'Google review', GOOGLE)
  + '</div>'
  + f'<p class="rated"><b>5.0 on Google</b> from 5 reviews and <b>5.0 on Yelp</b> from 2, as of December 2026. <a href="{GOOGLE}" target="_blank" rel="noopener">See Google</a> · <a href="{YELP}" target="_blank" rel="noopener">See Yelp</a></p>')

SERVICES = [('Services', '/services/')]
WORK = [('Work', '/work/')]
PROCESS = '<ol class="plain-steps"><li><b>Scope, week 1.</b> A call, then a written scope with features, platforms and a fixed quote.</li><li><b>Design, weeks 2–3.</b> Clickable prototypes you can hold on your own phone before any code is written.</li><li><b>Build, in two-week sprints.</b> You get a working test build at the end of every sprint.</li><li><b>Launch.</b> We prepare the store listings, submit for review and release.</li><li><b>Grow.</b> OS updates, new features and analytics after launch.</li></ol>'

PAGES = [
dict(slug='services', crumb='Services', title='App Development Services: iOS, Android & AI | Moblicode',
 desc='iOS and Android app development, AI features, backends, games and internal business apps from one US-based team with nearly two decades of experience.',
 h1='App development services, from first sketch to store listing.',
 lede='Nearly two decades of experience, applied to your project. We design, build and launch iPhone, iPad, Mac and Android apps, with the backends and tools behind them.',
 body=sec('Our standard', ps('An app should earn its keep. We build for clean code, a design people understand at once, reliable performance and a result your business can measure.','That’s why each project starts with what the app should change for you, such as more repeat orders, fewer missed appointments or less paperwork. See <a href="/why-build-a-mobile-app/">why businesses build apps</a>.'))
 + sec('Competitive, fair pricing', ps('Our development costs are very competitive, and we work to keep them fair. You get a written scope and a fixed quote before we start, so you can see what you’re paying for and compare it with anyone else’s.','If your budget is tight, tell us the figure. We’ll say honestly what’s possible, such as a smaller first version that you can add to later. See <a href="/faq/">what decides the cost of an app</a>.'))
 + sec('What we build', cards(
  ('iPhone, iPad and Mac apps','Native apps in Swift and SwiftUI that feel at home on Apple devices.','/ios-app-development/'),
  ('Android apps','Kotlin and Jetpack Compose apps that work across phones and tablets of every size.','/android-app-development/'),
  ('Internal business apps','Private apps and web portals that replace spreadsheets, paper forms and disconnected tools.','/business-app-development/'),
  ('AI features','Chat assistants, camera and vision features, and on-device AI, in a new app or the one you have.','/ai-app-development/'),
  ('AI development','What an experienced developer can build with AI, and help for apps started with an AI tool.','/ai-development/'),
  ('Backend and APIs','Databases, APIs, sign-in, notifications and admin dashboards, hosted and monitored.','/backend-development/'),
  ('Games','2.5D and 3D games for iPhone and iPad with tight, responsive controls.','/game-development/'),
  ('Release and distribution','App Store and Google Play launches, or private distribution to your own team.','/app-store-submission/')))
 + sec('How to tell which one you need', ps('<b>You’re selling to the public.</b> Start with <a href="/ios-app-development/">iOS</a>, <a href="/android-app-development/">Android</a> or both. If people need accounts, or need to see the same information on two devices, you’ll also need a <a href="/backend-development/">backend</a>.',
  '<b>You’re fixing how your team works.</b> Look at <a href="/business-app-development/">internal business apps</a>. These often don’t need to be in the public App Store at all.',
  '<b>You already have an app.</b> We can add features, bring it up to date with current iOS and Android versions, or add <a href="/ai-app-development/">AI</a> where it earns its place.'), True)
 + sec('How a project runs', PROCESS),
 faqs=[('Do you handle everything, or just the app?','Everything: scope, design, iOS and Android apps, backend, admin tools, and App Store and Google Play submission. If you already have designers or developers, we can take one part.'),
  ('Can you take over an app someone else built?','Usually. Experience helps most here, because reading someone else’s code is harder than writing your own. We review the code and the store accounts, then tell you plainly what can be kept and what should be rebuilt.')],
 related=[('How much does it cost and how long does it take?','/faq/'),('See apps we’ve built','/work/')]),

dict(slug='ios-app-development', crumb='iOS apps', parents=SERVICES, service='iOS app development', title='iOS & Mac App Development in Los Angeles | Moblicode',
 desc='Custom iPhone, iPad and Mac app development in Swift and SwiftUI. Nearly two decades of experience, a fixed quote and a test build every two weeks.',
 h1='iPhone, iPad and Mac app development', lede='Your customers judge your business by how your app feels. We build native Swift and SwiftUI apps that feel right from the first tap, backed by nearly two decades of mobile experience.',
 body=sec('Why native', ps('A native app is written in Apple’s own language with Apple’s own tools. In practice that means it opens quickly, scrolls smoothly, works with the camera, notifications and Face ID without workarounds, and is ready for new versions of iOS sooner.',
  'That quality shows. People keep the apps that feel fast and natural, and delete the ones that don’t. If a website would serve you better, we’ll tell you before you spend money on an app.'))
 + sec('What we can build into it', ul('Sign in with Apple, Google or your own company accounts','Subscriptions and in-app purchases','Push notifications that people don’t turn off','Offline use that catches up when the signal returns','Maps, location and camera features','Layouts designed for iPad, not stretched to fit it','<a href="/ai-app-development/">On-device AI</a> with Apple Foundation Models'), True)
 + sec('Getting through App Review', ps('Apple rejects apps for reasons that are easy to avoid if you plan for them: a missing way to delete an account, unclear privacy answers, a sign-in the reviewer can’t use, payments that go around Apple’s rules. We design with those rules in mind from the first week, so review isn’t where you discover them.','We also write the store listing, prepare the screenshots and answer Apple if they have questions.'))
 + sec('iOS work', cards(('MyTSA','The official TSA app, with checkpoint wait times and a “Can I Bring?” search.','/work/mytsa/'),('RecruitFluency','Native SwiftUI app connecting high-school athletes with college coaches.','/work/recruitfluency/'),('Gravball HD','A physics-driven iPad game.','/work/gravball/')), True),
 faqs=[('Do I need my own Apple Developer account?','Yes, and it should be in your name or your company’s. That way you own the app and its reviews. We help you set it up.'),
  ('Should I launch on iPhone first or iPhone and Android together?','It depends on who your users are. Launching on one platform first costs less and lets you learn before building the second. If your users are a team with mixed phones, you’ll want both from the start.'),
  ('Will my app work on iPad?','If we plan for it. An iPad layout takes extra design work, so we decide in the scope whether your users need it.')],
 related=[('Android app development','/android-app-development/'),('What an app costs','/faq/')]),

dict(slug='android-app-development', crumb='Android apps', parents=SERVICES, service='Android app development', title='Android App Development in Los Angeles | Kotlin | Moblicode',
 desc='Custom Android app development in Kotlin and Jetpack Compose, tested across phones and tablets and released on Google Play. Fixed quote, US-based team.',
 h1='Android app development', lede='Reach everyone, not just iPhone owners. We build Kotlin and Jetpack Compose apps that hold up on the phones people really own, from the newest models to older, smaller ones.',
 body=sec('The hard part of Android is variety', ps('iPhones come in a handful of sizes. Android phones come from many makers, with different screens, cameras, battery savers and versions of Android. An app that looks right on one can be cramped or slow on another.','We build layouts that adapt, test on small and large screens, and check the things that commonly break: notifications held back by battery savers, permissions that changed between versions, and text enlarged for easier reading.'))
 + sec('What we can build into it', ul('Phone and tablet layouts from one codebase','Sign-in with Google or your own company accounts','Subscriptions through Google Play','Push notifications through Firebase','Offline use and background sync','Private distribution for company devices','<a href="/ai-app-development/">On-device AI</a> with Gemini Nano on supported phones'), True)
 + sec('Google Play, handled', ps('Google asks for a data safety form, a privacy policy, content ratings and, for some new accounts, a period of testing before release. We tell you up front which of these apply so launch day isn’t delayed by paperwork.'))
 + sec('Android work', cards(('RecruitFluency','Jetpack Compose app with a matching iOS app and shared backend.','/work/recruitfluency/'),('Launch to Wellness','Mental-health support app on iOS and Android.','/work/launch-to-wellness/'),('Sober Manager','Jetpack Compose app for running sober living homes, on Google Play.','/work/sober-manager/')), True),
 faqs=[('Can you build Android and iPhone at the same time?','Yes. The two apps share one backend and one design, so the second platform costs less than the first.'),
  ('Do you use Flutter or React Native?','Our phone apps are usually native, because they last longer and feel better. We have used Flutter for admin tools, where one codebase matters more than polish.'),
  ('Can an app be only for our staff?','Yes. Android apps can be shared privately without a public Google Play listing. See <a href="/business-app-development/">internal business apps</a>.')],
 related=[('iOS app development','/ios-app-development/'),('Backend development','/backend-development/')]),

dict(slug='business-app-development', crumb='Business apps', parents=SERVICES, service='Internal business app development', title='Custom Business App Development in Los Angeles | Moblicode',
 desc='Private apps and web portals that replace spreadsheets, paper forms and disconnected tools. Field service, scheduling, inventory, inspections and more.',
 h1='Custom apps that replace spreadsheets and paperwork', lede='If your business runs on a shared spreadsheet, a group text and a clipboard, you’re paying for it in hours, mistakes and missed work. We’ll replace it with a private app your team will want to use.',
 body=sec('Signs you’ve outgrown the spreadsheet', ul('Two people edit the same file and someone’s changes vanish','Staff in the field call the office to ask what the office already knows','The same details get typed into three places','You find out about a problem days after it happened','Only one person understands how the file works'))
 + sec('What these apps do', cards(('Field service and inspections','Jobs, checklists, photos and signatures, captured on site and working without a signal.',''),('Scheduling and dispatch','Who is going where, updated for everyone at once.',''),('Inventory and assets','What you have, where it is and who took it.',''),('Employee portals','Documents, requests and announcements in one place.',''),('Sales and CRM dashboards','Leads, quotes and follow-ups without a system built for a company ten times your size.',''),('Approvals','Requests that reach the right person and leave a record.','')), True)
 + sec('Start small', ps('You don’t need to replace everything at once. The best first version usually fixes the one process that wastes the most time each week. Once people use it, you’ll know what the second version should do.','That also keeps the first bill smaller and proves the idea before you commit to more.'))
 + sec('Custom, or off the shelf?', ps('If a ready-made product does what you need at a fair price, buy it. Custom makes sense when you’d have to change how you work to suit the software, when you’re paying for several tools that don’t talk to each other, or when per-person fees grow faster than your business.'), True),
 faqs=[('Does it have to be in the App Store?','No. Apps for your own team can be distributed privately, and a web portal needs no install at all.'),
  ('Can staff sign in with their existing work accounts?','Yes, we can connect sign-in to your company accounts, so people who leave lose access when their account is closed.'),
  ('Can you bring in our existing data?','Usually. Most teams start from spreadsheets, and we import those as part of the launch.'),
  ('Who owns the app and the data?','Ownership is set out in the written agreement before work starts. Ask us about it on the first call.')],
 related=[('Backend development','/backend-development/'),('App development in Los Angeles','/los-angeles-app-development/')]),

dict(slug='ai-app-development', crumb='AI features', parents=SERVICES, service='AI app development', title='AI App Development | Chat, Vision & On-Device AI | Moblicode',
 desc='Add AI to a new or existing iOS or Android app: chat assistants, camera and vision features, smart recommendations and private on-device AI.',
 h1='AI features that earn their place in your app', lede='We’ve put a conversational AI guide into a live mental-health app. We know what works, what it costs to run, and how to add AI that helps your customers and doesn’t embarrass you.',
 body=sec('What AI is good at in an app', cards(('Answering questions','An assistant that knows your product, documents or policies and answers in plain language.',''),('Seeing','Reading a receipt, recognizing an object or checking a photo with the camera.',''),('Sorting and suggesting','Recommending the next item, tagging content, or drafting a reply for a person to approve.','')))
 + sec('In the cloud or on the phone', ps('<b>Cloud AI</b> is more capable and works on any phone, but each request costs a little and needs a connection.','<b>On-device AI</b>, such as Apple Foundation Models and Gemini Nano, keeps data on the phone, works offline and has no per-use fee. It does less, and only newer phones support it.','Many apps use both: the phone for quick or private tasks, the cloud for harder ones.'), True)
 + sec('Doing it responsibly', ul('The AI answers from your information, and says so when it doesn’t know','People can tell they’re talking to software','Private details are left out of requests wherever possible','Spending limits, so a busy day doesn’t become a surprise bill','A clear path to a human when it matters, especially in health'))
 + sec('In production', cards(('Launch to Wellness','An AI chatbot that works as an on-demand mindfulness guide, alongside a community forum.','/work/launch-to-wellness/')), True),
 faqs=[('Can you add AI to an app I already have?','Yes. A single, well-chosen feature is often the best start.'),('How much does AI cost to run?','It depends on the model and how often people use it. We estimate the monthly cost from your expected use before building, and set limits.'),('Will my users’ data train someone else’s AI?','That depends on the provider and its terms. We go through those terms with you when choosing one, and on-device AI avoids sending the data at all.')],
 related=[('iOS app development','/ios-app-development/'),('Android app development','/android-app-development/')]),

dict(slug='backend-development', crumb='Backend and APIs', parents=SERVICES, service='Backend and API development', title='Mobile App Backend & API Development | Moblicode',
 desc='Mobile app backend development: databases, APIs, sign-in, push notifications and admin dashboards, built with NestJS, PostgreSQL and Firebase.',
 h1='The backend behind your app', lede='The part your customers never see decides whether your app is fast, safe and able to grow. It’s also the hardest part to fix later, so have it built by someone experienced.',
 body=sec('What a backend does', ps('When someone signs in on a new phone and everything is there, that’s the backend. It stores the data, decides who may see what, sends notifications and gives your team a way to manage it all.','If your app needs accounts, shared information or payments, it needs one.'))
 + sec('What we build', cards(('Database design','Clear structure from the start, in PostgreSQL or Firebase, with safe ways to change it later.',''),('APIs','Documented REST and GraphQL endpoints that your apps and partners can rely on.',''),('Sign-in and security','Apple and Google sign-in, roles, rate limits and encrypted data.',''),('Real time and offline','Live updates, push notifications and sync that catches up on its own.',''),('Admin dashboards','A web tool for your team to manage users, content and orders.',''),('Hosting','Deployed, monitored and backed up on DigitalOcean, Vercel, Firebase and others.','')), True)
 + sec('PostgreSQL or Firebase?', ps('<b>Firebase</b> gets a first version running quickly and is strong at live updates. <b>PostgreSQL</b> suits data with many connections between records, detailed reports and costs you want to predict.','We’ve used both in released apps: Firebase for <a href="/work/launch-to-wellness/">Launch to Wellness</a> and PostgreSQL for <a href="/work/recruitfluency/">RecruitFluency</a>.')),
 faqs=[('Can you build a backend for an app we already have?','Yes, including moving from one you’ve outgrown.'),('What does hosting cost?','It depends on how many people use the app and what they store. We estimate it in the scope so it isn’t a surprise.'),('Who holds the hosting accounts?','We recommend they’re in your company’s name, with access for us, so you’re never locked out.')],
 related=[('Internal business apps','/business-app-development/'),('RecruitFluency case study','/work/recruitfluency/')]),

dict(slug='game-development', crumb='Games', parents=SERVICES, service='Mobile game development', title='iPhone & iPad Game Development in Los Angeles | Moblicode',
 desc='2.5D and 3D game development for iPhone and iPad with SpriteKit, SceneKit and Metal. Physics, controls, art and App Store launch.',
 h1='iPhone and iPad game development', lede='You have the idea. We know how to make it feel good to play, from the physics and the art direction to the App Store launch.',
 body=sec('Feel comes first', ps('Players forgive simple graphics. They don’t forgive controls that lag. We build a rough, playable version early and tune how it moves before adding levels, menus or art.','You’ll be playing it on your own device within the first sprints, which is the only honest way to find out whether it’s fun.'))
 + sec('What we work with', ul('SpriteKit for 2D and 2.5D games','SceneKit and Metal for 3D worlds','Physics, scoring, levels and difficulty curves','Menus, logos and in-game art','In-app purchases and leaderboards'), True)
 + sec('A game we made', cards(('Gravball HD','A physics-driven iPad game with timed levels that get steadily harder, running at 60 frames a second.','/work/gravball/'))),
 faqs=[('Can you make a game for Android too?','Our game tools are Apple’s, so iPhone and iPad are where we’re strongest. If you need both, tell us early, because it changes the tools we’d choose.'),('Can you work from my sketches?','Yes. A rough sketch and a description of how it should feel is a good start.')],
 related=[('iOS app development','/ios-app-development/'),('All our work','/work/')]),

dict(slug='los-angeles-app-development', crumb='Los Angeles', service='Mobile app development in Los Angeles', title='San Fernando Valley & Los Angeles App Developer | Moblicode',
 desc='Los Angeles app developer serving the San Fernando Valley and beyond. Native iOS and Android apps, business tools and backends. Rated 5.0 on Google.',
 h1='App development in Los Angeles and the San Fernando Valley', lede='Get an app developer with nearly two decades of experience, right here in Los Angeles. You talk to the people who build your app, in your own time zone, at a competitive price.',
 body=sec('Why work with someone local', ps('Apps go wrong in the gaps between messages. When you share a time zone, a question gets answered the same day and a misunderstanding costs an hour instead of a week.','You also get plain answers about what’s worth building. Clients mention it in our <a href="/reviews/">reviews</a>.'))
 + sec('Who we can help', cards(('Local businesses','Contractors, clinics, distributors and service companies replacing paperwork with <a href="/business-app-development/">a private app</a>.',''),('First-time founders','People with an idea and no technical background who need someone to explain the choices.',''),('Teams with an app already','Companies that need new features, a rescue, or a version for the other platform.','')), True)
 + sec('Where we work', ps('We serve Los Angeles and the San Fernando Valley, including Sherman Oaks, Encino, Van Nuys, Woodland Hills, Northridge, Burbank and Glendale. Most of the work happens over calls and shared test builds, so we also work with clients elsewhere in the United States.'))
 + sec('What clients say', '{{REVIEWS}}', True) + sec('How a project runs', PROCESS),
 faqs=[('Do you work with clients outside Los Angeles?','Yes, across the United States.'),('What does a first call cover?','What you want to build, who it’s for, what you’ve tried already and what a sensible first version looks like. It’s free.'),('How do I compare app developers?','Ask to try an app they’ve released, ask who will write the code, get the scope in writing, and make sure the store and hosting accounts are in your name.')],
 related=[('Our services','/services/'),('See apps we’ve built','/work/')]),

dict(slug='industries', crumb='Industries', title='Industry Apps: Health, Sports, Travel & More | Moblicode',
 desc='Mobile app development for health and wellness, sports, travel, government, property, retail and field services, with released apps and the rules to plan for.',
 h1='Industries we build apps for', lede='Your business has its own rules, habits and headaches. We’ve worked on apps for air travelers, mental-health clients, college recruits and sober living homes, and we bring all of that experience to yours.',
 body=sec('Health and wellness', ps('People open these apps on hard days, so calm design and privacy matter more than features. We plan early for who can see what, what an AI should never answer, and how someone reaches a person. If your app will handle protected health information, raise it on the first call, because it affects hosting, contracts and cost.','See <a href="/work/launch-to-wellness/">Launch to Wellness</a>, a mental-health support app with an AI mindfulness guide.'))
 + sec('Sports and recruiting', ps('Athletes, parents, coaches and clubs each need a different view of the same information, and recruiting has contact rules that software has to respect.','See <a href="/work/recruitfluency/">RecruitFluency</a>, a soccer recruiting platform whose outreach follows NCAA contact windows.'), True)
 + sec('Travel and government', ps('Public apps have to work for everyone: older phones, poor airport signal, larger text and screen readers.','See <a href="/work/mytsa/">MyTSA</a>, the official Transportation Security Administration app.'))
 + sec('Field services and operations', ps('Crews need large buttons, few steps and an app that keeps working in a basement. The office needs to see it the moment it’s done. See what we build in <a href="/business-app-development/">internal business apps</a>.'), True)
 + sec('Startups', ps('The first version should test the riskiest part of the idea, not include every feature. We help you decide what to leave out, and build it so you can add the rest later without starting again.')),
 faqs=[('My industry isn’t listed. Is that a problem?','No. We’ve moved between very different fields, and learning how a business works is part of every scope. You bring the knowledge of your customers, and we bring the experience of turning it into an app.')],
 related=[('Our work','/work/'),('Our services','/services/')]),

dict(slug='work', crumb='Work', title='iOS & Android App Case Studies | Our Work | Moblicode',
 desc='Case studies of iPhone, iPad and Android apps by Moblicode: MyTSA, an AI wellness companion, a sports recruiting platform, sober living software and a game.',
 h1='Featured work', lede='A closer look at a few of the apps we’ve worked on, from a federal travel app with millions of downloads to an AI wellness companion.',
 body=sec('A selection of our projects', cards(('MyTSA','iOS · Travel · Government. Wait times and answers for air travelers, with millions of downloads.','/work/mytsa/'),('Launch to Wellness','iOS and Android · Health · AI. Support, resources and an AI mindfulness guide.','/work/launch-to-wellness/'),('RecruitFluency','iOS, Android and web · Sports. Connecting high-school athletes with college coaches.','/work/recruitfluency/'),('Sober Manager','iOS, Android and web · Housing · AI. Runs sober living homes: beds, rent, staff logs and house chat.','/work/sober-manager/'),('Gravball HD','iPad · Game. Physics, timed levels and original art.','/work/gravball/')))
 + sec('What clients say', '{{REVIEWS}}', True), related=[('Our services','/services/'),('Industries','/industries/')]),

dict(slug='work/mytsa', crumb='MyTSA', parents=WORK, title='MyTSA App Case Study: Official TSA iPhone App | Moblicode',
 desc='MyTSA is the official Transportation Security Administration app: checkpoint wait times, airport delays and a “Can I Bring?” search.',
 h1='MyTSA: answers for travelers, before the checkpoint', lede='The official Transportation Security Administration app for iPhone, with millions of downloads.',
 body=sec('The problem', ps('Travelers ask the same questions every day: can I bring this, how long is the line, is my airport delayed? They ask while packing, in a cab, or already in the queue, so the answer has to be quick.') + shots(('mytsa-1','MyTSA Can I Bring search on iPhone'),('mytsa-2','MyTSA checkpoint wait times on iPhone')))
 + sec('What the app does', ul('“Can I Bring?” search for carry-on and checked bags','Crowd-sourced and historical checkpoint wait times by airport, terminal, day and hour','FAA delay and weather status for favorite airports'), True)
 + sec('What it shows', ps('An app for the general public has no training manual. The most-asked question goes first, search accepts ordinary words, and favorite airports save people from setting things up twice. Those habits carry over to every app we build.')),
 related=[('iOS app development','/ios-app-development/'),('Travel and government apps','/industries/')]),

dict(slug='work/launch-to-wellness', crumb='Launch to Wellness', parents=WORK, title='AI Mental-Health App Case Study: Launch to Wellness',
 desc='How an iOS and Android mental-health support app combines treatment resources, a community forum and an AI mindfulness guide.',
 h1='Launch to Wellness: support between appointments', lede='A mental-health support app for iOS and Android that connects clients with therapeutic resources and with each other.',
 body=sec('The problem', ps('Support doesn’t only matter during office hours. Clients needed somewhere to turn at any time, a clear view of the programs available, and a way to support one another.') + shots(('wellness-3','Launch to Wellness treatment programs screen'),('wellness-2','Launch to Wellness team screen')))
 + sec('What the app does', ul('An AI chatbot that works as an on-demand, conversational mindfulness guide','A community forum where clients can support one another','Information on programs and the people behind them','A Firebase backend for sign-in, storage and live updates'), True)
 + sec('What it shows', ps('In health, an AI guide is one part of the support around a person, not a replacement for it. Here it sits beside real people and real programs. If you’re considering something similar, read <a href="/ai-app-development/">how we approach AI</a>.')),
 related=[('AI app development','/ai-app-development/'),('AI development','/ai-development/'),('Health and wellness apps','/industries/')]),

dict(slug='work/recruitfluency', crumb='RecruitFluency', parents=WORK, title='Sports Recruiting App Case Study: RecruitFluency',
 desc='How a soccer recruiting platform came together: native iOS and Android apps, web dashboards, a NestJS and PostgreSQL backend and automated coach outreach.',
 h1='RecruitFluency: getting athletes seen by college coaches', lede='A soccer recruiting platform that connects high-school athletes with college coaches, on iPhone, Android and the web.',
 body=sec('The problem', ps('A high-school athlete may need to contact a long list of college coaches, at the right time and within strict contact rules. By hand, that’s hours of email and guesswork.') + shots(('rfx-1','RecruitFluency athlete list'),('rfx-2','RecruitFluency athlete profile')))
 + sec('What we built', ul('Native apps in SwiftUI and Jetpack Compose','A React dashboard for clubs and a Flutter admin portal','A NestJS and PostgreSQL backend hosted on DigitalOcean and Vercel','An outreach engine that emails thousands of coaches while following NCAA contact windows','Tiered subscriptions through RevenueCat'), True)
 + sec('The whole thing, working together', ps('This is what “the whole thing” looks like: two phone apps, two web tools, one backend, payments and automated email, all sharing the same data. Putting the contact rules in the backend means every app follows them without anyone having to remember.')),
 related=[('Backend development','/backend-development/'),('Sports apps','/industries/')]),

dict(slug='work/sober-manager', crumb='Sober Manager', parents=WORK, title='Sober Living Software Case Study: Sober Manager',
 desc='How Sober Manager came together: native iPhone and Android apps, a web app and one backend that run beds, rent, staff logs and chat for sober living homes.',
 h1='Sober Manager: a whole house run from one app', lede='Sober living management software for owners, house managers and residents, on iPhone, Android and the web.',
 body=sec('The problem', ps('A sober living home has a lot to keep track of: who is in which bed, who has paid rent, who is home by curfew, and what happened on the last shift. When that lives in spreadsheets, group texts and paper logs, things get missed.') + shots(('sober-1','Sober Manager home screen for a house manager, showing beds filled and tonight’s curfew'),('sober-2','Sober Manager house chat on iPhone')))
 + sec('What we built', ul('Native apps in SwiftUI and Jetpack Compose, and a React web app','A live board of every bed, with admissions, intake forms and move-ins','Online rent payments through Stripe','Shift notes, incident reports, chores, curfew and medication logs','A chat for each house, so nobody has to share a personal number','An AI assistant that answers plain-English questions about the houses'), True)
 + sec('See it for yourself', ps('Visit <a href="https://www.sobermanager.com/">sobermanager.com</a>, or find it on <a href="https://play.google.com/store/apps/details?id=com.soberliving.management">Google Play</a>. The names in the screenshots here are made up.')),
 related=[('Custom business apps','/business-app-development/'),('Our work','/work/')]),

dict(slug='work/gravball', crumb='Gravball HD', parents=WORK, title='iPad Game Case Study: Gravball HD | Moblicode',
 desc='Gravball HD is a physics-driven iPad game with timed levels, rising difficulty and original art, running at 60 frames a second.',
 h1='Gravball HD: a physics game made for iPad', lede='An atmospheric iPad game where gravity is the challenge and every level is against the clock.',
 body=sec('The goal', ps('A game that’s easy to pick up and steadily harder to master, with controls that respond the instant you touch the screen.') + shots(('gravball-1','Gravball HD title screen on iPad')))
 + sec('What we built', ul('Responsive touch controls and smooth physics at 60 frames a second','Timed levels with rising difficulty, an on-screen display and score tracking','A logo, menus and in-game art designed in-house'), True)
 + sec('What it shows', ps('Games punish anything slow. The care that keeps a ball moving smoothly also keeps a long list scrolling smoothly in a business app.')),
 related=[('Game development','/game-development/'),('iOS app development','/ios-app-development/')]),

dict(slug='reviews', crumb='Reviews', title='Moblicode Reviews: Rated 5.0 on Google and Yelp',
 desc='Read what clients say about Moblicode, a Los Angeles iOS and Android app developer rated 5.0 on Google and Yelp, with links to the original reviews.',
 h1='Rated 5.0 by the people we’ve built for', lede='Clients come to us with an idea or a problem and leave with something that works. These are real reviews, with links to the originals so you can check them.',
 body=sec('Client reviews', '{{REVIEWS}}') + sec('What clients mention', ul('Choices explained in plain language','Honest advice, including when the answer is no','Quick, friendly communication','Work delivered on time and at a fair cost','A smooth App Store launch'), True)
 + sec('Worked with us?', ps(f'A review helps other people decide. You can leave one on <a href="{GOOGLE}" target="_blank" rel="noopener">Google</a> or <a href="{YELP}" target="_blank" rel="noopener">Yelp</a>.')),
 related=[('See the work','/work/'),('About Moblicode','/about/')]),

dict(slug='about', crumb='About', title='About Moblicode | Los Angeles App Developers',
 desc='Meet Moblicode, a Los Angeles app developer founded by a Georgia Tech graduate with a computer science background and nearly two decades in mobile apps.',
 h1='Nearly two decades of building apps. Now let’s build yours.', lede='You know your business. We know how to turn it into an app that wins customers, saves your team time and earns its place on people’s phones.',
 body=sec('Meet the founder', ps('Moblicode’s founder is a Georgia Tech graduate with a background in computer science who has spent nearly two decades in mobile app development, building apps for companies before starting this one.','That includes Android from the very beginning. In 2008, before the first Android phone went on sale, our founder built FriendPolls, an app for polling your friends about their favorite activities, hobbies or anything else. It was entered in <a href="https://android-developers.googleblog.com/2008/05/android-developer-challenge-round-i.html" target="_blank" rel="noopener">Google’s first Android Developer Challenge</a> and scored in the 75th percentile.','That experience goes into every project: honest advice on what’s worth building, a design your customers understand right away, and an app that’s fast, reliable and ready for the App Store and Google Play.','You’ll have a fixed quote before we start, and a working version to try every two weeks. No technical background needed. We’re based in the Los Angeles area and work with clients across the United States.'))
 + sec('How we like to work', ps('<b>Fair prices.</b> Our development costs are very competitive, and you’ll have a fixed quote before we start.','<b>Plain language.</b> You should always understand what you’re paying for and why.','<b>Honest advice.</b> If an idea won’t work, or a cheaper route will do, we’ll tell you.','<b>Something to hold.</b> You try a prototype before we code, and a working build every two weeks after that.','<b>The business first.</b> Who will use it? How does it make or save money? Those answers shape what gets built.'))
 + sec('Who you’ll talk to', ps('You’ll talk to the people building your app, from the first call through to launch. No account managers passing messages along.'), True)
 + sec('What clients say', '{{REVIEWS}}'), related=[('Our work','/work/'),('Our services','/services/')]),

dict(slug='faq', crumb='FAQ', title='App Development FAQ: Cost, Timeline & Process | Moblicode',
 desc='Straight answers on what an app costs, how long it takes, who owns the code, App Store approval, and what to prepare before you call a developer.',
 h1='App development questions, answered', lede='Straight answers from an experienced developer, before you spend anything. If your question isn’t here, call or send us a note.',
 body=sec('What decides the cost of an app', ps('Our development costs are very competitive and fair. You pay for the work your app needs, and we’ll tell you when a simpler or cheaper route would do the job.','Two apps that sound alike can be very different to build, so we price yours on what it needs. These are the things that move the number:') + ul('<b>Platforms.</b> iPhone, Android, web, or all three','<b>Accounts and shared data.</b> These need a backend','<b>Payments.</b> Subscriptions and refunds take care to get right','<b>Connections.</b> Linking to other systems depends on how good those systems are','<b>Design.</b> Standard components cost less than a custom look','<b>Offline use, live updates and AI.</b> Each adds work') + ps('You’ll get a fixed quote after a written scope, so you know the cost before the build begins.'))
 + sec('What to have ready for a first call', ul('One sentence on the problem you’re solving','Who will use it, and roughly how many people','The three things it must do on day one','Apps you like, and what you like about them','A budget range, even a rough one, so we can suggest a version that fits'), True),
 faqs=[('How long does it take to build an app?','Scope takes about a week and design about two. The build then runs in two-week sprints, and the number of sprints depends on the features. Your written scope includes a timeline.'),
  ('I’m not technical. Is that a problem?','Not at all. You bring the knowledge of your customers. We explain the technical choices in plain language.'),
  ('Will you sign an NDA?','Ask us on the first call. We’re happy to talk about how to protect your idea.'),
  ('Who owns the code?','Ownership is written into the agreement before work starts. We recommend your store and hosting accounts are in your name.'),
  ('What if Apple rejects my app?','We plan for the review rules from the start. If Apple does raise something, we fix it and resubmit.'),
  ('What happens after launch?','iOS and Android change every year, so apps need regular updates. We can keep yours current and add features as you learn what users want.'),
  ('Do I need an app, or would a website do?','If people will use it occasionally, a website is often enough. Apps are better for frequent use, notifications, the camera or working offline.')],
 faq_title='Timelines, ownership and approval', related=[('Our services','/services/'),('App development in Los Angeles','/los-angeles-app-development/')]),

dict(slug='why-build-a-mobile-app', crumb='Why Build An App', title='Why Build An App? 10 Business Benefits | Moblicode',
 desc='Ten reasons businesses build mobile apps, from repeat customers and faster checkout to smoother operations, with real numbers and when not to build one.',
 h1='Why Build An App', lede='An app gives your customers a faster way to buy, book and get help, and gives you a direct line back to them. Here’s what a well-built one can do, from a developer who has been making them for nearly two decades.',
 body=sec('Ten reasons businesses build an app', cards(
  ('1. Customers come back more often','Notifications, saved favorites and easy reordering give people a reason to return. Keeping a customer usually costs less than finding a new one.',''),
  ('2. Buying is easier','Saved details, Apple Pay and Google Pay turn a long checkout into a tap or two, so fewer people give up halfway.',''),
  ('3. Your brand stays in view','Your icon sits on the home screen, where people see it every day without you paying for an ad.',''),
  ('4. Service is open all day','Booking, order tracking, answers and support are available whenever a customer needs them.',''),
  ('5. You learn what customers want','See which features people use, what they look for and where they give up, then improve the right things.',''),
  ('6. Your team works faster','Staff apps for field work, stock, scheduling and sales replace paper and double entry.',''),
  ('7. You meet expectations','In shopping, banking, fitness and food delivery, many customers now expect an app.',''),
  ('8. It fits how you work','A store, a clinic, a gym and a distributor each need something different. An app can be shaped around your process.',''),
  ('9. Loyalty is simple to run','Points, member tiers, referrals and app-only offers live in one place, and customers can see their progress.',''),
  ('10. You’re ready for what’s next','An app is a base for AI features, augmented reality and offline use as your customers start to want them.','')))
 + sec('What the numbers show', ps('One <a href="https://www.mobiloud.com/blog/ecommerce-mobile-app-statistics/" target="_blank" rel="noopener">2026 analysis by MobiLoud</a>, a company that builds shopping apps, compared app customers with mobile website customers at online stores. The main comparisons cover three brands, in wellness, fashion and cosmetics.')
  + '{{NUMBERS}}'
  + ps('Read these with some care. They come from a company that sells apps, the sample is small, and all of it is online retail. Loyal customers are also the most likely to install an app, so the app doesn’t deserve all the credit. The pattern is still useful: <b>a small group of app users can account for a large share of sales.</b>')),
 faqs=[('Is an app better than a website?','They do different jobs. A website is how new people find you. An app is for people who come back. Most businesses need a good website first.'),
  ('How many customers will install it?','Usually a minority, and often your best ones. Plan the app around what those regulars do most.'),
  ('Can a small business benefit from an app?','Yes, if customers return often or your team loses hours to paperwork. If neither is true, we’ll tell you.'),
  ('How do I know whether it’s working?','Choose one or two measures before you build, such as repeat orders, missed appointments or hours of data entry. Record where you are today, then compare after launch.')],
 related=[('What decides the cost of an app','/faq/'),('Internal business apps','/business-app-development/'),('Our services','/services/')]),

dict(slug='app-store-submission', crumb='App release', parents=SERVICES, service='App Store and Google Play submission and private distribution', title='App Store & Google Play Submission, Private Apps | Moblicode',
 desc='We release your app on the App Store and Google Play, or privately to your own team through ad hoc and in-house distribution. Listings, review and updates.',
 h1='App Store, Google Play and private app distribution', lede='The last step stops a lot of apps. We know what Apple and Google look for, and we’ll take yours from finished build to people’s phones, in public or in private.',
 body=sec('Public or private?', ps('<b>Public release</b> puts your app on the Apple App Store and Google Play, where anyone can find it. It suits customer apps and games.','<b>Private distribution</b> gets your app to chosen people without a public listing. It suits staff tools, client pilots and apps built for one organization.','Some projects use both: a public app for customers and a private one for the team that serves them.'))
 + sec('What we handle', ul('Setting up developer accounts in your company’s name','Store name, description, keywords and category','Screenshots for each device size','Privacy answers, age ratings and permission explanations','Certificates and signing, which prove the app comes from you','Submission, and replies to reviewers','Staged release and a check on crashes in the first days','Updates after launch')),
 faqs=[('Does a private app still need Apple’s approval?','It depends on the route. Custom apps through Apple Business Manager are reviewed by Apple. Ad hoc and in-house enterprise builds aren’t, but they have limits on who can install them.'),
  ('Can you submit an app someone else built?','Yes, if you have the source code or a properly signed build and access to the store account. We check it against the current rules first.'),
  ('Whose name appears as the seller?','The name on the developer account. That’s a good reason for the account to belong to your company.'),
  ('What if the app is rejected?','We read the reason, fix the problem or explain our side to the reviewer, and submit again.')],
 related=[('iOS app development','/ios-app-development/'),('Android app development','/android-app-development/'),('Internal business apps','/business-app-development/')]),

dict(slug='ai-development', crumb='AI development', parents=SERVICES, service='AI-assisted app development', title='AI App Development: Why a Developer Still Wins | Moblicode',
 desc='AI can write code for anyone, but research shows experienced developers gain the most from it. See why, what goes wrong without one, and how we can help.',
 h1='AI made building apps faster. Experience makes them work.', lede='You could ask AI to build your app yourself. Or you could have someone with nearly two decades in software use the same tools for you, knowing what to ask for, what to reject and what your customers will do to it.',
 body=sec('What each can build with AI', '{{AI_TABLE}}' + ps('These are typical outcomes. A developer who doesn’t check AI’s work can ship a mess too. The difference is knowing what good looks like.'))
 + sec('What the research says', '<div class="two-up">' + cards(
  ('Experience is what pays off','A study of code from about 170,000 GitHub users linked AI use to higher output, and nearly all of the gain went to experienced programmers. For those with under six years on GitHub, it found no significant effect. <a href="https://arxiv.org/abs/2506.08945" target="_blank" rel="noopener">Read the source</a>',''),
  ('Working code isn’t always safe code','In Veracode’s 2026 tests, about 44% of AI coding tasks produced a risky security flaw, even though the code itself was almost always written in valid form. <a href="https://www.veracode.com/blog/2026-genai-code-security-report-ai-risk/" target="_blank" rel="noopener">Read the source</a>',''),
  ('It’s easy to feel too sure','In a Stanford experiment, people using an AI assistant wrote less secure code and were more likely to believe it was secure. Those who trusted it less did better. <a href="https://arxiv.org/abs/2211.03622" target="_blank" rel="noopener">Read the source</a>',''),
  ('Professionals stay in charge','Researchers who watched experienced developers work with AI found that they plan first, check what comes back, and don’t consider it suited to complex tasks. <a href="https://arxiv.org/abs/2512.14012" target="_blank" rel="noopener">Read the source</a>',''))
  + '</div><p class="rated">The first study shows a link, not proof of cause, and counts code contributions, not quality. Veracode sells security tools. The Stanford experiment had 47 participants and used an older AI model.</p>', True)
 + sec('How we use AI', ps('We use some AI, and we use it the way an experienced developer should: as a tool inside a proper engineering process, never in place of one.') + cards(
  ('Architecture comes first','A developer decides how the app, its data and its connections fit together before AI writes anything.',''),
  ('AI helps with the routine','It speeds up first drafts and repetitive code, within the structure we’ve set.',''),
  ('Code gets reviewed','A developer reads what AI produced and corrects or rejects what isn’t right.',''),
  ('Then it’s tested on actual devices','We run the app on real phones and tablets before it’s released, and you try a working build every two weeks.','')).replace('pg-cards','pg-cards two'))
 + sec('The same request, asked two ways', ps('AI answers the question it’s given. These examples show how much depends on who’s asking.') + table(('The goal','Someone new might ask','A developer would ask for'),
  ('Sign-in','“Add a login page”','Sign-in with password reset, limits on repeated guesses, sessions that expire, and a server that checks what each person may see'),
  ('Payments','“Let people pay by card”','Payments confirmed by the provider before an order is marked paid, no double charges on a second tap, and a way to refund'),
  ('Photos','“Let users upload pictures”','Size limits, compression, private storage, removal of location data, and uploads that resume after losing signal'),
  ('Speed','“Make it faster”','Measurements first, then a fix for the one slow database query that’s causing it')) + ps('The developer’s version isn’t cleverer wording. It comes from having seen what happens when those details are missing.'))
 + sec('What an experienced developer adds', cards(
  ('The right question','Knowing to ask what happens when two people book the same slot, or a payment goes through but the confirmation doesn’t.',''),
  ('A sound structure','Deciding how data and features fit together before any code is written, so the tenth feature is as easy to add as the first.',''),
  ('A critical eye','Reading what AI produced and spotting code that looks right and isn’t.',''),
  ('Testing on actual devices','Holding the app on real phones before release, including older ones, with weak signal, large text and people who do things in the wrong order.',''),
  ('Safe handling of data','Making sure one customer can never see another’s information, and that secret keys stay secret.',''),
  ('Responsibility','Being there when something breaks after launch, and understanding the code well enough to fix it.','')), True),
 faqs=[('Can I build an app myself with AI?','You can build a prototype, and sometimes a simple finished app. If it will hold customer data, take payments or run part of your business, have an experienced developer review it before launch.'),
  ('Why pay a developer if AI writes the code?','Writing code was never the whole job. You’re paying for someone to decide what should be built, catch what AI gets wrong, test it properly, get it into the stores and answer for it afterward.'),
  ('Does AI make hiring a developer cheaper?','It can shorten some of the work, especially routine code and first drafts. Planning, testing, security and store release still take time. Your quote is based on the written scope.'),
  ('Can you fix an app I made with an AI tool?','Often, yes. We review the code first, then tell you which parts can stay and which are safer to rebuild.'),
  ('Will Apple accept an app made with AI?','Using AI to help write an app isn’t a reason for rejection by itself. Apple does reject apps that are incomplete, crash, or offer little beyond a repackaged website, and it has specific rules for apps made with templates and app generators.'),
  ('Do you use AI in your own work?','We use some AI, alongside real software architecture, code review and testing. A developer designs how your app fits together, reviews the code AI helps write, and is responsible for everything that goes into it.')],
 related=[('AI features for your app','/ai-app-development/'),('What decides the cost of an app','/faq/'),('App release','/app-store-submission/')]),
]
