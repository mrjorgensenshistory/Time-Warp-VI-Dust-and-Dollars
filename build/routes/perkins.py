# -*- coding: utf-8 -*-
# Route D — Frances Perkins, Secretary of Labor (the room where it gets written)
# Sources: Perkins, "The Roots of Social Security" (speech, Oct 23, 1962; SSA / VCU Social Welfare History Project transcript);
# FDR statement on signing the Social Security Act, Aug 14, 1935; SSA history (Morgenthau testimony Feb 5, 1935; Helvering v. Davis,
# May 24, 1937, 7-2); DeWitt, "The Decision to Exclude Agricultural and Domestic Workers," Social Security Bulletin 70(4).
# Quoted lines (<q>/<em>) are her recorded words or FDR's. The exclusions are stated plainly as fact.

ROUTE = dict(
    id="perkins", name="Frances Perkins", short="PERKINS", color="#6FA3D8", music="titans.mp3",
    role="Secretary of Labor · the room where it gets written", years="1933–1941",
    portrait="card_perkins.jpg",
)

S = []
def add(**k): S.append(k)

add(id="p0", type="intro", year="NEW YORK · FEBRUARY 1933", title="FRANCES PERKINS", scene="office", photo="perkins_portrait.jpg",
    lines=["I am Frances Perkins. I am 52. I run the Department of Labor for the State of New York, for Governor Roosevelt.",
           "In 1911 I stood on a sidewalk and watched the Triangle Shirtwaist fire. 146 workers died because the doors were locked. I have spent 22 years on what I saw that day.",
           "Roosevelt is President-elect now. He has asked me to come to his house on 65th Street. I know what he is going to ask."],
    terms=[("CABINET", "the heads of the government departments, who advise the President")],
    buttons=[dict(text="Begin", target="p1")])

add(id="p1", type="decision", year="FEBRUARY 1933", title="THE LIST", scene="office", photo="perkins_desk.jpg",
    lines=["He asks me to be Secretary of Labor. No woman has ever sat in a Cabinet.",
           "I have a list in my pocket: unemployment insurance, old-age insurance, a minimum wage, an end to child labor, public works. I tell him I want <q>unemployment insurance, old-age insurance, and health insurance.</q>",
           "He asks: <q>Well, do you think it can be done?</q> I say: <q>I don't know.</q>",
           "He is waiting for an answer."],
    buttons=[dict(text="Take the job only if he backs the whole list.", target="p2", good=True,
                  log="Feb 1933 — I took the job on condition that he back the list."),
             dict(text="Take the job with no conditions. Argue later.", target="pg2"),
             dict(text="Refuse. Let a man take the blame for what is coming.", target="pg1")])

add(id="pg1", type="gameover", cut="chair", back="p1",
    lines=["I say no. The chair stays empty for a week, and then a man sits in it.",
           "The next woman in a Cabinet sits down in 1953."],
    fact="What really happened: Perkins accepted, with conditions. Roosevelt said: <q>All right, I will authorize you to try, and if you succeed, that's fine.</q> She served twelve years, longer than any Labor Secretary before or since.",
    buttons=[dict(text="Try Again (Back to Start)", target="BACK")])

add(id="pg2", type="gameover", cut="stamp", back="p1",
    lines=["I take the job and keep the list in my pocket.",
           "Every program I bring up for the next year is somebody else's idea first, and somebody else's to drop."],
    fact="What really happened: Perkins put the list on the table before she said yes. When she raised the constitutional problem, she asked him: <q>But what have we been elected for except to solve the constitutional problems?</q>",
    buttons=[dict(text="Try Again (Back to Start)", target="BACK")])

add(id="p2", type="story", year="MARCH 4, 1933", title="SWORN IN", scene="capitol", photo="cabinet_1933.jpg", tick="1933-perkins",
    lines=["March 4, 1933. I take the oath with the rest of the Cabinet. Thirteen million people are out of work. One in four.",
           "That morning on the Capitol steps the President said <q>the only thing we have to fear is fear itself.</q>",
           "I have a department, a list, and his word: <q>All right, I will authorize you to try, and if you succeed, that's fine.</q>"],
    log="March 4, 1933 — Sworn in. First woman in a Cabinet. One in four out of work.",
    buttons=[dict(text="Continue", target="p3")])

