# -*- coding: utf-8 -*-
# Route A — Caroline Henderson, Eva, Oklahoma panhandle (the ones who stayed)
# Sources: Henderson, "Letters from the Dust Bowl," The Atlantic Monthly, May 1936 (letters of June 30, 1935 and Jan 19, 1936);
# Henderson letters to Rose Alden (Mount Holyoke commons); Oklahoma Historical Society; Turner, ed., Letters from the Dust Bowl (OU Press 2001).
# Quoted lines (<em>/<q>) are her own words from those letters. <!-- VERIFY --> marks anything not confirmed against a primary source.

ROUTE = dict(
    id="henderson", name="Caroline Henderson", short="HENDERSON", color="#D9A441", music="price.mp3",
    role="Eva, Oklahoma panhandle · the ones who stayed", years="1931–1941",
    portrait="card_henderson.jpg",
)

S = []
def add(**k): S.append(k)

add(id="h0", type="intro", year="EVA, OKLAHOMA · 1931", title="CAROLINE HENDERSON", scene="plains", photo="farmhouse_cimarron_1936.jpg",
    lines=["I am Caroline Henderson. I am 54 years old. I came to the Oklahoma panhandle in 1907 with a college degree and a homestead claim.",
           "Will and I have farmed this land for 24 years. We have a daughter, Eleanor, and 640 acres of wheat ground.",
           "This year the wheat crop is the biggest we have ever grown. It is also worth the least. The price is below what it costs to grow it.",
           "The sky has been dry for months."],
    terms=[("HOMESTEAD", "land the government gave to a family that lived on it and farmed it")],
    buttons=[dict(text="Begin", target="h1")])

add(id="h1", type="story", year="1920s → 1931", title="THE GREAT PLOW-UP", scene="wheat", photo="combine_1936.jpg", tick="1929-crash",
    lines=["Ten years ago wheat sold for two dollars a bushel. Tractors came. Everyone plowed. Grass that had held this soil for a thousand years went under the blade.",
           "Then the stock market broke in October 1929. Money dried up. The price of wheat fell, and fell.",
           "Now there is more wheat than anyone can buy, and more bare dirt than anyone can hold down."],
    terms=[("OVERPRODUCTION", "growing more than people can buy, so the price falls")],
    log="1931 — The biggest wheat crop we ever grew sold for less than it cost.",
    buttons=[dict(text="Continue", target="h2")])

add(id="h2", type="story", year="JANUARY 1932", title="THE FIRST BLACK BLIZZARD", scene="blizzard", photo="dust_damage_1936.jpg", sfx="wind", tick="1932-dust",
    lines=["January 1932. The sky turns brown in the middle of the afternoon. Then black.",
           "The wind lifts the loose fields and throws them at the house. Dust comes through the window frames, under the door, into the flour bin.",
           "I light the lamp at two o'clock. I can see Will at the barn only by the lantern he carries."],
    terms=[("BLACK BLIZZARD", "a dust storm so thick it turns day into night")],
    log="Jan 1932 — The first black blizzard. Dust in the flour.",
    buttons=[dict(text="Continue", target="h3")])

add(id="h3", type="decision", year="SUMMER 1932", title="PLANT, OR LET IT LIE?", scene="plains", photo="plow_broke_plains_1936.jpg", tick="1932-anacostia",
    lines=["It is time to plant winter wheat. Seed costs money we barely have. Last year's crop paid almost nothing.",
           "On the radio, veterans camped in Washington have been driven out by soldiers. Their shacks are burning. It feels very far away and very close.",
           "A bare field blows. A planted field might hold, if it rains. If."],
    buttons=[dict(text="Plant the wheat again. Seed in the ground is the only thing that holds the soil.", target="h4", good=True,
                  log="Fall 1932 — I planted again. It was the only thing that held the dirt."),
             dict(text="Let the fields lie. Save the seed money and wait for rain.", target="h4b", good=True,
                  log="Fall 1932 — We let the fields lie and saved the seed money."),
             dict(text="Plow up the last pasture too. If wheat is cheap, grow more of it.", target="hg1")])

add(id="hg1", type="gameover", cut="ledger", back="h3",
    lines=["I plow the last of the grass. Now there is nothing on this section that was not planted by a person.",
           "The wind does not care what I planted."],
    fact="What really happened: the Hendersons kept their grass and planted the fields they already had. The farmers who plowed everything had the most soil to lose when the storms came.",
    buttons=[dict(text="Try Again (Back to Start)", target="BACK")])

