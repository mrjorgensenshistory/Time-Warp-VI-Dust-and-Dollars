# -*- coding: utf-8 -*-
# Route C — Walter W. Waters, Bonus Expeditionary Force, 1932 (the veterans)
# Sources: Dickson & Allen, "Marching on History," Smithsonian (Feb 2003); National Park Service, "The 1932 Bonus Army";
# Hoover statements July 28 and July 29, 1932 (American Presidency Project / TeachingAmericanHistory); Waters & White, B.E.F. (1933);
# Wikipedia summary checked 2026-11-18 (votes: House 211-176 June 15; Senate 62-18 June 17; override 324-61 / 76-19 Jan 1936).
# Quoted lines (<q>) are recorded words. <!-- VERIFY --> Waters' pre-march cannery job and WWI unit are from secondary sources; kept general.
# <!-- VERIFY --> Waters' brief 1932 flirtation with Art J. Smith's "Khaki Shirts" is from Dickson & Allen; stated as brief and abandoned.

ROUTE = dict(
    id="waters", name="Walter Waters", short="WATERS", color="#B0A08C", music="price.mp3",
    role="Bonus Army, 1932 · the veterans", years="1932–1941",
    portrait="card_waters.jpg",
)

S = []
def add(**k): S.append(k)

add(id="w0", type="intro", year="PORTLAND, OREGON · 1932", title="WALTER W. WATERS", scene="street", photo="unemployed_street.jpg",
    lines=["I am Walter Waters. I was a sergeant in the Army in the World War. I came home to Oregon in 1919.",
           "I had a job at a cannery. I do not have it now. Nobody in this room has one.",
           "In 1924 Congress voted every one of us a bonus for our service. It pays out in 1945. The men here call it the Tombstone Bonus, because most of us will be dead by then."],
    terms=[("BONUS", "a payment Congress promised World War veterans, due in 1945")],
    buttons=[dict(text="Begin", target="w1")])

add(id="w1", type="decision", year="MARCH 15, 1932", title="THE MEETING", scene="street", photo="waters_omaha_1933.jpg", tick="1929-crash",
    lines=["A veterans' meeting in Portland. Three hundred men who have not worked in a year. A bill in Congress would pay the bonus now instead of in 1945. It is stuck in committee.",
           "Somebody says: what if we went to Washington and asked for it in person?",
           "The room goes quiet. Everyone is looking at the floor."],
    buttons=[dict(text="Stand up and say it: every man here should hop a freight to Washington.", target="w2", good=True,
                  log="March 1932 — I stood up and proposed the march to Washington."),
             dict(text="Stay sitting. It is three thousand miles.", target="wg1")])

add(id="wg1", type="gameover", cut="paper", back="w1",
    lines=["I stay sitting. The meeting ends. The men go home.",
           "Four years later I read in the paper that the bonus was paid. I read it on the couch."],
    fact="What really happened: on March 15, 1932, Waters stood up at the meeting and proposed the march. Nobody took him up on it that night. By May 11 he had about 250 men.",
    buttons=[dict(text="Try Again (Back to Start)", target="BACK")])

add(id="w2", type="story", year="MAY 11, 1932", title="THE FREIGHT YARDS", scene="train", photo="bonus_train.jpg", tick="1932-portland",
    lines=["May 11. About 250 of us march to the Union Pacific freight yards behind a banner: <q>Portland Bonus March—On to Washington.</q> We have thirty dollars between us.",
           "A train that just hauled cattle stops to take us on. It still smells like it. We ride east in the empty cars.",
           "We call ourselves the Bonus Expeditionary Force. The B.E.F. The men who went to France were the A.E.F. We think it is funny. We are not sure it is."],
    terms=[("B.E.F.", "Bonus Expeditionary Force: the veterans' name for their march")],
    log="May 1932 — 250 men, $30 between us, left Portland on a cattle train.",
    buttons=[dict(text="Continue", target="w3")])

add(id="w3", type="decision", year="MAY 21, 1932", title="EAST ST. LOUIS", scene="train", photo="bonus_train.jpg",
    lines=["At East St. Louis the Baltimore and Ohio railroad refuses to let us ride. Railroad police block the yard. Our train is gone and the next one will not stop.",
           "Three hundred hungry men. One railroad. The newspapers are watching."],
    buttons=[dict(text="Block the tracks. Soap the rails. Uncouple the cars. No fists.", target="w4", good=True,
                  log="May 1932 — At East St. Louis we blocked the trains without throwing a punch."),
             dict(text="Rush the railroad police and take a train.", target="wg2"),
             dict(text="Give up. Walk home.", target="wg1b")])

