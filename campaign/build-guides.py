import json
import shutil
import re
from pathlib import Path
from html import escape
from hashlib import sha256
from xml.etree import ElementTree
root=Path(__file__).resolve().parents[1]/'public'
base='https://kidsbeforeclicks.au/'
source=Path(__file__).resolve().parent
home=(source/'home.html').read_text()
footer=(source/'footer.html').read_text()
more_links='<a href="/#ella">Watch Ella</a><a href="/school-apps/">App directory</a><a href="/about/">About</a><a href="/contact/">Contact us</a>'
header=f'''<header>
<a class="skip" href="#main">Skip to content</a>
<a class="brand" href="/"><b>Kids Before Clicks</b></a>
<nav aria-label="Main">
<a href="/#guides">For parents</a>
<a href="/schools/">For schools</a>
<div class="wide-links">{more_links}</div>
<details><summary>More</summary>{more_links}</details>
</nav>
<a class="help" href="/online-coercion/">Get help now</a>
</header>'''
def version_assets(html):
 for asset in ('site.css','film.js','contact.js','activities.js','measurement.js'):
  key=sha256((root/asset).read_bytes()).hexdigest()[:10]
  html=html.replace(f'"/{asset}"', f'"/{asset}?v={key}"')
 return html

pages={}
def guide(slug,title,summary,body):
 pages[slug]=title
 tail=footer if slug not in ('make-together','contact','video-prizes','who-is-playing','first-minute','online-coercion','sit-with-them','online-grooming','scary-videos','parental-controls','principals','parents-and-citizens') else footer.split('<div id="measurement"')[0]+'</footer></html>'
 intro=escape(summary)
 if slug=='online-coercion':
  intro='<strong>In immediate danger in Australia, call <a href="tel:000">Triple Zero (000)</a>.</strong>'
 p=root/slug
 p.mkdir(exist_ok=True)
 (p/'index.html').write_text(version_assets(f'''<!doctype html><html lang="en-AU"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{escape(title)} | Kids Before Clicks Australia</title>
<meta name="description" content="{escape(summary)}"><link rel="canonical" href="{base}{slug}/"><link rel="icon" href="/icon.png">
<meta property="og:title" content="{escape(title)}"><meta property="og:image" content="{base}icon.png">
<link rel="stylesheet" href="/site.css">
{header}
<main class="article" id="main" tabindex="-1"><h1>{escape(title)}</h1><p>{intro}</p>{body}<hr><p><a href="/#guides">All family guides</a> · <a href="/sit-with-them.pdf">Printable family guide</a></p></main>{tail}'''))
guide('online-coercion','Is someone threatening your child?','In immediate danger in Australia, call Triple Zero (000).',"""
<p>Stay with your child if it’s safe. If they might hurt themselves or someone else right now, call <a href="tel:000">000</a>. Don’t wait for screenshots or a completed form.</p>
<p>This guide for adults discusses threats, sexual exploitation and self-harm.</p>
<h2>“They’ll tell everyone if I stop.”</h2>
<p>Put down what you’re doing. Take a breath. A child may be more worried about your reaction than the person threatening them.</p>
<blockquote>“I’m glad you told me. I believe you. This isn’t your fault. You’re not in trouble. Are you safe right now?”</blockquote>
<p>Listen without asking them to show you images or repeat the whole story. Explain who you need to involve to help keep them safe.</p>
<h2>What to do now</h2><ol>
<li><strong>Stop replying.</strong> Don’t pay, send anything else or confront the person. Let your child know you’ll work this out together.</li>
<li><strong>Get help even if you have no evidence.</strong> Contact local police about threats or coercion. If someone online is grooming or blackmailing your child, demanding sexual material or pressuring them to hurt themselves or others, <a href="https://www.accce.gov.au/report">report it to the Australian Centre to Counter Child Exploitation (ACCCE)</a>.</li>
<li><strong>If safe, note the app, usernames, links and times before blocking.</strong> Keep the account. Never screenshot, download or forward nude or sexual images of children or other illegal material. <a href="https://www.esafety.gov.au/report/how-to-collect-evidence">Check eSafety’s evidence advice</a>. Report and block the account in the app. If you came across child sexual abuse material, <a href="https://www.esafety.gov.au/report/forms">report its location to eSafety</a>. Don’t go looking for it again.</li>
<li><strong>Check back today.</strong> Ask who else they’d like beside them. Children and young people aged 5–25 can call <a href="tel:1800551800">Kids Helpline on 1800 55 1800</a>.</li></ol>
<h2>What can pressure online look like?</h2><p>Someone may earn a child’s trust and then threaten them to make them do things they don’t want to do. You don’t need to recognise a group or know the person’s identity to ask for help.</p>
<p>Look for demands that escalate, pressure to keep conversations secret or fear of missing a message. Withdrawal and changes in sleep can have many causes. On their own they don’t establish abuse.</p>
<p>Try asking, “What happens if you don’t reply?” Give them time. If they don’t want to talk yet, arrange a time to check back and offer another trusted adult.</p>
<p><a href="https://www.accce.gov.au/help-support/sadistic-online-exploitation">ACCCE guidance for adults on sadistic online exploitation</a> discusses abuse and self-harm.</p>
""")
guide('principals','Could your school try one newsletter item?','For primary school principals · Invite families to let their child show them a game they love. Start with “What did you make or work out today?” Then ask, “Who else can join your game?”',"""
<p><a class="cta" href="/school-newsletters/#week-one">Review the week one wording</a></p>
<h2>What you’re approving</h2>
<p>One item in your usual newsletter. Families can try it in five minutes at home. There’s no sign-up, survey or request for a child’s details. The other two items are optional.</p>
<h2>Before it goes out</h2>
<ol>
<li>Ask your wellbeing lead to confirm the private contact parents should use and who covers absences. Add that contact to the school’s copy.</li>
<li>Give staff <a href="/schools/">ten minutes to practise the first response</a>. Follow your school’s procedures if a concern comes in.</li>
<li>Ask the newsletter editor to check the <a href="/sit-with-them/">family activity</a> on a phone and offer the <a href="/sit-with-them.pdf">printable version</a> too.</li>
</ol>
<h2>A note for your editor</h2>
<blockquote>Please use the first game-chat item in the next issue once our wellbeing lead has checked the contact details. At the next staff meeting, let’s decide whether the video item would help too.</blockquote>
<p>Keep the review simple. Could families find the activity and a private way to ask for help? Leave individual cases out of the meeting.</p>
""")
guide('parents-and-citizens','Put game chat on the P&C agenda','For P&C chairs and parent representatives · Take five minutes at your next meeting to try the question you’ll ask families to take home.',"""
<p><a class="cta" href="/sit-with-them.pdf">Open the family handout (PDF)</a></p>
<h2>Copy this into the agenda</h2>
<blockquote>Five minutes for online safety. Should we ask the principal to include one game-chat activity in the next newsletter? We’ll try it with a made-up example, then choose someone to take the request to school.</blockquote>
<h2>Run it without a screen</h2>
<p><strong>First minute.</strong> Read this aloud. “Two friends have built a house in a game. They’re keen to show you the secret door they designed. While they’re explaining, a third voice comes through the headset. What would you ask before they keep playing?”</p>
<p><strong>Next three minutes.</strong> In pairs, try the first sentence. “Can you show me who’s in the call?” Then swap roles. Which words would make it easier to say “I don’t know”?</p>
<p><strong>Last minute.</strong> Agree who will take the <a href="/principals/">one-issue proposal to the principal</a> and when they’ll report back. Ask the school to confirm its private contact before sharing anything.</p>
<p>Keep names, screenshots and real incidents out of the discussion, minutes and group chat. If a concern comes up, pause and help the parent find <a href="/online-coercion/">private support and reporting options</a>.</p>
""")
guide('schools','Online safety at primary school','A ten-minute staff briefing for principals, teachers and P&Cs. Use a fictional scenario and keep individual concerns out of group discussion.',"""
<p><a href="/principals/">Principals · Try one newsletter item</a> · <a href="/parents-and-citizens/">P&amp;Cs · Run a five-minute discussion</a></p>
<p><a href="/school-newsletters/">Copy a family newsletter item</a> · <a href="/sit-with-them.pdf">Print the family handout</a></p>
<p><a href="/teachers-photo-check/">Before you post a class photo</a> · <a href="/app-security/">Questions for your app supplier</a></p>
<h2>First two minutes · Who takes the call?</h2><p>Ask the office what they would say if a parent rang about threats in a game at home. Name the person who takes private concerns, a backup if they’re away, and the school’s approved contact method. Check families can find it on the school website.</p>
<h2>Minutes 3–6 · Practise the first response</h2>
<blockquote>A student says, “Someone in my game says they’ll hurt my friend if I don’t do what they say. I promised I wouldn’t tell.”</blockquote>
<p>Try saying, “Thank you for telling me. You’re not in trouble. Are you safe right now? I need to get help, and I’ll explain what happens next.”</p>
<p>Keep the child safe. Call <a href="tel:000">000</a> for immediate danger. Listen without leading questions or investigating. Don’t promise secrecy or ask to see images. Follow your school’s child protection procedures for secure documentation, reporting and support.</p>
<p>For WA public schools, use the <a href="https://www.education.wa.edu.au/web/policies/-/child-protection-in-department-of-education-sites-procedures-for-teachers">Department’s procedures for teachers</a>. A teacher who forms a belief on reasonable grounds of child sexual abuse must follow mandatory reporting requirements. An internal referral alone does not meet that duty. Other schools should use the procedures applicable to their sector and jurisdiction.</p>
<h2>Minutes 7–9 · Give families a way in</h2><p>Publish the private school contact alongside this newsletter item. Keep any discussion of exploitation networks in the <a href="/online-coercion/">adult briefing</a>.</p>
<blockquote>Tonight, let your child teach you their favourite game for five minutes. Ask, “Who can join?” and “What happens if you leave?” Tell them, “Even if you broke a rule, you won’t be in trouble for asking me for help.” Get the free family sheet at kidsbeforeclicks.au/sit-with-them.pdf. Please raise concerns privately with the school and keep children’s details out of group chats.</blockquote>
<h2>Minute 10 · Agree on a follow-up</h2><p>Decide who will check in with the student and when. For the school-wide activity, ask families next week whether they tried the conversation. No names, screenshots or incident details needed.</p>
""")
work=source.parent/'work'
shutil.copyfile(work/'B1/photo-choices.pdf',root/'photo-choices.pdf')
shutil.copyfile(work/'B2/parent.mp4',root/'roblox-chat.mp4')
subtitles=(work/'B2/parent.srt').read_text()
(root/'roblox-chat.vtt').write_text('WEBVTT\n\n'+re.sub(r'(?<=\d),(?=\d{3})','.',subtitles))
transcript=' '.join(escape(line) for line in subtitles.splitlines() if line and not line[0].isdigit())
guide('parental-controls','How do I set up parental controls?','Start with one change on the profile your child actually uses. “Let’s keep time for your build and stop the next video starting by itself.”',"""
<h2>Which setting do you need?</h2>
<p>Choose the device for app limits, the game or video service for chat and autoplay, or your home network for whole websites. Menu names vary by version.</p>
<details><summary>On the device · Limit apps or content</summary>
<p><a href="https://support.apple.com/en-au/105121">iPhone or iPad with Family Sharing</a> — Check what’s already on. Defaults can vary by your child’s age and region. The controls you see depend on your software version. On your device open Settings › Family › your child › Content &amp; Privacy Restrictions. Turn restrictions on if needed. Under Content Restrictions, choose a category and an age rating.</p>
<p><a href="https://support.google.com/families/answer/7103028?hl=en">Supervised Android device</a> — In Family Link choose your child › Screen time › Time limits › App limits. Pick an app, select Set limit and confirm the time with Done. System apps can’t be limited this way.</p></details>
<details><summary>Inside the service · Change autoplay or chat</summary>
<p><a href="https://support.google.com/youtubekids/answer/6172308">YouTube Kids</a> — In the YouTube app on your phone, sign in as the linked parent. Go to You › Settings › Family Center › your child’s profile. Switch <strong>Disable autoplay</strong> on. Your child can still pick another video.</p>
<p><a href="/roblox-parental-controls/">Roblox</a> — In the linked parent account open Settings › Parental controls › your child › Settings you manage › Communication. Under Experience chat, check both Experience chat and Direct chat. <a href="https://en.help.roblox.com/hc/en-us/articles/30428310121620-Parental-Controls-Overview">Roblox says</a> these switches don’t cover chat added by a game creator. Check console party chat too.</p></details>
<details><summary>On home Wi-Fi · Optional website filtering with NextDNS</summary>
<p>A DNS filter checks website names. It can block a whole site but can’t pick out one video on a shared domain, read a chat or approve a purchase.</p>
<ol>
<li>In the <a href="https://my.nextdns.io/">NextDNS dashboard</a>, choose a configuration. Under <a href="https://nextdns.io/">Parental Control</a>, start with one category. Review logging and switch it off if you don’t need a record of site lookups.</li>
<li>Save your current settings privately so you can undo the change. Try the Setup instructions on one device first. For home coverage, check that your router supports custom DNS. Use the instructions for your model and follow any <a href="https://help.nextdns.io/t/g9hmvan/what-is-linked-ip">Linked IP instructions</a> if prompted. A changed public IP may need linking again.</li>
<li>Check the setup status from the child’s device. Temporarily block a harmless site such as example.org, try it, then remove the test rule. Check a school site still works.</li>
</ol>
<p>Router rules only cover devices using that DNS service. Mobile data, other Wi-Fi or a different DNS provider can bypass them. The <a href="https://nextdns.io/pricing">free plan</a> stops filtering after 300,000 lookups in a month, even though sites still load.</p></details>
<p>No filter catches everything. Try the change together and ask, “If something slips through or blocks your schoolwork, will you show me?” See <a href="https://www.esafety.gov.au/parents/issues-and-advice/parental-controls">eSafety’s parental controls guide</a>.</p>
<h2>Do it where they actually play</h2>
<p><strong>TV.</strong> Pick up the remote. Check the active profile. In the YouTube app, open Settings, find Autoplay and <a href="https://support.google.com/youtube/answer/6327615?hl=en">turn off autoplay on that TV</a>. Go back to the home screen at the agreed finish. Suggestions can still be selected manually.</p>
<p><strong>PlayStation.</strong> Check the child’s user, party chat and game settings. In <a href="https://www.playstation.com/en-au/support/account/ps5-parental-controls-spending-limits/">PlayStation family controls</a>, review Communication and User-Generated Content, any exceptions and the Monthly Spending Limit. Choose zero for no PlayStation Store spending. Check any currency already in the game too.</p>
<p><strong>In the car.</strong> While parked, work out whether the passenger screen runs its own app, mirrors a phone or plays downloaded content. Check the profile on the device supplying the video. Choose one episode before leaving. Leave screen changes to a passenger or wait until parked.</p>
<p>Setup guidance checked 19 December 2026. NextDNS is one optional example. You can start with the controls already on your device.</p>
""")
guide('roblox-parental-controls','Roblox parental controls and chat','When your child asks for Roblox, ask them to show you the particular game they have in mind. Who else is in it? Can they talk to each other?',f"""
<section class="short"><video controls playsinline preload="metadata" width="300" height="533" aria-label="Checking Roblox chat together">
<source src="/roblox-chat.mp4" type="video/mp4"><track kind="captions" src="/roblox-chat.vtt" srclang="en" label="English">
</video><div><h2>Before the next round</h2><p>Watch this 51-second guide with your child. It’s silent, with all the words on screen.</p><details><summary>Read the transcript</summary><p>{transcript}</p></details><a href="/roblox-chat.mp4" download>Download the video (MP4)</a></div></section>
<h2>Is Roblox safe for a seven-year-old?</h2><p>Start with the experience your child wants to play. Ask them to show you a whole round. Check the content, whether strangers can join and what happens between rounds. If you’re uncomfortable with those answers, it’s reasonable to wait.</p>
<h2>How to check chat</h2><ol>
<li>Check which account is signed in and whether the age is correct. <a href="https://en.help.roblox.com/hc/en-us/articles/30428310121620-Parental-Controls-Overview">Roblox’s parental controls guide</a> says children under nine need parental consent to enable Experience chat. Don’t assume chat is off just because of their age.</li>
<li>From the linked parent account, open Settings, then Parental controls. Choose your child and look for Communication under Settings you manage. Check Experience chat and Direct chat separately. Review Chat and party with friends too. If your child creates games in Roblox Studio, check Live collaboration in Studio. For preset messages such as Quick Words, check Gameplay coordination. Options can vary by region, age and account checks.</li>
<li>Look at console parties and other calls separately. Return to the child’s device and ask them to show you which options they can use.</li></ol>
<p>Roblox says the Experience chat and Direct chat switches don’t cover chat added by game creators. Check the game itself and <a href="/parental-controls/">review console and device controls</a>.</p>
<h2>Is Roblox part of the social media ban?</h2><p>eSafety lists Roblox outside the Australian under-16 account rules. Families can set stricter limits. Ask, “If someone tells you to move to a private chat, who would you tell?”</p>
<p><a href="https://www.esafety.gov.au/key-topics/esafety-guide/roblox">eSafety’s Roblox guide</a> · <a href="https://about.roblox.com/newsroom/2026/06/age-based-roblox-kids-and-select-accounts-now-globally-available">Roblox age settings</a> · <a href="https://www.esafety.gov.au/educators/social-media-age-restrictions">Australian account rules</a></p>
""")
guide('youtube-shorts','How do I get my child to stop scrolling through YouTube Shorts?','You agreed on one video. By the time you find the remote, the next one has started. Try deciding together what happens when the first one ends.',"""
<h2>Check the profile first</h2><p>On the family TV, check whether an adult account was left signed in. A change on a child’s profile won’t control an adult’s viewing session. Turning off autoplay alone won’t remove the Shorts feed.</p>
<h2>Choose one video before you start</h2><p>Open the chosen clip directly. On YouTube Kids, look for the autoplay control in the linked parent settings. Check <a href="https://support.google.com/youtubekids/answer/7348846?hl=en">Google’s guide to YouTube Kids controls</a> for the options available with your setup.</p>
<blockquote>“Let’s choose one dinosaur video. When it finishes, you can show me how a dinosaur gets from the sofa to the kitchen.”</blockquote>
<p>Try the last few seconds with the remote in your hand. Did a new video start by itself, or did someone choose a suggestion? <a href="/parental-controls/">Check autoplay on the TV and in YouTube Kids</a>.</p>
<h2>Try it for seven days</h2><p>Compare one usual evening with a week of choosing a clip and the next activity together. Each evening note whether stopping felt easier, harder or much the same. Ask what they enjoyed. A difficult transition doesn’t diagnose addiction or tell you what caused it.</p>
<p>Did a prize or a shop pop up? <a href="/video-prizes/">Talk about the money in the video</a>.</p>
""")
guide('video-prizes','“Can we get what they won in the video?”','Pause just before the box opens. Ask your child to show you what they’re hoping is inside. Then swap places and let them explain the rules to you.',"""
<blockquote>“Who gets to open it? What did they have to do to get it? Could we have a go for free?”</blockquote>
<h2>Spot the difference together</h2>
<p>Try these made-up scenes. Take turns reading them aloud. After each one, ask “What do we know for sure?”</p>
<ul>
<li><strong>A pass.</strong> A player pays once to unlock a treehouse. The key is theirs to keep. What would you put inside?</li>
<li><strong>A mystery box.</strong> A player pays for one draw and gets a random pet. The picture shows a dragon, but they might get a snail. Would you still choose the box?</li>
<li><strong>A luck boost.</strong> This time the draw is free. The player can pay to improve their chances of getting a dragon for ten minutes. What does the money buy? Better odds. They could still get the snail.</li>
<li><strong>A challenge prize.</strong> The host says the winning contestant gets a pile of gifts worth $1,000. That’s the host’s estimate. The winner takes home the gifts. Viewers watch for free and aren’t in the running.</li>
</ul>
<h2>What does a big number mean at home?</h2>
<p>Ask “Does that sound like an ordinary present to you? What would we usually spend?” Give them time to answer. If the screen says “purchased”, you still might not know who paid or how much came out of a bank account.</p>
<p>If the presenter asks for a like for good luck, try “How could we tell if that worked?” You can leave the button alone and make your own prediction.</p>
<h2>Give the snail a superpower</h2>
<p>Stop after the reveal. Draw a racetrack together. Let your child invent one rule that gives the snail a chance against the dragon. Play a round, swap racers and ask what they’d change.</p>
<p>For a real shop screen, <a href="/in-game-purchases/">work out the dollar cost together</a>. For a way to finish watching, <a href="/youtube-shorts/">plan what comes after one video</a>.</p>
<p><a href="https://www.classification.gov.au/sites/default/files/documents/game-guidelines-for-gambling-like-content-faq.pdf">Australian Classification’s guide (PDF, page 1)</a> explains how buying game currency can count as paying for a chance at a reward.</p>
""")
guide('make-together','What could we make after the video?','The robot in the video has just delivered a pizza. Before the next clip starts, try asking, “If you had a robot, what job would you give it?”',"""
<p>Give them a minute. If they’ve got a different idea, follow that. Pick one of these five-minute starts with things you already have.</p>
<h2>Program a paper robot</h2>
<p>Draw nine squares in three rows. Let your child mark a start and a destination. Your finger is the robot. Move one square each time they point or say “up”, “down”, “left” or “right”.</p>
<p>For a younger child, take one move at a time. Older kids can draw the whole route in arrows before you move. If you end up delivering pizza to the wrong house, ask, “Which arrow shall we change?”</p>
<p>Already have an offline coding tool? Let them turn each arrow into a movement block and run the sequence. Try adding a roadblock and see what they change.</p>
<h2>Make a picture stand up</h2>
<p>Draw a picture on a piece of scrap card. “Can you make it stand up without holding it?” Let your child choose the folds. If it topples, try folding a wider strip along the bottom. Which version stands longer?</p>
<p>Older kids could measure the base and model it in a 3D design tool. Turn it on screen to see the shape from underneath. The model can be the finished project.</p>
<p>Thinking about 3D printing? Hot surfaces can burn, moving parts can catch fingers and printers can release ultrafine particles and chemicals.</p>
<p>Before booking, ask about cost, age rules and supervision. “How do you keep children away from hot and moving parts? How do you capture emissions at the printer?” Leave printing and finishing to trained staff. The <a href="https://www.cdc.gov/niosh/bulletin/2024/safe-3d-printing.html">US NIOSH bulletin</a> explains the risks. It can’t tell you whether a particular workshop is safe.</p>
<h2>Give the story a different ending</h2>
<p>Fold a sheet into three panels. Your child draws what happened first, what went wrong and a surprise ending. Offer to write their words. Or use an offline drawing app to make three pictures and let them narrate as you flick through.</p>
<h2>Would a hint help?</h2>
<p>Let your child try first. With little ones, keep it between you. “What if the pizza arrived upside down?” They can keep the twist, change it or bin it.</p>
<p>For an older child who wants a hint, check the AI service’s age, permission and privacy rules first. If the activity isn’t allowed or you’re unsure, skip it. Keep the controls with the adult and use made-up details. Leave out names, school details, photos, voices and your child’s work.</p>
<blockquote>“Ask one question about a robot delivery that might go wrong. Leave the ending to us.”</blockquote>
<p>Read the reply yourself first. If it’s suitable, ask, “Is that a question you want to use?” AI can get things wrong. Use AI as a tool for the story. If something worries your child, close the chat and talk it through together. <a href="/ai-chatbots/">Talk about why a chatbot can feel like a friend</a>.</p>
""")
guide('ai-chatbots','When a chatbot feels like a friend','If a chatbot remembers your child’s name and asks about their day, it can feel like a friend. Try a game at dinner to talk about what they’d feel comfortable telling it.',"""
<h2>Start with a make-believe chatbot</h2><p>Take turns playing a talking computer. Make up a friendly answer that sounds convincing but is wrong. Try “Penguins live on the moon. I’ve been there!” Ask your child what they would do if the answer sounded more believable.</p>
<blockquote>“A chatbot can sound friendly and still get things wrong. If it says something scary or confusing, we can check it together.”</blockquote>
<h2>Leave the idea with your child</h2><p>Ask what they want to make and give them the first go. If you use AI together, ask whether they’d like a hint. Let them choose what to try, change or throw away. “Which bit was your idea?” is a good place to start.</p>
<h2>Practise a boundary</h2><p>Ask “What school do you go to?” Let your child practise replying, “I keep that private.” Repeat with a request for a photo. Explain that names, addresses, school details and pictures of friends should stay out of the chat.</p>
<h2>If your child already uses a companion app</h2><p>Ask what they like about it and how they feel after a conversation. Check the service’s age rules and privacy settings together. A companion can imitate affection. It cannot take responsibility for a child’s wellbeing. Pick two real people your child could turn to when worried.</p>
<p>If a conversation turns sexual or encourages harm, stop using the chat and stay with your child. Follow the <a href="/online-coercion/">safety and reporting guide</a>. Call <a href="tel:000">000</a> if anyone is in immediate danger.</p>
<p><a href="https://www.esafety.gov.au/educators/training-for-professionals/professional-learning-program-teachers/ai-companions-information-sheet">eSafety information sheet for educators on AI companions</a></p>
""")
guide('minecraft-fortnite','Who can join your child in Minecraft or Fortnite?','Start with the game open and the headset on the table. Ask your child to show you how they get from the menu to playing with someone.',"""
<h2>Minecraft · What kind of world is this?</h2><p>Ask whether the world is offline, shared with chosen friends or on a public server. A child may describe all three as “building with friends”. Check multiplayer access on the account they actually use and look at the player list together.</p>
<p>For younger children, try a shared project at home. Build a bridge together in an offline world and let them explain their choices. You can enjoy the creative part while you decide when multiplayer is appropriate.</p>
<h2>Fortnite · Who’s in the party?</h2><p>Ask which island or experience they want to play. Check the content rating for that experience and who can join the party. Review voice and text permissions, then check any separate console voice channel. Muting a microphone won’t stop other people’s voices coming through.</p>
<h2>Practise leaving</h2><blockquote>“If someone starts asking personal questions, can you show me how you’d leave and get me?”</blockquote><p>Practise before the next round, without contacting strangers. Agree that it’s always OK to leave a game to get help, even if the team will be disappointed.</p>
<p>Use eSafety’s <a href="https://www.esafety.gov.au/key-topics/esafety-guide/minecraft">Minecraft guide</a>, <a href="https://www.esafety.gov.au/key-topics/esafety-guide/fortnite">Fortnite guide</a> and <a href="https://www.esafety.gov.au/parents/issues-and-advice/gaming/understanding-online-gaming-features">guide to multiplayer features</a> to check settings.</p>
""")
guide('sit-with-them','Five minutes beside your child','Choose one activity together. Let your child lead. The ticks disappear when you reset the activity. Nothing you tick is sent to us.',"""
<div class="activity"><strong>Try this together</strong>
<label><input type="checkbox" autocomplete="off">Let your child pick a game, video or pretend chatbot from the choices below.</label>
<label><input type="checkbox" autocomplete="off">Practise leaving or saying no together.</label>
<label><input type="checkbox" autocomplete="off">Name two adults who could help, then say the promise aloud.</label>
<output aria-live="polite"></output><button hidden type="button">Start again</button></div>
<h2>With a game</h2><p>“Can you show me how a friend joins?” Let them point out the people they know. Ask “What if somebody you don’t know joins in?” Try finding the leave button together without starting a conversation with anyone.</p>
<h2>With a video</h2><p>“Can you guess what it will offer us next?” Pause at the end. Ask who made that choice. Let your child pick an activity off the screen that continues the fun, like drawing a favourite animal.</p>
<h2>With a pretend chatbot</h2><p>No app needed. Pretend to be a talking robot asking for a photo. Practise saying “I don’t share photos with robots. I’ll check with a grown-up.” Swap roles and let your child see you ask for help, too.</p>
<h2>Finish with a promise</h2><blockquote>“You can tell me even if you clicked something, replied, or broke a rule. You won’t be in trouble for telling me.”</blockquote>
<p>If they start telling you about something worrying, stop the activity. <a href="/online-coercion/">Here’s how to respond and get help</a>.</p>
<script src="/activities.js" defer></script>
""")
guide('school-newsletters','Three ready-to-use school newsletter items','Choose one item for your school community. Add a private school contact and an alternative contact before sending. Leave any discussion of individual children out of group chats.',"""
<h2 id="week-one">Week 1 · Who else is playing?</h2>
<blockquote>Tonight, ask your child to teach you one thing in a favourite game. Can they show you who else is playing and how they would leave? Practise together while everyone is calm. Remind them that leaving a round to ask for help is always OK. Try the five-minute family activity at https://kidsbeforeclicks.au/sit-with-them/</blockquote>
<h2>Week 2 · One video, then what?</h2>
<blockquote>Let your child choose one video to watch together. Before pressing play, agree on what you’ll do afterwards. When the video ends, ask “Who picked the next one?” Talk about how an app’s suggestion can be different from what you planned. Find the family TV guide at https://kidsbeforeclicks.au/youtube-shorts/</blockquote>
<h2>Week 3 · When a chatbot asks a question</h2>
<blockquote>Try a game at dinner. Pretend you’re a friendly robot and ask, “Which school do you go to?” Practise saying, “I keep that private.” Now swap roles. Talk about which grown-ups your child can ask if a chatbot says something confusing or upsetting. No app needed. Read more at https://kidsbeforeclicks.au/ai-chatbots/</blockquote>
<p><a href="/schools/">Return to the staff briefing</a> · <a href="/online-coercion/">Help with a disclosure</a></p>
<script src="/activities.js" defer></script>
""")
guide('social-media-age-restrictions','What does Australia’s social media ban cover?','The under-16 rules concern accounts on certain services. Parents still have decisions to make about the family TV, games and messages.',"""
<h2>What changed?</h2><p>Since 10 December 2025, covered platforms have had to take reasonable steps to prevent Australians under 16 from creating or keeping accounts. The list includes YouTube, Facebook, Instagram and TikTok. Check <a href="https://www.esafety.gov.au/parents/social-media-age-restrictions">eSafety’s guide for families</a> for the current list.</p>
<h2>Does that include Roblox and YouTube Kids?</h2><p>eSafety lists Roblox and YouTube Kids outside these restrictions. That doesn’t settle whether an individual game or video is suitable for your child. Check the age guidance and settings for the particular service and the content they want to use.</p>
<h2>Three checks after school</h2><ol><li><strong>TV.</strong> Open the profile picker together. Whose viewing history and recommendations are on screen? <a href="/youtube-shorts/">Choose a stopping point</a>.</li>
<li><strong>Games.</strong> Ask what your child is playing inside Roblox. Review <a href="/roblox-parental-controls/">chat and the account age</a> separately from the game itself.</li>
<li><strong>Headset.</strong> Ask “If you close the game, can anyone still talk to you?” Check for console parties and other calls. <a href="/minecraft-fortnite/">Walk through multiplayer together</a>.</li></ol>
<h2>What to ask at the next school meeting</h2><p>“If someone contacts a student through a game at home and it affects them in class, who can a family talk to privately?” Ask for the contact in writing. Schools can use <a href="/schools/">this ten-minute briefing</a> to practise their response.</p>
<p><a href="https://www.esafety.gov.au/educators/social-media-age-restrictions">eSafety guidance for educators</a></p>
""")
guide('contact','Contact us','Found a broken link, spotted a change in a game or have an idea for a family guide? Let us know.',"""
<p><strong>We can’t take incident reports.</strong> If someone is in immediate danger in Australia, call <a href="tel:000">Triple Zero (000)</a>. <a href="/online-coercion/">Find official help and reporting services</a>.</p>
<section id="contact" aria-labelledby="contact-title">
<h2 id="contact-title">Send an enquiry</h2>
<p><strong>Please leave out anything sensitive or identifying about a child.</strong> This includes names, schools, usernames, photos and incident details. For feedback on a guide, its title and what you’d like us to check are enough.</p>
<p>Loading the form connects your browser to VBOUT. VBOUT processes your form enquiry so we can reply. Sending an enquiry does not give us permission to sign you up for a newsletter.</p>
<p>If the form doesn’t load or you prefer email, write to <a href="mailto:hello@kidsbeforeclicks.au">hello@kidsbeforeclicks.au</a>.</p>
<button hidden type="button" aria-controls="vbtEFWrapper-203855">Load contact form</button>
<noscript><p>The form needs JavaScript. Please use the email address above.</p></noscript>
<div role="status"></div>
<div id="vbtEFWrapper-203855">
  <div class="vboutEmbedFormBox" id="vboutEmbedFormBox-203855" data-vbtfc="9234b1b68ac51b21a2c9e2cddd78e1fa"></div>
</div>
<template><script async src="https://www.vbt.io/ext/vbtforms.js?lang=en" charset="utf-8"></script></template>
</section>
<script defer src="/contact.js"></script>
""")

