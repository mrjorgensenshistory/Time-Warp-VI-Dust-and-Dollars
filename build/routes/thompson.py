# -*- coding: utf-8 -*-
# Route B — Florence Owens Thompson, California crop camps (the migrant labor system)
# Sources: Modesto Bee, 1978 (Emmett Corrigan); Lange, Popular Photography, June 1960; Library of Congress FSA captions;
# New Times (2002) and CNN (2008) interviews with her children; Wikipedia summary checked 2026-11-18.
# All quoted lines (<q>) are her recorded words or her children's. Narration never calls her an "Okie"; other people in the story do.
# <!-- VERIFY --> Her later jobs (hospital / restaurant work) are from secondary sources; the slide keeps it to "whatever pays."

ROUTE = dict(
    id="thompson", name="Florence Owens Thompson", short="THOMPSON", color="#8FB3A9", music="price.mp3",
    role="California crop camps · the migrant labor system", years="1931–1941 (and 1978)",
    portrait="card_thompson.jpg",
)

S = []
def add(**k): S.append(k)

add(id="t0", type="intro", year="CALIFORNIA · 1931", title="FLORENCE OWENS THOMPSON", scene="tent", photo="nipomo_tent3_1936.jpg",
    lines=["I am Florence Owens. I was born Florence Leona Christie in 1903, in Indian Territory, before it was Oklahoma. I am Cherokee.",
           "I married Cleo Owens at 17. We came to California in the 1920s, years before any dust blew. We follow the crops: peaches, cotton, peas.",
           "Cleo has been coughing since winter. The doctor says tuberculosis.",
           "I have five children. The sixth is coming."],
    terms=[("TUBERCULOSIS", "a lung disease; in 1931 there was no cure")],
    buttons=[dict(text="Begin", target="t1")])

add(id="t1", type="story", year="1931", title="CLEO", scene="tent", photo="peapicker_home_1936.jpg", tick="1931-cleo",
    lines=["Cleo dies in 1931. The tuberculosis takes him.",
           "I have six children now. The baby will not remember him.",
           "There is no widow's pension for a field worker. There is the field, and whatever it pays today."],
    log="1931 — Cleo died. Six children. No money.",
    buttons=[dict(text="Continue", target="t2")])

add(id="t2", type="decision", year="1931", title="SIX CHILDREN", scene="tent", photo="nipomo_family_1936.jpg",
    lines=["My people in Oklahoma write: send the children to us, come home, there is nothing for you out there.",
           "Here there is work, when there is work. Cotton in the fall. Peas in the winter. Peaches in the summer. Long days for pennies a pound.",
           "The children are the only thing I own."],
    buttons=[dict(text="Keep the children together. Follow the crops.", target="t3", good=True,
                  log="1931 — I kept all six children with me and followed the crops."),
             dict(text="Send the children to relatives. Work alone and send money.", target="tg1")])

add(id="tg1", type="gameover", cut="suitcases", back="t2",
    lines=["Seven suitcases. Seven addresses. The children do not agree with the plan.",
           "By Tuesday they have found their way back to the car."],
    fact="What really happened: Florence kept her children together and worked the fields with the older ones beside her. In 1936 a government photographer would write on the back of a picture: <q>Mother of seven children.</q>",
    buttons=[dict(text="Try Again (Back to Start)", target="BACK")])

add(id="t3", type="story", year="1932–1933", title="THE CIRCUIT", scene="field", photo="lettuce_salinas_1936.jpg",
    lines=["We live out of a car and a tent. The Imperial Valley for beets. Watsonville for lettuce. The San Joaquin for cotton. Nipomo for peas.",
           "Pea pickers are paid by the hamper. On a good day I pick enough to buy the day's food. On a wet day nobody picks and nobody eats.",
           "The older boys pick beside me. The little ones wait in the tent."],
    terms=[("MIGRANT WORKER", "someone who moves from farm to farm as each crop comes ripe")],
    log="1932 — Pea camps, cotton, peaches. Pennies a pound.",
    buttons=[dict(text="Continue", target="t4")])