add(id="p3", type="story", year="MARCH 6, 1933", title="THE BANK HOLIDAY", scene="bank", photo="bank_closed_police_1933.jpg", sfx="bank", tick="1933-bank",
    lines=["Two days in office. The President closes every bank in the country so examiners can find the sound ones.",
           "Congress passes an emergency banking law in a single day. The sound banks reopen within the week. The lines outside them are to put money in.",
           "That is the first week. There are ninety-nine more days like it."],
    terms=[("THE HUNDRED DAYS", "the first stretch of Roosevelt's term, when Congress passed a new law almost every week")],
    log="March 1933 — Bank holiday. The Hundred Days began.",
    buttons=[dict(text="Continue", target="p4")])

add(id="p4", type="decision", year="SPRING 1933", title="FIRST THINGS", scene="office", photo="perkins_desk.jpg",
    lines=["Everyone wants something passed first. Relief checks. A jobs corps for young men in the forests. Public works. Codes for industry.",
           "I can push one thing hardest this spring."],
    buttons=[dict(text="Jobs first: the Civilian Conservation Corps and relief.", target="p5", good=True,
                  log="1933 — I pushed jobs and relief first: the CCC, then public works."),
             dict(text="The big insurance system first. Everything else can wait.", target="pg3")])

add(id="pg3", type="gameover", cut="stamp", back="p4",
    lines=["I hold out for the whole insurance system in the first hundred days.",
           "Congress passes everything else and goes home. My bill is still in a drawer."],
    fact="What really happened: Perkins helped set up the Civilian Conservation Corps in April 1933 and pushed relief and public works first. The insurance system took two more years.",
    buttons=[dict(text="Try Again (Back to Start)", target="BACK")])

add(id="p5", type="story", year="1933–1934", title="THE ALPHABET", scene="office", photo="castings_1941.jpg",
    lines=["The CCC puts a quarter of a million young men to work planting trees by summer.",
           "The NRA writes codes for industry. Public works pour concrete. Relief checks go out.",
           "None of it is permanent. A man who is 65 and broke in 1934 has nothing but his children, if he has children."],
    terms=[("CCC", "Civilian Conservation Corps: young men paid to plant trees and build parks and trails")],
    buttons=[dict(text="Continue", target="p6")])

add(id="p6", type="story", year="JUNE 1934", title="THE COMMITTEE", scene="office", photo="cabinet_room_1933.jpg", tick="1934-ces",
    lines=["June 29, 1934. The President creates the Committee on Economic Security and makes me its chair. Our job: design a system that catches people when they fall. Old age. Unemployment. Report due in January.",
           "Nothing like it has ever been tried in this country.",
           "The lawyers say the Supreme Court will strike down anything that looks like the federal government running insurance."],
    log="June 1934 — I chaired the Committee on Economic Security.",
    buttons=[dict(text="Continue", target="p7")])

add(id="p7", type="decision", year="1934", title="A CUP OF TEA", scene="office", photo="supreme_court_1935.jpg",
    lines=["A tea at the home of Justice Harlan Stone of the Supreme Court. I tell him my worry: the Court will kill it.",
           "He looks around, leans in, and says: <q>The taxing power, my dear, the taxing power. You can do anything under the taxing power.</q>",
           "Build it as a tax and a benefit, not as insurance. The lawyers want to build it on the commerce power instead."],
    terms=[("TAXING POWER", "the Constitution lets Congress collect taxes and spend the money")],
    buttons=[dict(text="Build it on the taxing power.", target="p8", good=True,
                  log="1934 — I built Social Security on the taxing power, on a Justice's hint over tea."),
             dict(text="Build it on the commerce power, like the NRA.", target="pg4")])

add(id="pg4", type="gameover", cut="gavel", back="p7",
    lines=["We build it on the power to regulate commerce.",
           "In May 1935 the Court strikes down the NRA on exactly that ground. Our bill is standing right next to it."],
    fact="What really happened: Perkins went back to her committee <q>firmly for the taxing power.</q> The Court upheld Social Security as a tax in 1937.",
    buttons=[dict(text="Try Again (Back to Start)", target="BACK")])