add(id="h4", type="story", year="FALL 1932", title="SEED IN THE GROUND", scene="plains", photo="combine_wallawalla_1941.jpg", tick="1932-election",
    lines=["The wheat comes up thin and green in October. I walk the rows and count the stalks like money.",
           "In November the country elects Franklin Roosevelt. He promises a new deal for the forgotten man. I do not know what that means for a wheat field."],
    buttons=[dict(text="Continue", target="h5")])

add(id="h4b", type="story", year="FALL 1932", title="BARE GROUND", scene="plains", photo="abandoned_farm_1936.jpg", tick="1932-election",
    lines=["The fields lie open. Every wind takes a little more of them.",
           "In November the country elects Franklin Roosevelt. He promises a new deal for the forgotten man. I do not know what that means for a wheat field."],
    buttons=[dict(text="Continue", target="h5")])

add(id="h5", type="story", year="MARCH 1933", title="THE BANKS CLOSE", scene="bank", photo="bank_closed_police_1933.jpg", sfx="bank", tick="1933-bank",
    lines=["March 6, 1933. Two days after he takes the oath, the new President closes every bank in the United States.",
           "The bank in town locks its door. Nobody can take money out. Nobody can put money in.",
           "We have very little in there anyway. The people who do are the ones who look sick.",
           "A week later the banks the examiners trust open again."],
    terms=[("BANK HOLIDAY", "the government closed the banks so inspectors could find the sound ones")],
    log="March 1933 — Every bank in the country closed for a week.",
    buttons=[dict(text="Continue", target="h6")])

add(id="h6", type="decision", year="MAY 1933", title="THE GOVERNMENT CHECK", scene="kitchen", photo="kitchen_warner_ok_1939.jpg", tick="1933-aaa",
    lines=["A man from the new Agricultural Adjustment Administration sits at my kitchen table. If we agree to plant less wheat, the government will pay us for the acres we leave out.",
           "Will reads the contract twice. We have never taken a check for not working.",
           "The neighbors are signing."],
    buttons=[dict(text="Sign the allotment contract and take the check.", target="h7", good=True,
                  log="May 1933 — We signed the wheat contract and took the government check."),
             dict(text="Refuse. We have never taken a check we did not earn.", target="hg2")])

add(id="hg2", type="gameover", cut="pride", back="h6",
    lines=["I tear up the contract. Pride is a fine thing. It does not buy flour.",
           "The neighbor's check comes in July. Ours does not, because there is no ours."],
    fact="What really happened: the Hendersons signed. In January 1936 Caroline wrote that the farm program was <q>in reality the only thing that has saved the country side here from complete abandonment and the small towns from ruin.</q>",
    buttons=[dict(text="Try Again (Back to Start)", target="BACK")])

add(id="h7", type="decision", year="1934", title="THE CATTLE", scene="plains", photo="cattle_signup_kansas_1934.jpg",
    lines=["1934 is drier than 1933. The pasture is dirt. The cattle stand with their heads down and their ribs showing.",
           "The government offers to buy drought cattle. The healthy ones go to be canned for relief. The ones too far gone are shot where they stand.",
           "The check is small. It is more than a dead cow is worth."],
    terms=[("RELIEF", "government help for people who have nothing left")],
    buttons=[dict(text="Sell the cattle we cannot feed to the government.", target="h8", good=True,
                  log="1934 — We sold the cattle we could not feed to the government."),
             dict(text="Truck them to the Kansas City stockyards and get a real price.", target="hg7")])

add(id="hg7", type="gameover", cut="ledger", back="h7",
    lines=["We truck the cattle to Kansas City. Every farmer in five states has the same idea the same week.",
           "The price at the stockyard is less than the gas to get there."],
    fact="What really happened: in 1934 the government bought more than eight million drought cattle across the Plains because the markets were flooded and the animals were starving. Farm families like the Hendersons took the check.",
    buttons=[dict(text="Try Again (Back to Start)", target="BACK")])