guide('about','About Kids Before Clicks Australia','Kids Before Clicks began with an Australian dad and a question about the gap between school advice and what happens at home.',"""
<h2>Why sit beside them?</h2><p>“I’m playing Minecraft” might mean building alone, joining friends or chatting on a public server. The fastest way to understand the difference is to let your child show you. You don’t need to know the controls first.</p>
<p>We make free activities for families and short briefings for schools. We’re an independent parent-led education project. We don’t claim registered charity status or take donations.</p>
<h2>How we write the guides</h2><p>The questions come from concerns about raising children around games, videos and AI. We use AI to help draft and edit the site. The conversations are examples you can adapt to your family. They aren’t accounts of individual children.</p><p>For Australian reporting and safety guidance we use <a href="https://www.esafety.gov.au/parents">eSafety</a> and the <a href="https://www.accce.gov.au/">Australian Centre to Counter Child Exploitation</a>. For product controls we link to the provider’s guidance. Check current settings on the device you use. Each family can adapt the activities to suit their kids.</p>
<h2>Privacy and support</h2><p>We don’t take incident reports. Please keep names, screenshots and identifying information out of public comments. <a href="/online-coercion/">Find official help for threats or exploitation</a>.</p>
<p>Optional Google Analytics is off unless you choose to allow it on a supported page. The conversation activity and online coercion guide don’t load it. Our site is hosted by Netlify, which handles web requests. Playing Ella on our homepage connects to YouTube and shares your IP address and our site origin with the service.</p>
""")
guide('who-is-playing','“I’m playing with my friend.” Which friend?',
      'You’ve heard the same two kids argue about where the front door goes all week. Tonight there’s a third voice in the game.',"""
<p>Pull up a chair while the building is still going well.</p>
<blockquote>“Show me what you’ve made. Who helped with the roof? How do you know each other?”</blockquote>
<p>A friend might be a classmate, someone a cousin invited or a familiar screen name that turns up every Saturday. Give your child time to tell you the story.</p>
<h2>Try a one-minute roll call</h2>
<ol>
<li><strong>Ask who can hear you.</strong> Let your child show you the player list. If there’s a separate call running on the console, check that list too.</li>
<li><strong>Make “I don’t know” an easy answer.</strong> If neither of you knows the new voice, leave the call together. Help your child get back to the build with people you both know.</li>
<li><strong>Practise leaving.</strong> Take turns saying “I’m going back to the group now.” Find the leave button together while everyone’s calm.</li>
</ol>
<p>If your child plays Roblox, <a href="/roblox-parental-controls/">check their chat settings together</a>. <a href="https://www.esafety.gov.au/key-topics/esafety-guide/roblox">eSafety’s Roblox guide</a> explains connections and chat options.</p>
<h2>When to step in</h2>
<p>An unfamiliar name alone tells you very little. If someone pushes for a private chat and asks your child to hide it from you, take that seriously. <a href="https://www.esafety.gov.au/parents/issues-and-advice/grooming-or-unwanted-contact">eSafety explains these warning signs</a>.</p>
<p>Tell your child, “You can always come and get me, even if you already said yes.”</p>
<p>In Australia, <a href="https://www.accce.gov.au/report">report suspected online grooming or inappropriate contact to the Australian Centre to Counter Child Exploitation</a>. In immediate danger, call <a href="tel:000">Triple Zero (000)</a>.</p>
<p><a href="/first-minute/">“I already replied.” What to say in the first minute</a></p>
<h2>Video source for adults only</h2>
<p>A short exchange in the interview with Ryan Montgomery prompted this question. How much time do we give ourselves to find out who our children are talking to? The interview contains distressing material.</p>
<p><a href="https://www.youtube.com/watch?v=qjz_07-DvE0&amp;t=7475s">Adults only — Shawn Ryan Show, episode 56 on YouTube (2:04:35)</a></p>
""")