add(id="wg2", type="gameover", cut="brawl", back="w3",
    lines=["We rush the yard. The railroad police have clubs. We have hunger.",
           "By noon we are in the county jail and the newspapers have a new word for us: rioters."],
    fact="What really happened: the B.E.F. blocked the trains by soaping the rails and uncoupling cars. Nobody was hurt. The governor of Illinois sent National Guard trucks to carry them to the Indiana line just to be rid of them, and the country read about veterans who kept their discipline.",
    buttons=[dict(text="Try Again (Back to Start)", target="BACK")])

add(id="wg1b", type="gameover", cut="paper", back="w3",
    lines=["We walk home. It takes a month.",
           "Four years later I read in the paper that the bonus was paid. I read it on the couch."],
    fact="What really happened: the B.E.F. did not turn around at East St. Louis. The standoff there made the front pages and brought thousands more veterans toward Washington.",
    buttons=[dict(text="Try Again (Back to Start)", target="BACK")])

add(id="w4", type="story", year="MAY 29, 1932", title="WASHINGTON", scene="capitol", photo="bonus_march_1932.jpg",
    lines=["The Illinois National Guard trucks us to Indiana to get us out of their state. Other states do the same. Everyone wants us gone, so everyone moves us closer.",
           "We walk into Washington on May 29. The newspapers have made us famous. Veterans from every state are coming behind us.",
           "The police chief, Pelham Glassford, was a general in France. He meets us himself. He finds us a place to camp."],
    terms=[("HOOVERVILLE", "a shantytown of scrap shacks, named for the President people blamed")],
    log="May 29, 1932 — We reached Washington. Thousands followed.",
    buttons=[dict(text="Continue", target="w5")])

add(id="w5", type="decision", year="JUNE 1932", title="CAMP MARKS", scene="camp", photo="bonus_camp.jpg",
    lines=["Anacostia Flats, across the river from the Capitol. Mud, scrap lumber, tin, cardboard. Twenty thousand men, and families with them.",
           "I am the commander in chief of an army with no guns, no pay, and no food past Thursday.",
           "Some men want to drink. Some want to beg on the streets. Some want to talk revolution."],
    buttons=[dict(text="Set rules and enforce them: no panhandling, no liquor, no radical talk.", target="w6", good=True,
                  log="June 1932 — My rules for the camp: no panhandling, no liquor, no radical talk."),
             dict(text="Let the men blow off steam. They have earned it.", target="wg3")])

add(id="wg3", type="gameover", cut="brawl", back="w5",
    lines=["The camp blows off steam. The steam has fists in it.",
           "By Friday the newspapers call us a mob, and the food stops coming."],
    fact="What really happened: Waters ran the camp with Army discipline. His stated rules were <q>No panhandling, no liquor, no radical talk.</q> The camp had its own police, a newspaper, and a library. That discipline is why Washington tolerated it for two months.",
    buttons=[dict(text="Try Again (Back to Start)", target="BACK")])

add(id="w6", type="story", year="JUNE 15, 1932", title="THE HOUSE VOTES", scene="capitol", photo="bonus_capitol.jpg",
    lines=["The bill to pay the bonus now comes to the floor of the House. A congressman speaking for it drops dead of a heart attack at the podium.",
           "The next day, June 15, the House passes the bill, 211 to 176.",
           "The Senate votes in two days. Eight thousand of us wait on the Capitol steps."],
    terms=[("DISCIPLINE", "men following rules without being forced to")],
    log="June 15, 1932 — The House passed the bonus bill, 211 to 176.",
    buttons=[dict(text="Continue", target="w7")])

add(id="w7", type="decision", year="JUNE 17, 1932 · 9:30 P.M.", title="THE SENATE", scene="capitol", photo="bonus_picketers.jpg", tick="1932-senate",
    lines=["Senate aides call me inside. The Senate has killed the bill, 62 to 18.",
           "I walk back out onto the steps. Eight thousand men are looking at me. They have waited all day in the heat. Police have raised the Anacostia drawbridge so ten thousand more cannot cross.",
           "A reporter leans in and whispers something in my ear."],
    buttons=[dict(text="Shout to the men: Sing 'America.' Then march back to camp.", target="w8", good=True,
                  log="June 17, 1932 — The Senate killed the bill. We sang 'America' and went back to camp."),
             dict(text="Shout: We are going in. Take the Capitol.", target="wg4"),
             dict(text="Tell them it is over. Go home.", target="wg5")])