add(id="h8", type="story", year="APRIL 14, 1935", title="BLACK SUNDAY", scene="blizzard", photo="fleeing_dust_1936.jpg", sfx="wind", tick="1935-sunday",
    lines=["Palm Sunday. The morning is clear and warm. People are outside for the first time in weeks.",
           "Then a wall of black rolls down from the north, hundreds of feet high, with the birds flying ahead of it.",
           "It hits like a door slamming. Total dark. I cannot see my hand. The air tastes like a plowed field.",
           "<em>All hope of a wheat crop had been abandoned by March or April.</em> That is what I write to my friend Rose. It is still true in May."],
    log="April 14, 1935 — Black Sunday. The worst storm of all.",
    buttons=[dict(text="Continue", target="h9")])

add(id="h9", type="story", year="JUNE 1935", title="THE HOUSE", scene="kitchen", photo="dust_results_1936.jpg",
    lines=["<em>Wearing our shade hats, with handkerchiefs tied over our faces and vaseline in our nostrils,</em> we try to rescue the house from the dust.",
           "It is almost hopeless. There is rarely a day when the dust clouds do not roll over. The silt lies on the kitchen floor in <em>actual ripples</em>.",
           "We buy oiled sawdust to sweep with so the dust will not rise again. We do our best not to breathe it.",
           "Children in the county are coughing up mud. The doctors call it dust pneumonia."],
    terms=[("DUST PNEUMONIA", "lungs filled with dust; it killed children and old people")],
    buttons=[dict(text="Continue", target="h10")])

add(id="h10", type="decision", year="SUMMER 1935", title="THE FEDERAL MEN", scene="field", photo="farmer_fence_1936.jpg",
    lines=["Men from the new Soil Conservation Service come down the road. They want us to list our fields on the contour, in curves that follow the land instead of straight rows.",
           "The government will pay <em>ten cents per acre</em> toward fuel and feed if we do it their way.",
           "Will has plowed straight for 28 years."],
    buttons=[dict(text="Take the ten cents. List the fields on the contour.", target="h11", good=True,
                  log="1935 — We listed the fields on the contour and took the ten cents an acre."),
             dict(text="Plow straight, the way we always have. It is our land.", target="hg3")])

add(id="hg3", type="gameover", cut="wind", back="h10",
    lines=["We plow straight. The wind takes the rows one at a time, like reading a page.",
           "By August the fence line is buried to the top wire."],
    fact="What really happened: Caroline described the contour listing program in her June 1935 letter. The Hendersons did it. Curved rows and strips of grass held soil that straight rows let go.",
    buttons=[dict(text="Try Again (Back to Start)", target="BACK")])

add(id="h11", type="story", year="AUGUST 1935", title="A LAW IN WASHINGTON", scene="radio", photo="radio_family_1939.jpg", sfx="pen", tick="1935-ssa",
    lines=["On the radio, August 14. The President signs something called the Social Security Act. Old-age pensions. Payments for people out of work.",
           "I listen to the whole thing. Then I understand it does not cover farmers. Not us. Not the hired men.",
           "The dust does not care about the radio either."],
    log="Aug 1935 — Social Security signed. Farmers were not in it.",
    buttons=[dict(text="Continue", target="h12")])

add(id="h12", type="decision", year="WINTER 1935–36", title="THE LETTER", scene="kitchen", photo="kitchen_warner2_1939.jpg",
    lines=["I have been writing it all down. The storms, the cattle, the neighbors who are gone. Pages and pages, in letters to Rose.",
           "An editor at <em>The Atlantic Monthly</em> in Boston wants to print them. People back east do not believe what is happening here.",
           "To send them is to let strangers read my kitchen floor."],
    buttons=[dict(text="Send the letters east. Let them read it.", target="h13", good=True,
                  log="1936 — I sent the letters east."),
             dict(text="Keep them in the drawer. This is private.", target="hg4")])

add(id="hg4", type="gameover", cut="blank", back="h12",
    lines=["The letters stay in the drawer. The drawer fills with dust.",
           "In Boston, a magazine page stays empty."],
    fact="What really happened: <em>The Atlantic Monthly</em> printed <q>Letters from the Dust Bowl</q> in May 1936, and <em>Reader's Digest</em> reprinted it in July. Her letters became one of the main ways the rest of the country learned what the Dust Bowl was.",
    buttons=[dict(text="Try Again (Back to Start)", target="BACK")])

add(id="h13", type="story", year="MAY 1936", title="LETTERS FROM THE DUST BOWL", scene="kitchen", photo="radio_pietown_1940.jpg", tick="1936-atlantic",
    lines=["My letters are in print. Letters come back from people I have never met.",
           "The papers call this country the Dust Bowl now, as if it were a place on a map and not my kitchen.",
           "The same spring a photograph of a mother in a California pea camp runs in the newspapers. Some of the people in those camps left from the roads near here."],
    log="May 1936 — The Atlantic printed my letters.",
    buttons=[dict(text="Continue", target="h14")])