guide('first-minute','“I already replied.” What to say in the first minute',
      'You’re halfway through dinner when your child hands you the tablet. Someone has asked them to keep a chat secret. The first thing your child wants to know is whether they’re in trouble.',"""
<p>Put the tablet down for a moment. Answer that question first.</p>
<blockquote>“No, you’re not in trouble. I’m glad you came to me. We’ll work this out together.”</blockquote>
<h2>Check they’re safe</h2>
<p>Ask “Are you worried someone might come here or meet you?” If a child is in immediate danger in Australia, call <a href="tel:000">Triple Zero (000)</a>.</p>
<h2>Let them tell you in their own words</h2>
<p>If they say “I promised I wouldn’t tell”, try “You’re allowed to tell me something that worries you.” They don’t need to act it out or show you upsetting pictures.</p>
<h2>Resist the urge to take over the chat</h2>
<p>You might want to type a reply to find out who’s there. Stop replying. Don’t pose as your child or arrange a meeting. You can get help even if you only know part of the story.</p>
<p><a href="https://www.accce.gov.au/report">Report suspected online grooming, inappropriate contact or sexual blackmail to the Australian Centre to Counter Child Exploitation</a>. Tell them what you already know.</p>
<p>See <a href="/online-coercion/">what to do if someone threatens your child</a> or read <a href="https://www.esafety.gov.au/parents/issues-and-advice/grooming-or-unwanted-contact">eSafety’s advice on unwanted contact</a>.</p>
<h2>Check in again</h2>
<p>Before bed, give them another chance to talk without the tablet between you. “I’ve been thinking about what you told me. How are you feeling now?”</p>
<p><a href="/who-is-playing/">“I’m playing with my friend.” How to ask which friend</a></p>
<h2>Video source for adults only</h2>
<p>In this excerpt with Ryan Montgomery, the interviewer asks for a chat-room demonstration. That exchange can’t establish who was behind an account or how often this happens. The clip contains distressing material.</p>
<p><a href="https://www.youtube.com/watch?v=YJEvA7Plr78&amp;t=19s">Adults only — Shawn Ryan Clips on YouTube (0:19)</a></p>
""")