add(id="wg4", type="gameover", cut="mob", back="w7",
    lines=["Eight thousand men surge up the steps.",
           "The Capitol Police meet them at the doors. Tomorrow's headline writes itself, and it is not about the bonus."],
    fact="What really happened: Waters shouted <q>Sing 'America.'</q> The veterans sang, then walked back to camp. Not a window was broken. The discipline that night is why the eviction in July shocked the country.",
    buttons=[dict(text="Try Again (Back to Start)", target="BACK")])

add(id="wg5", type="gameover", cut="paper", back="w7",
    lines=["I tell them it is over. Most of them go home.",
           "In January 1936 Congress pays the bonus over the President's veto. I read about it. On the couch."],
    fact="What really happened: Waters declared that the men would <q>stay here until 1945 if necessary to get our bonus.</q> More than 20,000 stayed through July.",
    buttons=[dict(text="Try Again (Back to Start)", target="BACK")])

add(id="w8", type="decision", year="JULY 1932", title="THE LONG HOT WAIT", scene="camp", photo="waters_drill_1932.jpg",
    lines=["I tell the papers we will <q>stay here until 1945 if necessary to get our bonus.</q> More than twenty thousand stay.",
           "July is a furnace. Food runs low. Chief Glassford pays for some of it out of his own pocket.",
           "Congress votes money for train fare home, then goes home itself on July 16. About five thousand men take the fare. The government is waiting to see what the rest of us do."],
    buttons=[dict(text="Stay. Keep the camp fed and in order, and keep asking.", target="w9", good=True,
                  log="July 1932 — We stayed. Food ran low. We kept order."),
             dict(text="Take the train fare. Go back to Portland.", target="wg8")])

add(id="wg8", type="gameover", cut="paper", back="w8",
    lines=["I take the fare. The train is comfortable. Nobody soaps the rails.",
           "In January 1936 I read in the paper that the bonus was paid. On the couch."],
    fact="What really happened: Waters and more than 20,000 veterans stayed after Congress adjourned. Twelve days later the Army cleared them out.",
    buttons=[dict(text="Try Again (Back to Start)", target="BACK")])

add(id="w9", type="decision", year="JULY 28, 1932 · NOON", title="THE EVICTION", scene="street", photo="bonus_evict.jpg",
    lines=["The government orders the police to clear veterans out of empty buildings on Pennsylvania Avenue, blocks from the White House.",
           "Bricks fly. A policeman draws his gun and fires into the crowd. Two veterans, William Hushka and Eric Carlson, are shot. Both will die.",
           "The District commissioners tell the President they cannot keep order. The President calls in the Army."],
    buttons=[dict(text="Order the men to fall back to Anacostia. No fighting the Army.", target="w10", good=True,
                  log="July 28, 1932 — I ordered the men back to camp. No fighting soldiers."),
             dict(text="Hold the buildings. Fight for them.", target="wg6")])

add(id="wg6", type="gameover", cut="brawl", back="w9",
    lines=["We hold the buildings against the United States Army.",
           "I was a sergeant. I know exactly how this goes. It goes that way."],
    fact="What really happened: Waters did not order resistance. The veterans fell back. The Army advanced anyway.",
    buttons=[dict(text="Try Again (Back to Start)", target="BACK")])

add(id="w10", type="story", year="JULY 28, 1932 · 4:45 P.M.", title="THE ARMY", scene="street", photo="bonus_evict.jpg",
    lines=["Infantry with fixed bayonets. Cavalry with drawn sabers. Tanks. Tear gas. General Douglas MacArthur commands in person. Major George Patton leads the horses. Major Dwight Eisenhower is on MacArthur's staff.",
           "They are United States soldiers. We are United States veterans. They clear Pennsylvania Avenue block by block.",
           "Men who marched to France in 1918 run from men in the same uniform."],
    log="July 28, 1932 — Cavalry, tanks, tear gas. The Army cleared the city.",
    buttons=[dict(text="Continue", target="w11")])

add(id="w11", type="story", year="JULY 28, 1932 · 9 P.M.", title="ANACOSTIA BURNS", scene="fire", photo="bonus_fire.jpg", tick="1932-anacostia",
    lines=["The President sends word twice that the Army is not to cross the bridge into Anacostia tonight. MacArthur crosses anyway.",
           "The camp is cleared with tear gas. Then it burns. Shacks, tents, the library, the newspaper. Who lit it is never settled.",
           "The next day the President announces that <q>a challenge to the authority of the United States Government has been met, swiftly and firmly.</q>",
           "The men scatter. They have nowhere to go, which is why they came."],
    log="July 28, 1932 — Anacostia burned.",
    buttons=[dict(text="Continue", target="w12")])