add(id="t4", type="story", year="MARCH 1933", title="THE BANK HOLIDAY", scene="bank", photo="bank_closed_police_1933.jpg", sfx="bank", tick="1933-bank",
    lines=["The radio in the camp store says the President has closed every bank in the country.",
           "Men in suits in town stand in line outside locked doors.",
           "It changes nothing for me. I have never had a bank. I have a coffee can.",
           "The new President promises help for people out of work. The help, when it comes, goes to the towns first."],
    log="March 1933 — The banks closed. I had no bank.",
    buttons=[dict(text="Continue", target="t5")])

add(id="t5", type="decision", year="1934", title="THE WORD", scene="roadside", photo="gas_station_1937.jpg",
    lines=["A gas station outside Bakersfield. The man at the pump looks at the car, the mattress, the children.",
           "<q>Okies,</q> he says to the other man, not to me. <q>More Okies.</q>",
           "I have lived in California for eight years. I am Cherokee. I was born before Oklahoma was a state."],
    buttons=[dict(text="Say nothing. Pay for the gas. Drive.", target="t6", good=True,
                  log="1934 — A man called us Okies. I paid for the gas and drove."),
             dict(text="Tell him: I have been in California longer than that sign has.", target="t6b", good=True,
                  log="1934 — A man called us Okies. I told him how long I had been here.")])

add(id="t6", type="story", year="1934", title="DRIVE", scene="roadside", photo="highway99_1939.jpg",
    lines=["I pay. I drive. The children heard it.",
           "The word follows the car. It follows every car with a mattress on top, whether it came from Oklahoma or Texas or three counties over.",
           "The word means poor. It means you do not belong. It is wrong about me and right about what it costs."],
    buttons=[dict(text="Continue", target="t7")])

add(id="t6b", type="story", year="1934", title="EIGHT YEARS", scene="roadside", photo="kansas_family_car_1939.jpg",
    lines=["I tell him. He shrugs. He has already stopped seeing me.",
           "The word follows the car anyway. It follows every car with a mattress on top, whether it came from Oklahoma or Texas or three counties over.",
           "The word means poor. It means you do not belong. It is wrong about me and right about what it costs."],
    buttons=[dict(text="Continue", target="t7")])

add(id="t7", type="story", year="AUGUST 1935", title="PENSIONS FOR SOME", scene="radio", photo="radio_pietown_1940.jpg", sfx="pen", tick="1935-ssa",
    lines=["August 1935. On a radio in a camp, the President signs the Social Security Act. Old-age pensions. Unemployment checks.",
           "The man reading the paper says farm workers are not in it. Neither are women who clean houses. Neither are we.",
           "I am 31. I will not be old for a long time. I will be a farm worker tomorrow."],
    log="Aug 1935 — Social Security. Farm workers left out.",
    buttons=[dict(text="Continue", target="t8")])

add(id="t8", type="decision", year="MARCH 6, 1936", title="THE TIMING CHAIN", scene="roadside", photo="stalled_lordsburg_1937.jpg",
    lines=["We are driving north toward Watsonville. The beets in the Imperial Valley are done. Lettuce is next, if we get there.",
           "On the highway near Nipomo the timing chain snaps. The engine goes silent. We coast off the road into a pea pickers' camp.",
           "The pea crop here froze. More than two thousand people are camped and waiting for work that is not coming.",
           "Jim and the two older boys walk to town for a part. Money for the part is money for food."],
    buttons=[dict(text="Pitch the tent. Wait for the boys and the part.", target="t9", good=True,
                  log="March 1936 — The timing chain broke at Nipomo. We waited for the part."),
             dict(text="Push on to Watsonville anyway. Lettuce will not wait.", target="tg2"),
             dict(text="Sell the tires for food while we wait.", target="tg3")])

add(id="tg2", type="gameover", cut="radiator", back="t8",
    lines=["We push the car to the highway. The engine will not turn over, because the engine is not connected to anything.",
           "We are back in the pea camp by dark, with a sunburn."],
    fact="What really happened: the family stayed in the Nipomo camp while Jim Hill and the boys went into town for the part. That is where the photographer found them.",
    buttons=[dict(text="Try Again (Back to Start)", target="BACK")])