add(id="h14", type="decision", year="1936", title="STAY, OR GO", scene="roadside", photo="refugees_roadside_1936.jpg", tick="1936-camera",
    lines=["A friend counted in May of last year: <em>109 persons in 26 families</em> had left or were getting ready to leave this one neighborhood.",
           "The cars go west on the highway with mattresses on the roof. California, Oregon, anywhere with rain.",
           "Will says the word first. Go. Then he says the other word. Stay. Leaving <em>seems like defaulting on our task.</em>"],
    buttons=[dict(text="Stay. This is our task, and we are not done.", target="h15", good=True,
                  log="1936 — We stayed. Leaving felt like defaulting on our task."),
             dict(text="Go. Load the car for California.", target="hg5")])

add(id="hg5", type="gameover", cut="cash", back="h14",
    lines=["We load the car. Then we count the money.",
           "Gas, food, a place to sleep on the road: more than we have. The car is unloaded by dark."],
    fact="What really happened: the Hendersons stayed. Staying was not stubbornness. Leaving cost money that most families who stayed no longer had, and the ones who went arrived in California with nothing.",
    buttons=[dict(text="Try Again (Back to Start)", target="BACK")])

add(id="h15", type="story", year="1937–1938", title="RAIN", scene="field", photo="cimarron_untitled_1936.jpg",
    lines=["1937 brings a little rain. Not enough. The contour rows hold some of it instead of letting it run off.",
           "The government pays farmers to plant grass again on the worst ground. The strips of grass catch the dust before it reaches the house.",
           "In 1938 we harvest a crop. A small one. We stand in it for a long time."],
    log="1937 — Some rain. The contour rows held.",
    buttons=[dict(text="Continue", target="h16")])

add(id="h16", type="decision", year="1940", title="WHEAT PRICES ARE UP", scene="wheat", photo="combine_montana_1941.jpg", tick="1939-war",
    lines=["War in Europe. England needs wheat. The price climbs for the first time in ten years.",
           "Neighbors are plowing up the grass strips to plant every acre. They remember 1929 prices and forget 1935 skies.",
           "Our grass is holding. It also earns nothing."],
    buttons=[dict(text="Keep the grass. Plant only the listed fields.", target="h17", good=True,
                  log="1940 — We kept the grass strips, even with wheat prices up."),
             dict(text="Plow the grass. Prices like this do not last.", target="hg6")])

add(id="hg6", type="gameover", cut="wind", back="h16",
    lines=["We plow the grass. The price is good for two years.",
           "Then the 1950s come. The drought comes back. So does the dust."],
    fact="What really happened: the Hendersons kept their conservation strips. When they died in 1966, their land went into a trust on one condition: that it never be plowed again.",
    buttons=[dict(text="Try Again (Back to Start)", target="BACK")])

add(id="h17", type="story", year="1941", title="WAR ORDERS", scene="factory", photo="gm_defense_plant_1941.jpg", sfx="whistle", tick="1941-orders",
    lines=["1941. The war orders come. Factories want workers. The Army wants men. Wheat has a price again.",
           "The young people leave for the shipyards and the camps. The ones who stayed through the dust leave now for a paycheck.",
           "The land is still here. So are we."],
    log="1941 — The war took the wheat and the young people.",
    buttons=[dict(text="Continue", target="h18")])

add(id="h18", type="review", title="MY CHRONICLE", scene="plains", photo="farm_boy_1936.jpg",
    buttons=[dict(text="What really happened →", target="h19")])

add(id="h19", type="end", title="WHAT REALLY HAPPENED", scene="plains", photo="buried_machinery_1936.jpg",
    lines=["Caroline Henderson lived on the farm near Eva, Oklahoma, until her death in 1966. Will died the same year.",
           "Her letters ran in <em>The Atlantic Monthly</em> in 1936 and 1937 and were collected in a book in 2001. They are still one of the clearest records of the Dust Bowl written by someone standing in it.",
           "The land is held in trust today, on the condition that it is never plowed again."],
    buttons=[dict(text="CHOOSE ANOTHER LIFE", target="HOME")])

SLIDES = S