add(id="w12", type="decision", year="AUGUST 1932", title="WHAT NOW", scene="dark", photo="bonus_fire.jpg",
    lines=["I am 34 years old, famous, and unemployed. Reporters want to know what the B.E.F. does next.",
           "A man named Art Smith wants me to front his <q>Khaki Shirts,</q> a uniformed movement with him in charge of everything.",
           "A publisher wants me to write the whole story down."],
    buttons=[dict(text="Write the book. Keep the B.E.F. about veterans and the bonus, nothing else.", target="w13", good=True,
                  log="1932 — I wrote the whole story down and kept it about the bonus."),
             dict(text="Put on the khaki shirt.", target="wg7")])

add(id="wg7", type="gameover", cut="shirt", back="w12",
    lines=["I put on the shirt. It fits for a week.",
           "It shrinks in the wash. So does the movement."],
    fact="What really happened: Waters dealt briefly with the Khaki Shirts in the summer of 1932 and then walked away from it. His book, <em>B.E.F.: The Whole Story of the Bonus Army</em>, came out in 1933.",
    buttons=[dict(text="Try Again (Back to Start)", target="BACK")])

add(id="w13", type="story", year="MARCH–MAY 1933", title="A NEW PRESIDENT", scene="bank", photo="cabinet_room_1933.jpg", sfx="bank", tick="1933-bank",
    lines=["Roosevelt beats Hoover in November. The pictures of burning shacks are part of why.",
           "In March the new President closes every bank in the country for a week. I have no bonus to deposit anyway.",
           "In May a second bonus march comes to Washington. The new President sends coffee, Army tents, and his wife. She walks through the camp and leads the men in a song.",
           "One veteran says it for all of us: <q>Hoover sent the Army. Roosevelt sent his wife.</q>"],
    log="March 1933 — New President. Banks closed. Still no bonus.",
    buttons=[dict(text="Continue", target="w14")])

add(id="w14", type="story", year="AUGUST 1935", title="A LAW FOR THE OLD", scene="radio", photo="radio_family_1939.jpg", sfx="pen", tick="1935-ssa",
    lines=["August 1935. The President signs the Social Security Act: pensions for the old, checks for the jobless.",
           "It is not the bonus. Our fight is a different bill. But it is the first time the government has promised to catch anybody."],
    buttons=[dict(text="Continue", target="w15")])

add(id="w15", type="story", year="JANUARY 1936", title="THE BONUS", scene="capitol", photo="capitol_snow_1939.jpg", tick="1936-bonus",
    lines=["January 1936. Congress passes the bonus bill again. Roosevelt vetoes it. Congress overrides him, 324 to 61 in the House and 76 to 19 in the Senate.",
           "The bonus pays out that summer. Nine years early. Four years after the fires.",
           "Nobody announces that a challenge has been met."],
    log="Jan 1936 — Congress paid the bonus over the veto. Nine years early.",
    buttons=[dict(text="Continue", target="w16")])

add(id="w16", type="story", year="MARCH 1936", title="A PHOTOGRAPH", scene="street", photo="migrant_mother_hi.jpg", tick="1936-camera",
    lines=["That spring a picture of a mother in a California pea camp runs in every paper. People send food. Nobody sends soldiers.",
           "The camps on the West Coast look like Anacostia with better weather."],
    buttons=[dict(text="Continue", target="w17")])

add(id="w17", type="story", year="1941", title="WAR ORDERS", scene="factory", photo="gm_defense_plant_1941.jpg", sfx="whistle", tick="1941-orders",
    lines=["1941. The war orders come. The shipyards and the plants hire anyone who can hold a torch, veterans first.",
           "The men who slept in the Anacostia mud are building the ships for the next war.",
           "Nobody in Washington wants another Anacostia."],
    log="1941 — The shipyards hired every veteran who could hold a torch.",
    buttons=[dict(text="Continue", target="w18")])

add(id="w18", type="review", title="MY CHRONICLE", scene="camp", photo="bonus_camp_wide.jpg",
    buttons=[dict(text="What really happened →", target="w19")])

add(id="w19", type="end", title="WHAT REALLY HAPPENED", scene="camp", photo="waters_speaker_1932.jpg",
    lines=["Walter Waters published <em>B.E.F.: The Whole Story of the Bonus Army</em> in 1933 and then faded out of public life.",
           "The bonus was paid in 1936. In 1944, before the next war's soldiers came home, Congress passed the G.I. Bill: college, home loans, job help. Nobody wanted another Bonus Army.",
           "The pictures of the Army clearing out veterans in July 1932 followed Herbert Hoover into the election that November."],
    buttons=[dict(text="CHOOSE ANOTHER LIFE", target="HOME")])

SLIDES = S