add(id="tg3", type="gameover", cut="notires", back="t8",
    lines=["I look for the tires to sell.",
           "The car is sitting on the rims. There is nothing to sell."],
    fact="What really happened: the photographer later wrote that Florence <q>had just sold the tires from her car to buy food.</q> Her son Troy said: <q>There's no way we sold our tires, because we didn't have any to sell.</q> Even the famous story got her wrong.",
    buttons=[dict(text="Try Again (Back to Start)", target="BACK")])

add(id="t9", type="decision", year="MARCH 6, 1936", title="THE WOMAN WITH THE CAMERA", scene="tent", photo="nipomo_tent2_1936.jpg", sfx="camera", tick="1936-camera",
    lines=["A car pulls in off the highway. A woman gets out with a large camera. She works for the government. She walks straight to our tent.",
           "She asks my age. She does not ask my name. She does not ask where I am from.",
           "She says the pictures might help. She says she will not sell them. She says she will send me a copy.",
           "The children are watching to see what I do."],
    buttons=[dict(text="Let her take the pictures.", target="t10", good=True,
                  log="March 1936 — I let the woman take the pictures."),
             dict(text="Turn away. Tell her no.", target="t10b", good=True,
                  log="March 1936 — I told the woman no. She waited, and took the pictures anyway.")])

add(id="t10", type="story", year="TEN MINUTES", title="SEVEN PICTURES", scene="tent", photo="migrant_mother_hi.jpg",
    lines=["She takes seven pictures in about ten minutes, moving closer each time.",
           "For the last one two of the children turn their faces into my shoulders and the baby sleeps in my lap. I am looking at nothing. I am thinking about the part for the car.",
           "She gets back in her car and drives north. I never see her again."],
    buttons=[dict(text="Continue", target="t11")])

add(id="t10b", type="story", year="TEN MINUTES", title="SEVEN PICTURES", scene="tent", photo="migrant_mother_1936.jpg",
    lines=["I turn my face. She lowers the camera and waits. She does not leave.",
           "There is nothing in this tent worth hiding and nothing left to protect. After a minute I let my hand drop. She takes seven pictures in about ten minutes.",
           "For the last one two of the children turn their faces into my shoulders and the baby sleeps in my lap. She drives north. I never see her again."],
    buttons=[dict(text="Continue", target="t11")])

add(id="t11", type="story", year="MARCH 1936", title="THE NEWSPAPER", scene="street", photo="unemployed_street.jpg",
    lines=["Days later the <em>San Francisco News</em> prints the pictures. The government rushes 20,000 pounds of food to the Nipomo camp.",
           "We are not there. The part came. We left for Watsonville before the food arrived.",
           "Nobody at the paper and nobody in the government knows my name. The caption says <q>Migrant Mother.</q>"],
    log="March 1936 — My face in the San Francisco paper. We had already moved on.",
    buttons=[dict(text="Continue", target="t12")])

add(id="t12", type="decision", year="1936", title="THAT'S YOU", scene="field", photo="salinas_1939.jpg",
    lines=["A man in the next row of a lettuce field unfolds a newspaper. He holds up the picture. <q>That's you.</q>",
           "It is. It is also everywhere now. Magazines. Posters. The face of the Depression, they call it. The face of the Okies, they call it.",
           "Nobody has sent me a copy. Nobody has sent me anything."],
    buttons=[dict(text="Say nothing. Keep picking.", target="t13", good=True,
                  log="1936 — A man showed me the picture. I kept picking."),
             dict(text="Tell him yes, that is me, and I never got a penny.", target="t13", good=True,
                  log="1936 — I told him yes, that was me. Not a penny.")])

add(id="t13", type="decision", year="1937–1940", title="THE FACE", scene="street", photo="relief_checks_1935.jpg",
    lines=["The picture is in every paper and on every wall that wants to say poor. I am picking cotton.",
           "The woman with the camera becomes famous. The picture wins prizes. People call it the most famous photograph of the Depression.",
           "I never earn a cent from it. Nobody asks my permission. Nobody asks my name.",
           "The older children are nearly grown. They could hold steady jobs in a town, if we stopped moving."],
    buttons=[dict(text="Settle the family near Modesto. Work whatever pays in one place.", target="t13b", good=True,
                  log="1937–40 — My face everywhere. Not a cent. We settled near Modesto."),
             dict(text="Keep following the crops. It is the work I know.", target="t13c",
                  log="1937–40 — My face everywhere. Not a cent. We kept following the crops.", good=True)])