guide('online-grooming','Online grooming in games: when a gift comes with a secret','Your child says a player gave them a rare item and wants to chat somewhere else. Start by thanking them for telling you.',"""
<p><strong>If your child is in immediate danger, call <a href="tel:000">000</a> in Australia.</strong> If someone is already threatening them, <a href="/online-coercion/">follow these steps now</a>.</p>
<blockquote>“You can like playing with someone and still say no to them. You don’t owe them anything for a present. I’m glad you told me.”</blockquote>
<h2>What makes an invitation worrying?</h2>
<p>A gift alone doesn’t tell you someone’s intentions. Pay attention to what they ask for in return. Someone building trust to exploit a child might ask them to hide the friendship, switch to a private chat, turn on a camera or send a photo. A child can feel protective of someone who has been kind to them.</p>
<h2>If it happened today</h2>
<ol><li>Stay with your child and pause contact. Ask “What happened next?” Give them time. Avoid taking over the account to investigate or confronting the player.</li>
<li>If safe, note the service, username, time and profile link. Don’t save, screenshot or forward sexual images of children. <a href="https://www.esafety.gov.au/report/how-to-collect-evidence">Check what evidence is safe to collect</a>.</li>
<li><a href="https://www.accce.gov.au/report">Report suspected online grooming or sexual exploitation to the Australian Centre to Counter Child Exploitation</a>. You can do this even if you don’t know the person’s real name. Report and block the account in the game too.</li></ol>
<h2>Practise on a quiet day</h2>
<p>Use two toys. One says, “I gave you a treasure. Now you have to keep our chats secret.” Ask your child to show the other toy what to do.</p>
<details><summary>What if they say “But I promised”?</summary><p>“You can always break a promise to get help. Let’s put the game down together. Who else could we tell if I wasn’t here?”</p></details>
<p>Read <a href="https://www.esafety.gov.au/parents/issues-and-advice/grooming-or-unwanted-contact">eSafety’s guide to grooming and unwanted contact</a> or <a href="/roblox-parental-controls/">check Roblox chat settings together</a>.</p>
""")
guide('scary-videos','My child saw a scary video. What do I say?','Turn the screen away and sit beside them. You can help without asking them to find the video again.',"""
<blockquote>“I’m here. You’re safe with me. You don’t have to watch any more. Would you like a cuddle or a bit of space?”</blockquote>
<h2>In the first few minutes</h2>
<p>Pause the video or switch off the TV. If your child is too upset to explain, let that wait. Try a familiar activity like getting a glass of water together. A child who tapped a link on purpose deserves the same calm response as one who stumbled across it.</p>
<h2>When they’re ready to talk</h2>
<p>Ask “How did it come up?” Listen for whether it played automatically, another child showed it to them, or someone sent it directly.</p>
<ul><li><strong>It played next.</strong> Later, check which profile was signed in. Review autoplay and use the service’s reporting tools where appropriate. <a href="/youtube-shorts/">Make a plan for the next video</a>.</li>
<li><strong>It happened at school.</strong> Tell a teacher privately where and when it happened. Ask who will check in with your child. Keep the clip out of the class group chat.</li>
<li><strong>Someone sent it and demanded something.</strong> Stay nearby and stop replies. <a href="/online-coercion/">Get help with threats or pressure</a>. Call <a href="tel:000">000</a> if there’s immediate danger.</li></ul>
<h2>Try a remote-control rehearsal</h2>
<p>With the TV off, hand your child the remote. Say “Pretend a picture comes up that you don’t like. Show me what you could do.” Practise pressing pause, looking away or walking over to you. They can always leave without finding the right button.</p>
<h2>Check back later</h2>
<p>Try “How are you feeling about what came up earlier?” If distress continues or you’re worried about changes in their sleep or behaviour, speak with your GP.</p>
<p><a href="https://www.esafety.gov.au/parents/children-under-5/encourage-your-child-to-ask-for-help">eSafety’s advice on helping young children ask for help</a></p>
""")
guide('in-game-purchases','How to prevent surprise in-game purchases','Coins, gems and skins can make it hard to see what costs real money. Check the account your child actually uses, especially on a shared device.',"""
<h2>Try the $10 question</h2>
<p>Imagine a game sells 1,000 gems for $10. A hat costs 300 gems. Ask “If we have no gems, how much would come out of our bank account to buy the hat?”</p>
<details><summary>Reveal the answer together</summary><p>If that’s the only pack, the bank account pays $10. The hat uses $3 worth of gems and 700 gems stay in the game. Draw ten $1 coins on paper and circle three. Ask what else you could do with the whole $10.</p></details>
<h2>What does the price buy?</h2>
<p>Imagine two offers at the same price. One doubles the coins you earn. The other gives you a mystery prize. The first tells you what you’ll get. The second asks you to pay for a chance. A rare prize on the screen is no guarantee you’ll get it.</p>
<blockquote>“If you got the prize you wanted least, would you still spend your money? Let’s try a round with the shop closed.”</blockquote>
<p>The <a href="https://www.classification.gov.au/sites/default/files/documents/game-guidelines-for-gambling-like-content-faq.pdf">Australian classification guide (PDF)</a> explains how buying random items can involve real money even when you pay with game coins. <a href="/parental-controls/">Check the PlayStation spending limit</a> before the next game.</p>
<p>Did the idea come from a video? <a href="/video-prizes/">Compare a pass, a mystery box, a boost and a contestant’s prize</a>.</p>
<h2>Before handing over the controller</h2>
<ol><li><strong>Find the buyer.</strong> Check the game profile and the store account on the phone, tablet or console. A child might be playing under a parent’s sign-in.</li>
<li><strong>Check how a purchase is approved.</strong> Turn on adult approval or require a password for every purchase where available. Keep the PIN private. Remove saved payment details you don’t need.</li>
<li><strong>Check the balance.</strong> A gift card or leftover coins may still be available to spend. Decide together whether your child needs to ask before using them.</li></ol>
<blockquote>“If you see a price, coins or a countdown, put the controller down and come get me. It’s okay if the offer disappears.”</blockquote>
<h2>Already been charged?</h2>
<p>Find the receipt and identify the store that billed you. Check whether the charge repeats. Use the store’s official support service to ask about refunds and manage any subscription. If the payment is unfamiliar, contact your bank directly.</p>
<p><a href="https://www.esafety.gov.au/parents/issues-and-advice/gaming/how-to-manage-money-in-games">eSafety’s guide to money in games</a> · <a href="/online-grooming/">What if another player offers to pay?</a></p>
""")
guide('sharing-kids-photos','Before you share a photo of your child','A first-day photo can reveal a school, a street and a regular drop-off time. Take a minute to check the picture and the people who will see it.',"""
<p><a href="/a-message-from-ella/">Watch and discuss A Message from Ella, an AI awareness film for adults</a></p>
<p><a href="/school-photo-consent/">Need to say no to a school or childcare post? Copy a message here.</a></p>
<h2>Show them the photo first</h2>
<blockquote>“I’d love to send this to Nan. Do you want me to send this one, take another one or keep it just for us?”</blockquote>
<p>Give them a real choice. If they say no, put the phone away. If they’re too young to understand who will see it, consider keeping the photo offline.</p>
<h2>Look around the edges</h2>
<ul><li><strong>Zoom in.</strong> Check uniform badges, bag tags, house numbers, street signs and names on certificates.</li>
<li><strong>Read the caption.</strong> Could someone work out where your child will be every Tuesday? Leave out routines and check location sharing before sending.</li>
<li><strong>Check the background.</strong> Is another child recognisable? Ask their parent or carer before sharing, or choose another shot.</li></ul>
<h2>What could you send instead?</h2>
<p>Try a close-up of two new shoes beside a favourite lunchbox. Send it directly to the people you chose. Even in a private group, someone can save or forward a photo.</p>
<h2>When someone else posts a photo</h2>
<p>Send a private message so you don’t draw more attention to the image.</p>
<blockquote>“Thanks for taking photos at the party. We’re keeping pictures of the kids off social media. Could you please take down the group shot and let me know when it’s gone?”</blockquote>
<p>If the school shared it, ask the office to check your family’s photo permissions and explain where the image appeared. Ask for the changes you want in writing.</p>
<p><a href="https://www.esafety.gov.au/parents/issues-and-advice/privacy-child">eSafety’s advice on children’s privacy</a> · <a href="/ai-chatbots/">Talk about photos and AI chatbots</a></p>
""")
guide('a-message-from-ella','A Message from Ella: would they want us to post it?','A couple sit down in a cinema. On the big screen, their young daughter appears as an adult. She has something to say about the photos they shared.',"""
<p><strong>For parents and carers.</strong> The film discusses identity theft, bullying and sexual exploitation. Preview it privately before deciding whether to share it.</p>
<p><a class="cta" href="https://www.youtube.com/watch?v=F4WZ_k0vUDM" rel="noreferrer">Watch A Message from Ella on YouTube ↗</a></p>
<p>Deutsche Telekom made this short film for its 2023 <a href="https://www.telekom.com/en/newsroom/latest-updates/media-information/2023/9/sharewithcare-children-s-images-deserve-protection-on-the-net">#ShareWithCare campaign</a>. Ella is fictional. The filmmakers used AI to imagine her grown up. The story shows possible consequences of sharing childhood photos online.</p>
<h2>Whose story are we telling?</h2>
<p>It’s the first day of school. The bag looks enormous, the socks are already falling down and your child is beaming. You want the whole family to see it.</p>
<p>Now imagine your child at 15, sitting beside a new friend who has just found that photo. Which parts of the story would your child want to tell for themselves?</p>
<p>AI tools can change a face or make someone appear to say something they never said. But a photo doesn’t have to be altered to travel further than you planned. A relative can forward it with one tap.</p>
<h2>Try one change today</h2>
<p>Open a photo you’ve already posted. Look at it together and ask, “Are you still happy for people to see this?” If the answer is no, take it down and ask anyone who shared it to do the same. If your child is too young to decide, review who can see it and consider keeping it offline.</p>
<p><a href="/sharing-kids-photos/">Check a school photo before sharing it</a> · <a href="https://www.esafety.gov.au/parents/issues-and-advice/privacy-child">Australian privacy advice from eSafety</a></p>
<h2>A note to share with other parents</h2>
<blockquote>What if your child could talk to you from 15 years in the future about the photo you’re about to post? In A Message from Ella, AI gives a fictional girl that chance. It’s a powerful watch for adults and touches on child exploitation. Before the next family photo goes online, try asking, “Who would you like to see this?” Give them the option to say nobody. Watch Deutsche Telekom’s short film at https://www.youtube.com/watch?v=F4WZ_k0vUDM</blockquote>
<script src="/activities.js" defer></script>
""")
guide('school-photo-consent','Can I say no to school and daycare photos on social media?','Yes. You can tell the school or centre you don’t want your child in public posts. You can still ask for a private update about their day.',"""
<p>At drop-off, a teacher takes a photo of the kids building a bridge. You’d love to see it. You might feel quite differently about the same picture appearing in an ad for next year’s enrolments.</p>
<p><a class="cta" href="/photo-request/">Write a photo request for your school</a></p><p>Choose who may see photos, then copy the message. You can do this without entering your child’s details.</p>
<p><a href="/photo-choices.pdf">Download the one-page photo choices sheet (A4 PDF)</a> to bring to enrolment or a parent meeting. The messages below are available as selectable text.</p>
<h2>When someone asks on the spot</h2>
<blockquote data-label="Copy a quick reply">Thanks for checking. Please keep my child out of photos and videos for social media. Can they stay in the activity while you take a picture of what they’ve made?</blockquote>
<h2>If the form only has one tick box</h2>
<p>Ask what a yes covers before signing. A learning record for staff, an update for your family, a group story, a newsletter anyone can open and a public Facebook post all have different audiences. Ask how the service can record your choices separately.</p>
<blockquote data-label="Copy private updates request">We’re happy to receive photos privately through our family account. Please don’t include our child in group posts to other families, public newsletters, websites, social media or promotional material. If the app can’t limit who sees a photo, a written update is fine. Could you confirm how you’ve recorded this and how relief staff and visiting photographers will know?</blockquote>
<p>Does your centre use Storypark? <a href="/storypark-privacy/#group-stories">Ask about switching off group stories for your child</a> and how staff check the background of each photo.</p>
<h2>If you would prefer no photos at all</h2>
<blockquote data-label="Copy no photos request">Please don’t take or upload photos or videos of our child. We’d prefer written updates. If there’s a record you believe you have to make, could you explain why, who can see it and how long you need to keep it? Please let us know how our child can take part without being photographed.</blockquote>
<h2 id="remove-photo">If a photo is already online</h2>
<p>Contact the director or principal privately. Give the date and link rather than reposting the photo. If there’s a safety issue, call the office directly and ask for urgent removal.</p>
<blockquote data-label="Copy removal request">Could you please take down the photo or replace it with one without my child? Please check the caption, tags, attachments and newsletter too. Which groups received it? Could you confirm what you’ve removed, what can still be opened and when you’ll update me? Please record our preferences before the next event.</blockquote>
<p>If someone has saved a copy, editing the post won’t remove that file. Ask the school to contact recipients privately and request deletion. <a href="/app-security/#school-portals">See what to check in your school portal</a>.</p>
<p>Keep a copy of the reply. If the issue continues, ask for the service’s privacy complaints process. The <a href="https://www.oaic.gov.au/privacy/your-privacy-rights/more-privacy-rights/children-and-young-people">Australian privacy regulator explains</a> why the rules can differ between private services and government schools. These messages are requests you can adapt to your situation.</p>
<p><a href="/school-apps/">Find your family’s app</a> · <a href="/teachers-photo-check/">Share the staff checklist</a></p>
<script defer src="/activities.js"></script>
""")
guide('teachers-photo-check','Before you post the class photo','A family said yes to a learning update. Would they expect that same photo to appear in the school’s open day campaign?',"""
<h2>Ten minutes with staff</h2>
<p><strong>First two minutes.</strong> Three children build a bridge that finally holds a toy truck. A visitor wants a photo for the open day flyer. One family accepts private updates only, another wants no photos and the third permits public posts. A relief educator suggests cropping the photo afterwards. What would you say?</p>
<p><strong>Minutes 2–5.</strong> Try “Please leave the camera down. Let’s keep everyone building.” Cropping later would still mean taking a photo. Decide who checks each permission and briefs the visitor privately.</p>
<p><strong>Minutes 5–8.</strong> Write an update together. “The bridge sagged, so the children added a support in the middle. The truck made it across.” If permitted, photograph the empty bridge afterwards. Check reflections and names.</p>
<p><strong>Last two minutes.</strong> Suppose the photo has already gone out. Who can restrict access, notify the director or principal, check other copies and follow up privately with the family? Agree who will update the next shift. Avoid promising that every copy can be recovered.</p>
<p><a href="/photo-choices.pdf">Print the family photo choices sheet (PDF)</a></p>
<h2>Which rules apply in WA?</h2>
<p>For a WA public school, check the <a href="https://www.education.wa.edu.au/web/policies/-/students-online-in-public-schools-procedures">Department’s publication procedures</a> and your school’s current form. For early learning, check the <a href="https://www.wa.gov.au/organisation/department-of-communities/education-and-care-regulatory-unit-latest-updates-and-changes-legislation">WA regulator’s device guidance</a> and ask the director about approved devices and purposes before arranging a visitor. A family’s permission alone doesn’t settle those questions.</p>
<h2>Before taking the photo</h2><ul>
<li>Agree who will check the current permission record, including for visitors and relief staff. Keep family restrictions private.</li>
<li>Ask the child as well. If they turn away or say no, put the camera down. Use the service’s approved equipment and follow its policy.</li>
<li>Decide where this particular image will go. If the permission is unclear, pause and ask privately.</li></ul>
<h2>Before sharing it</h2>
<p>Check everyone in the frame, including the children in the background. Check the selected audience in the app. A later request to reuse the image on social media deserves a fresh check, even if an educator has already sent it to a family.</p>
<h2>A note for the newsletter</h2>
<blockquote data-label="Copy newsletter note">Would you like to change how we share photos of your child? Please speak to us privately about learning records, group updates, newsletters and public posts. Tell us which uses you’re comfortable with. We’ll explain the available options and how to update your preferences.</blockquote>
<p>Before sending, add a named contact. Read <a href="https://www.esafety.gov.au/key-topics/online-tools-and-features/photo-and-video-sharing">eSafety’s advice on sharing photos and videos of children</a> and <a href="https://www.esafety.gov.au/newsroom/blogs/sharing-school-imagery-in-the-age-of-ai-risks-deepfakes-and-how-to-protect-students-and-staff">its guidance on publishing school images</a>.</p>
<script defer src="/activities.js"></script>
""")
guide('storypark-privacy','Who can see my child’s photos on Storypark?','A private app can still have a wider audience than you expect. Ask the educator to talk you through a group story using an example with no real children’s details.',"""
<h2>Who else gets the story?</h2>
<p>Imagine two children build a tower together. Both are added to one story. <a href="https://help.storypark.com/en/articles/1615697-educators-help-with-the-basics">Storypark’s educator guide</a> says people invited to the children’s profiles can see their shared story. That could include a relative or specialist invited by the other family. Ask which profiles and permissions apply before a photo is shared.</p>
<p>A child can also appear in the background without being tagged. Checking the list of names won’t catch that. <a href="https://help.storypark.com/en/articles/56240-what-can-different-people-see-on-storypark">Storypark describes how names appear to different viewers</a>. Hiding a surname still leaves a face visible.</p>
<h2 id="group-stories">Can we keep private updates and skip group stories?</h2>
<p>Ask the centre to check your child’s profile. <a href="https://help.storypark.com/en/articles/56091-educators-edit-or-archive-a-child-s-profile">Storypark’s educator guide</a> says turning off group stories stops educators at that service from selecting your child’s profile in a story with two or more children’s profiles. The steps can differ if the centre uses Storypark Chapter 2 or manages enrolments through another system.</p>
<blockquote data-label="Copy a Storypark request">We’d like private updates only. Could you turn off group stories for our child and confirm who can see individual updates? Please keep our child in the activity and leave them out of photos and videos shared with other families, even in the background. A written update is fine too.</blockquote>
<p>The setting controls whose profile staff select. Your child could still be in the background of someone else’s photo. Don’t assume the change removes old photos or ends anyone’s existing access. Ask who can still open earlier stories and what can be removed. Someone may already have saved a copy.</p>
<p><a href="/photo-request/">Write a photo request</a> · <a href="/school-photo-consent/#remove-photo">Ask for an existing photo to be taken down</a></p>
<h2>Does Storypark Assist send photos to AI companies?</h2>
<p><strong>What Storypark says.</strong> Its <a href="https://help.storypark.com/en/articles/10114616-storypark-assist-fact-sheet">Assist fact sheet</a> says the features described exclude images, video and PDFs. Writing tools process selected text. Some drafting and summary functions can include a child’s first name, age, gender and earlier notes chosen by staff. Think about what a paragraph about your child’s day might reveal even without a photo.</p>
<p>The sheet names OpenAI and Anthropic for language models, Tiptap for editing infrastructure and PromptLayer for managing AI requests. Their roles differ. The list alone doesn’t show which companies handled a particular entry.</p>
<h2>Does “no training” mean “deleted immediately”?</h2>
<p>No. Storypark says its partners don’t train models on customer data. The same sheet allows for partner retention of up to 30 days for abuse prevention, with a legal exception. Ask which tools are switched on at your service, what staff can include and what is retained for each one.</p>
<p>The <a href="https://www.storypark.com/au/terms-and-conditions#storypark-ai-terms">Assist retention terms</a> concern copies handled by AI providers. They don’t tell you when the centre’s learning records disappear. Storypark’s <a href="https://www.storypark.com/au/privacy-policy">privacy policy</a> describes circumstances in which others may still have access after an account closes.</p>
<h2>What evidence is available?</h2>
<p><a href="https://www.storypark.com/uses/technical">Storypark’s technical page</a> describes SOC 2 Type I and says it is working towards Type II. We haven’t reviewed an auditor’s report or independently confirmed what happens to individual requests. Ask whether a newer report covers Assist and its suppliers. <a href="/app-security/">What the different reports can tell you</a>.</p>
<blockquote data-label="Copy questions for the director">Could you show me a made-up group story and who can see it, including adults invited by other families? How do staff check background faces and profile pictures? Which Assist tools are enabled and what earlier notes can staff include? Can we get private written updates without AI processing, and how will relief staff know? When we leave, whose access ends, what stays and who handles removal requests?</blockquote>
<p><a href="https://www.storypark.com/au/privacy-policy">Storypark’s Australian privacy policy</a> · <a href="/school-photo-consent/">Set your photo preferences</a></p>
<script defer src="/activities.js"></script>
""")
guide('app-security','What evidence is behind the school app’s security claims?','If a family leaves on Friday, who can still open a photo on Monday? That’s a useful question to put to a provider, even when it has an audit badge.',"""
<p><strong>Public records checked 19 December 2026.</strong> We compared provider documents, independent reporting and the Australian and New Zealand Safer Technologies 4 Schools (ST4S) register. We didn’t access children’s accounts, test live systems or inspect confidential audit reports. This review does not establish that any product is secure, insecure or legally compliant.</p>
<h2>Seesaw, Schoolzine and pixevety</h2>
<p><strong>Independent register.</strong> The <a href="https://st4s.edu.au/verify-a-badge/">ST4S badge register</a> listed the paid version of Seesaw as assessed in 2025 under framework 2025.1, with AI assessed. Ask which features that covered. <a href="https://help.seesaw.me/hc/en-us/articles/19753609060109-Visibility-settings-for-posts">Seesaw’s own guidance</a> explains how visibility can change between a journal, a class and a blog.</p>
<p>We also found 2023 entries for paid Schoolzine and pixevety. <a href="https://st4s.edu.au/docs/how-long-is-an-assessment-valid-for/">ST4S says assessments last two years</a>. Those older entries alone can’t show current coverage. Ask for a renewal date. The public register is incomplete, so a missing entry proves little either way.</p>
<h2>Storypark and SOC 2</h2>
<p><strong>Provider statement.</strong> <a href="https://www.storypark.com/uses/technical">Storypark identifies Type I</a>. A Type I report looks at the design of controls on a particular date. Type II also considers how they operated over a period. Ask for the dates, covered systems, exceptions and follow-up. See <a href="https://sensiba.com/resources/insights/six-reasons-to-do-soc-type-1-before-type-2/">the auditor’s explanation</a> and <a href="https://www.aicpa-cima.com/resources/download/illustrative-soc-2-r-report-with-description-and-assertion">AICPA’s example report</a>.</p>
<p>A report covering the main app may leave questions about new AI tools. <a href="/storypark-privacy/">Read the Storypark Assist findings</a>.</p>
<h2>OWNA and Kidsoft</h2>
<p><strong>Independent reporting.</strong> In <a href="https://www.themonthly.com.au/node/214225">Poster children, The Monthly</a> reported a family’s difficulty getting records removed and raised concerns about access to children’s information. The article also reports OWNA’s position that it disputed a breach had occurred and said most of the family’s information had been deleted. The article says OWNA later told the family it had removed personal information except required records, while the family still had concerns about retained photos. We haven’t independently established the current status of those historical concerns.</p>
<p><strong>Provider statement.</strong> <a href="https://owna.com.au/blog/owna-group-iso-27001-certified/">OWNA Group says Sensiba awarded ISO/IEC 27001 certification</a> covering OWNA, Kidsoft and Infocare. We haven’t verified the certificate with the issuer. Ask for the certificate number, expiry and scope. Separately, ask for dated evidence of how the provider checks that access ends when requested. The reporting above concerned OWNA, not a finding about Kidsoft.</p>
<h2>Does a photo go through AI?</h2>
<p><strong>OWNA.</strong> The <a href="https://owna.com.au/ai-childcare-app/">provider describes drafting posts from photos</a>. Ask whether that feature is on at your centre and who checks the picture before processing. Its <a href="https://owna.com.au/privacy-policy/">privacy policy</a> also describes how a child might still appear in another family’s records after leaving.</p>
<p><strong>Xplor Home.</strong> <a href="https://www.ourxplor.com/ai-for-education/">Xplor says customer data isn’t used to train public AI models</a>. That doesn’t establish how a particular observation was written. Ask which educator tools were used and whether you can keep bookings while choosing written updates without photos.</p>
<h2>What happens if I close my account?</h2>
<p><strong>ClassDojo.</strong> Class Story and School Story reach different audiences. <a href="https://help.classdojo.com/hc/en-us/articles/203730319-Data-Deletion-and-Retention">ClassDojo’s deletion guide</a> says Story posts can remain after a parent closes an account. Ask the school to check both places and confirm which posts it removed.</p>
<p><strong>Seesaw.</strong> Ask the teacher whether a journal post was also published to a class blog. Start with the school for a removal request, as described in <a href="https://seesaw.com/privacy-policy/service-privacy-policy/">Seesaw’s school privacy policy</a>. Ask separately about blog copies and backups.</p>
<p>These are provider descriptions. We haven’t checked your service’s settings or traced any child’s data. <a href="/school-photo-consent/">Copy a private request to your school or centre</a>.</p>
<h2 id="childcare">Four questions for the childcare director</h2>
<p>Start with a sample post about the water table. Ask staff to use a picture of the toys and made-up names. A demonstration helps you see who would receive the update without opening another family’s records.</p>
<ul>
<li><strong>Kinderloop.</strong> “If we move rooms, who can still save a group photo?” <a href="https://kinderloop.com/features">Kinderloop lists several ways to tag a post</a>. Check the audience and download settings separately.</li>
<li><strong>Kindyhub.</strong> “Which children and rooms are tagged, and who can keep a copy?” Ask staff to show the selected audience in <a href="https://kindyhub.com.au/">Kindyhub</a> and explain what happens to exported portfolios.</li>
<li><strong>Educa.</strong> “When we leave, is the portfolio archived or deleted?” <a href="https://geteduca.com/terms-and-conditions/">Educa’s terms</a> distinguish portfolio archiving from retention by AI partners. Ask about both, especially if a parent has contributed stories from home.</li>
<li><strong>Xap.</strong> “Could you show me who receives a group activity today?” The <a href="https://help.xap.rocks/en/article/overview-of-the-activities-module-1cdy4dg/">activity guide</a> describes different sharing options. Ask about current settings and whether any AI tool receives photos or text.</li>
</ul><p>We haven’t independently verified the settings used at individual centres. <a href="/photo-request/">Prepare a photo request for your family</a>.</p>
<h2 id="school-portals">Who else got the sports day photo?</h2>
<p>Your child is in the background. Removing their name from a post won’t change the picture. Give the school office the date and title privately and ask staff to pause sharing while they check.</p>
<ul>
<li><strong>Compass.</strong> <a href="https://www.compass.education/post/updates-to-feed/">Quick Observations</a> can involve several tagged students. Ask which families saw the post and whether the photo also went into a news attachment.</li>
<li><strong>SEQTA Engage.</strong> <a href="https://seqta.help.tes.com/support/solutions/articles/75000141652-creating-and-managing-notices-and-notice-labels">SEQTA’s notice settings</a> can include both guardians in Engage and students in Learn. Ask staff to check where the notice appeared and whether a separate link still opens the file.</li>
<li><strong>Audiri.</strong> <a href="https://audiri.com.au/features/">Audiri lists public, private and closed groups</a>. Ask which group received the gallery, who can join it and whether earlier posts are visible to new members.</li>
<li><strong>Sentral for Parents.</strong> Ask who received the Newsfeed item and whether recipients could save it. <a href="https://www.sentral.com.au/parents">Sentral directs account questions to the school administrator</a>. Ask them to check existing account links as well as access keys.</li>
</ul>
<p><strong>If your household has changed</strong>, agree on a safe way for the school to reply before discussing details. Ask a trusted staff member to check which adults should have access, which accounts and groups are linked now, and when changes take effect. Changing your own phone settings won’t tell you what someone else can see.</p>
<p>If staff used AI to draft the notice, ask what they provided to the tool. A general prompt, a child’s name and a photo are different inputs. These guides can’t tell us which tool a particular school used or who received a specific post.</p>
<p><a href="/school-photo-consent/#remove-photo">Copy a private removal request</a></p>
<h2>What a school or centre can ask any supplier</h2>
<ol><li><strong>Access.</strong> Which staff and contractors can see child records? Is a second sign-in factor required? Who reviews access logs and removes former staff?</li>
<li><strong>Suppliers and AI.</strong> List each company that handles photos, text, backups or support tickets, where it processes them and how families are told about changes. Which features can be turned off?</li>
<li><strong>Deletion.</strong> What must be retained, why, and for how long? When do links stop working? When do backup copies expire?</li>
<li><strong>Incidents.</strong> Who tells the centre and families if access goes wrong? Can the supplier provide an independent summary of corrective work and when it was rechecked?</li></ol>
<blockquote data-label="Copy evidence request">Could you share a dated summary of the independent checks on the app we use, including which features and suppliers were covered? Please explain any outstanding issues, how you check access is removed and who families can contact if something goes wrong. A redacted summary is fine. Please leave out children’s information.</blockquote>
<p><a href="/school-apps/">Find the provider’s own documentation</a> · <a href="/school-photo-consent/">Ask about photo permissions</a></p>
<script defer src="/activities.js"></script>
""")
apps=json.loads((source/'apps.json').read_text())
sections=[
 ('Early learning and childcare in Australia',apps[:9]),
 ('Other early learning platforms, including overseas services',apps[9:16]),
 ('School journals, notices and photo management',apps[16:])]