add(id="p8", type="decision", year="DECEMBER 1934", title="THE LOCKED DOOR", scene="office", photo="perkins_desk.jpg",
    lines=["The report is due within a week. The committee has argued for six months and agreed on nothing final.",
           "I invite them to my house after dinner."],
    buttons=[dict(text="Lock the door. Nobody leaves until we vote.", target="p9", good=True,
                  log="Dec 1934 — I locked the door until the committee voted, at 2 a.m."),
             dict(text="Ask the President for another month.", target="pg5")])

add(id="pg5", type="gameover", cut="clock", back="p8",
    lines=["I ask for a month. The President says of course.",
           "Congress convenes in January. My report does not."],
    fact="What really happened: <q>Well, we locked the door and we had a lot of talk.</q> They stayed until about 2 a.m. and voted, <q>having taken our solemn oath that this was the end.</q>",
    buttons=[dict(text="Try Again (Back to Start)", target="BACK")])

add(id="p9", type="story", year="JANUARY 1935", title="THE REPORT", scene="capitol", photo="capitol_snow_1939.jpg",
    lines=["January 1935. The report goes to Congress. Old-age insurance paid for by a tax on wages, half from the worker and half from the employer. Unemployment insurance run through the states. Aid for the blind and for children without a father's support.",
           "Health insurance is gone. The doctors' association would have killed the whole bill to stop it.",
           "The bill goes in. The fight starts."],
    buttons=[dict(text="Continue", target="p10")])

add(id="p10", type="decision", year="FEBRUARY 1935", title="WHO IS LEFT OUT", scene="capitol", photo="relief_checks_1935.jpg",
    lines=["The Secretary of the Treasury testifies that his department cannot collect a payroll tax from every farm and every household in the country. He asks Congress to leave out farm workers and domestic workers.",
           "Farm and household work is most of the work that Black and Mexican American people are allowed to get. Leave it out, and you leave most of them out.",
           "Southern senators control the committees. Without them there is no bill."],
    buttons=[dict(text="Fight the exclusions. Everyone or no one.", target="p11b", good=True,
                  log="1935 — I fought the exclusions and lost. The bill moved on without farm and household workers."),
             dict(text="Bank the win. Take the bill that can pass.", target="p11", good=True,
                  log="1935 — I took the bill that could pass. Farm and household workers were left out.")])

add(id="p11", type="story", year="SPRING 1935", title="THE BILL THAT CAN PASS", scene="capitol", photo="capitol_snow_1939.jpg",
    lines=["<em>We gave way on washing out universal insurance; that is, universal coverage.</em>",
           "The bill covers factory and office workers. It leaves out farm workers, household workers, and government workers. Millions of people who will pay nothing in and get nothing out.",
           "It passes the House 372 to 33 in April and the Senate 77 to 6 in June."],
    buttons=[dict(text="Continue", target="p12")])

add(id="p11b", type="story", year="SPRING 1935", title="I ARGUE", scene="capitol", photo="capitol_snow_1939.jpg",
    lines=["I argue it in the committee and in the hearing room. The Treasury says it cannot do it. The Southern chairmen say they will not.",
           "<em>We gave way on washing out universal insurance; that is, universal coverage.</em>",
           "The bill covers factory and office workers. It leaves out farm workers, household workers, and government workers. It passes the House 372 to 33 in April and the Senate 77 to 6 in June."],
    buttons=[dict(text="Continue", target="p12")])

add(id="p12", type="story", year="AUGUST 14, 1935", title="THE SIGNING", scene="office", photo="ss_signing_1935.jpg", sfx="pen", tick="1935-ssa",
    lines=["August 14, 1935. The Cabinet Room. I stand behind the President's chair while he signs.",
           "He says: <q>We can never insure one hundred percent of the population against one hundred percent of the hazards and vicissitudes of life, but we have tried to frame a law which will give some measure of protection to the average citizen.</q>",
           "It is a law now. The Court has not seen it yet."],
    terms=[("SOCIAL SECURITY", "pensions for the old and payments for the jobless, paid for by a tax on wages")],
    log="Aug 14, 1935 — The Social Security Act. I stood behind the President's chair.",
    buttons=[dict(text="Continue", target="p13")])

add(id="p13", type="story", year="MARCH 1936", title="A PHOTOGRAPH", scene="street", photo="migrant_mother_hi.jpg", tick="1936-camera",
    lines=["A photograph of a mother in a California pea camp runs in every paper in the country. The government rushes food to the camp.",
           "She is a farm worker. The law I stood behind does not cover her. I know that when I look at it."],
    buttons=[dict(text="Continue", target="p14")])