add(id="t13b", type="story", year="1940", title="MODESTO", scene="street", photo="walking_family_99_1939.jpg",
    lines=["We settle near Modesto, in the San Joaquin Valley. I take whatever pays: fields in season, kitchens and bars out of season.",
           "The children go to one school instead of six.",
           "The picture is still on the walls. I am still not in it."],
    buttons=[dict(text="Continue", target="t14")])

add(id="t13c", type="story", year="1940", title="STILL MOVING", scene="roadside", photo="toward_la_1937.jpg",
    lines=["We keep moving with the crops. The children change schools with the seasons.",
           "By 1940 the older ones are finding steadier work in the valley towns, and the car keeps coming back to Modesto.",
           "The picture is still on the walls. I am still not in it."],
    buttons=[dict(text="Continue", target="t14")])

add(id="t14", type="story", year="1941", title="WAR ORDERS", scene="factory", photo="shipyard_1943.jpg", sfx="whistle", tick="1941-orders",
    lines=["1941. The war orders come. The shipyards at Richmond and the canneries hire anyone who can stand up.",
           "The camps empty out. The men they called Okies are welders now.",
           "For the first time there is more work than people."],
    log="1941 — War work. The camps emptied out.",
    buttons=[dict(text="Continue", target="t15")])

add(id="t15", type="decision", year="1978", title="THE REPORTER", scene="trailer", photo="trailer_camp_1941.jpg",
    lines=["Forty-two years later. Space 24, Modesto Mobile Village. I am 75.",
           "A reporter from the <em>Modesto Bee</em> is at my door. He has the photograph. He says he has been told it is me.",
           "Nobody has asked in forty-two years."],
    buttons=[dict(text="Let him in. Tell him what it was like.", target="t16", good=True,
                  log="1978 — I told the reporter the truth."),
             dict(text="Shut the door.", target="t16b",
                  log="1978 — I shut the door on the reporter. He came back.", good=True)])

add(id="t16", type="story", year="1978", title="WHAT I TELL HIM", scene="trailer", photo="trailer_camp_1941.jpg",
    lines=["<q>I wish she hadn't taken my picture. I can't get a penny out of it.</q>",
           "<q>She didn't ask my name. She said she wouldn't sell the pictures. She said she'd send me a copy. She never did.</q>",
           "The story goes out on the wire. For the first time the face has a name on it. Mine."],
    buttons=[dict(text="Continue", target="t17")])

add(id="t16b", type="story", year="1978", title="HE COMES BACK", scene="trailer", photo="migrant_mother_hi.jpg",
    lines=["He comes back the next day with the photograph in a frame. I let him in.",
           "<q>I wish she hadn't taken my picture. I can't get a penny out of it.</q>",
           "<q>She didn't ask my name. She said she wouldn't sell the pictures. She said she'd send me a copy. She never did.</q>",
           "The story goes out on the wire. For the first time the face has a name on it. Mine."],
    buttons=[dict(text="Continue", target="t17")])

add(id="t17", type="review", title="MY CHRONICLE", scene="tent", photo="nipomo_tent3_1936.jpg",
    buttons=[dict(text="What really happened →", target="t18")])

add(id="t18", type="end", title="WHAT REALLY HAPPENED", scene="tent", photo="migrant_mother_1936.jpg",
    lines=["Florence Owens Thompson died on September 16, 1983, in Scotts Valley, California. She was 80.",
           "When she got sick, her family asked the public for help with the medical bills. Letters and donations came from all over the country, from people who had grown up with her face on their wall.",
           "Her son Troy said: <q>For Mama and us, the photo had always been a bit of a curse. After all those letters came in, I think it gave us a sense of pride.</q>",
           "She was a working mother in California for more than fifty years. She was not a Dust Bowl refugee. She was photographed for ten minutes, and that is the part the country kept."],
    buttons=[dict(text="CHOOSE ANOTHER LIFE", target="HOME")])

SLIDES = S