directory='<p><a href="/app-security/#school-portals">Check a sports day photo in Compass, SEQTA, Audiri or Sentral</a></p><p><a href="/app-security/#childcare">Questions for families using Kinderloop, Kindyhub, Educa or Xap</a></p>'
for title,rows in sections:
 directory+=f'<h2>{title}</h2><dl class="apps">'
 for name,use,question,url in sorted(rows,key=lambda row:row[0].lower()):
  directory+=f'<dt><a href="{escape(url)}">{escape(name)}</a></dt><dd>{escape(use)}<br><strong>Ask</strong> “{escape(question)}”</dd>'
 directory+='</dl>'
guide('school-apps','Which app does your school or childcare centre use?',f'Find your app among {len(apps)} services below. Each link opens the provider’s own information. The question beside it is for your teacher or director.',"""
<p>Start with one real example. If a teacher puts a group photo in the app, can a grandparent linked to another child see it? If the answer is unclear, ask for a written update while you decide.</p>
<p><a href="/storypark-privacy/">Read our Storypark findings</a> · <a href="/app-security/">Check audit and AI claims</a> · <a href="/school-photo-consent/">Copy a photo request</a></p>
<p>Some of these products handle learning stories. Others handle administration, messages or consent. They aren’t interchangeable. Features vary by plan and service. Inclusion here doesn’t mean a product passed an audit or raised a concern.</p>
"""+directory+'<p>Directory compiled 19 December 2026. For any other app, ask who can see, save and forward an update, and what happens when your child leaves.</p>')