add(id="p14", type="decision", year="1936–1937", title="THE COURT", scene="court", photo="supreme_court_1935.jpg",
    lines=["In 1935 the Court killed the NRA. In 1936 it killed the farm program. Now it is hearing cases against Social Security.",
           "The President wants to add six new Justices to the Court. The country is furious.",
           "Reporters ask whether I will defend the law in public."],
    buttons=[dict(text="Defend it in public, in every speech.", target="p15", good=True,
                  log="1937 — I defended the law in public while the Court decided."),
             dict(text="Stay quiet. Let the lawyers talk.", target="p15b",
                  log="1937 — I stayed quiet and let the lawyers talk.", good=True)])

add(id="p15", type="story", year="MAY 24, 1937", title="UPHELD", scene="court", photo="supreme_court_1937.jpg", tick="1937-court",
    lines=["May 24, 1937. The Court upholds the old-age tax, 7 to 2. Justice Cardozo writes the opinion. Justice Stone votes aye.",
           "<em>We were safe.</em>",
           "The plan to pack the Court dies in the Senate that summer. The law does not need it."],
    log="May 24, 1937 — The Court upheld Social Security, 7 to 2.",
    buttons=[dict(text="Continue", target="p16")])

add(id="p15b", type="story", year="MAY 24, 1937", title="UPHELD", scene="court", photo="supreme_court_1937.jpg", tick="1937-court",
    lines=["I stay quiet. The lawyers argue. On May 24, 1937, the Court upholds the old-age tax, 7 to 2. Justice Cardozo writes the opinion. Justice Stone votes aye.",
           "<em>We were safe.</em>",
           "The plan to pack the Court dies in the Senate that summer. The law does not need it."],
    log="May 24, 1937 — The Court upheld Social Security, 7 to 2.",
    buttons=[dict(text="Continue", target="p16")])

add(id="p16", type="decision", year="JANUARY 1939", title="IMPEACHMENT", scene="capitol", photo="capitol_snow_1939.jpg",
    lines=["A congressman files a resolution to impeach me. The charge: I have not deported a West Coast union leader whom the Justice Department cannot prove is a Communist.",
           "It is the first impeachment resolution against a Cabinet member in sixty years. The newspapers enjoy it."],
    buttons=[dict(text="Go before the Judiciary Committee and answer every question.", target="p17", good=True,
                  log="1939 — I answered the impeachment charges in person. They were dropped."),
             dict(text="Resign and spare the President.", target="pg6")])

add(id="pg6", type="gameover", cut="chair", back="p16",
    lines=["I resign to spare the President the trouble.",
           "The committee was going to find nothing. Now it does not have to."],
    fact="What really happened: Perkins testified before the House Judiciary Committee in February 1939. The committee found no grounds, and the resolution died.",
    buttons=[dict(text="Try Again (Back to Start)", target="BACK")])

add(id="p17", type="story", year="1941", title="WAR ORDERS", scene="factory", photo="gm_defense_plant_1941.jpg", sfx="whistle", tick="1941-orders",
    lines=["1941. The war orders come. Factories hire everyone who was unemployed, and then everyone who was not.",
           "Unemployment, which was one in four when I took the oath, falls under one in ten.",
           "The emergency ends. The law stays. The first monthly checks went out in 1940, to people who never expected to see one."],
    log="1941 — War orders. Unemployment fell. The law stayed.",
    buttons=[dict(text="Continue", target="p18")])

add(id="p18", type="review", title="MY CHRONICLE", scene="office", photo="perkins_desk.jpg",
    buttons=[dict(text="What really happened →", target="p19")])

add(id="p19", type="end", title="WHAT REALLY HAPPENED", scene="office", photo="ss_signing_1935.jpg",
    lines=["Frances Perkins served as Secretary of Labor until 1945, longer than anyone before or since. She died in 1965.",
           "Social Security was extended to farm and household workers in 1950 and 1954, fifteen years after she lost that fight.",
           "She sat in the room where it was written. The room still said no to half of what she brought in."],
    buttons=[dict(text="CHOOSE ANOTHER LIFE", target="HOME")])

SLIDES = S