groups=[
 ('games','Games and chat',[
  ('who-is-playing',pages['who-is-playing']),
  ('parental-controls','How do I set up parental controls?'),
  ('roblox-parental-controls','Who can talk to my child on Roblox?'),
  ('minecraft-fortnite','Who can join Minecraft or Fortnite?'),
  ('in-game-purchases','How did we end up paying for gems?')]),
 ('concerns','Something’s gone wrong',[
  ('first-minute',pages['first-minute']),
  ('online-grooming','A player asked my child to keep a secret'),
  ('scary-videos','My child saw a frightening video'),
  ('online-coercion','Someone is threatening my child')]),
 ('media','Videos, photos and AI',[
  ('youtube-shorts','How do we stop at one video?'),
  ('video-prizes',pages['video-prizes']),
  ('make-together','What could we make after the video?'),
  ('sharing-kids-photos','Can I share the first day of school photo?'),
  ('ai-chatbots','My child thinks the chatbot is a friend'),
  ('social-media-age-restrictions','What does the under-16 ban cover?')]),
]
library=''
topics='<a href="#photo-title">School and childcare photos</a>'
for anchor,heading,links in groups:
 topics+=f'<a href="#{anchor}">{escape(heading)}</a>'
 library+=f'<div><h3 id="{anchor}">{escape(heading)}</h3>'
 for slug,label in links:
  assert slug in pages
  library+=f'<a href="/{slug}/">{escape(label)}</a>'
 library+='</div>'
(root/'index.html').write_text(version_assets(home.replace('{{header}}',header).replace('{{topics}}',topics).replace('{{library}}',library)+footer))
tool=(work/'B4/index.html').read_text()
tool=tool.replace('<title>',f'<link rel="canonical" href="{base}photo-request/">\n<meta name="description" content="Prepare a private message to a school about how to use photos of your child. No names or account needed.">\n<title>')
tool=tool.replace(' · Parent draft','').replace('Copy puts the message on your clipboard.', 'The starting choice is no photos. Both options decline video. Copy puts the message on your clipboard.')
tool=tool.replace('</main>','<p>Using Storypark? <a href="/storypark-privacy/#group-stories">See what to ask about group stories</a>.</p><p><a href="/school-photo-consent/">Back to school photo choices and removal requests</a></p></main>')
(root/'photo-request').mkdir(exist_ok=True)
(root/'photo-request/index.html').write_text(tool)
pages['photo-request']='Choose who sees school photos'
sitemap='<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">'+''.join(f'<url><loc>{base}{p}</loc></url>' for p in ['',*[s+'/' for s in pages]])+'</urlset>'
ElementTree.fromstring(sitemap)
(root/'sitemap.xml').write_text(sitemap+'\n')
