import sys, json
sys.stdout.reconfigure(encoding='utf-8')

def item(id, name, tags, **kw):
    d = {"id": id, "name": name, "tags": tags}
    for k, v in kw.items():
        if v not in ("", None, False):
            d[k] = v
    return d

# ---------------- Manuscript pages ----------------
BF, CL, W, NH, LH, LATE = "Bright Falls", "Cauldron Lake", "Watery", "Nursing Home", "Lake House DLC", "Late game"
NGP = "New Game+"
P = []
def pg(id, name, area, loc, req="", extra=(), note=""):
    tags = ([area] + list(extra)) if area != LATE else ([LATE] + list(extra))
    P.append(item(id, "Page: " + name, tags, area=area, location=loc, requires=req, note=note))

pg("lodge-handout-1", "Lodge handout 1", BF, "Handed to you at the Elderwood Palace Lodge early on.")
pg("witchs-ladle", "Witch's Ladle", CL, "Found on the Witch's Ladle.")
pg("sheriff-autopsy-1", "Sheriff Station autopsy room 1", BF, "Autopsy room of the Bright Falls Sheriff Station.")
pg("sheriff-autopsy-2", "Sheriff Station autopsy room 2", BF, "Same autopsy room, picked up after the encounter there.")
pg("general-store-side-room", "General Store side room", CL, "Side room of the Cauldron Lake General Store.", "Door stays locked until you progress further")
pg("boulder-hut-path", "Boulder on Witch's Hut path", CL, "On a boulder beside the path to the Witch's Hut (after inspecting the Witch's Ladle).", extra=[NGP])
pg("ladle-overlap-rock-2nd", "Witch's Ladle Overlap rock", CL, "On a rock in the Witch's Ladle Overlap, 2nd loop. Burn away the dark substance first.", note="Also appears near the path from Cauldron Lake to Witch's Ladle once the Overlap is closed.")
pg("ladle-overlap-tree-3rd", "Witch's Ladle Overlap tree", CL, "On the ground in front of a tree in the Witch's Ladle Overlap, 3rd loop.", note="Also appears near the path from Cauldron Lake to Witch's Ladle once the Overlap is closed.")
pg("ladle-safe-haven", "Witch's Ladle Safe Haven", CL, "Found in Witch's Ladle after burning away the dark substance.")
pg("witch-hut-shelf", "Witch's Hut shelf", CL, "On the shelf in the Witch's Hut after restoring the power.")
pg("picnic-table-west", "Picnic table near Witch's Ladle", CL, "On a picnic table west of the Safe Haven near Witch's Ladle, after the flooding recedes (Overlap closed).")
pg("ladle-path-rocks", "Rocks on the Ladle path", CL, "Among the rocks near the path from Cauldron Lake to Witch's Ladle.")
pg("witchfinder-picnic", "Witchfinder's Station picnic table", CL, "On the picnic table outside Witchfinder's Station.")
pg("room-107-floor", "Lodge Room 107 floor", BF, "On the floor of Room 107, Elderwood Palace Lodge.", "Later in the story")
pg("room-107-nightstand", "Lodge Room 107 nightstand", BF, "On the nightstand right of the bed in Room 107, Elderwood Palace Lodge.", "Later in the story")
pg("rental-cabin-1-desk", "Rental Cabin 1 desk", CL, "On a desk inside Rental Cabin 1 on Cauldron Lake.", "Bolt Cutters")
pg("private-cabin", "Private Cabin", CL, "Private Cabin: turn on the nearby generator; the page appears on the floor near the entrance.")
pg("hut-table-ngplus", "Witch's Hut table", CL, "On the table in the Witch's Hut after restoring the power.", extra=[NGP])

pg("lodge-handout-2", "Lodge handout 2", BF, "Handed to you at the Elderwood Palace Lodge.")
pg("coffee-world-break-room", "Break Room outside Coffee World", W, "On a table in the small Break Room shack outside Coffee World.")
pg("parade-float", "Parade float", W, "In front of the parade float outside the Kalevala Knights Workshop; appears after a story event at the workshop.")
pg("percolator-table", "Percolator cup table", W, "On the table behind the smiling Percolator cup in the Kalevala Knights Workshop.")
pg("expresso-crawlspace", "Expresso Express crawlspace", W, "Next to the exit of the Expresso Express crawlspace; appears once you have the ride's Circuit Board.")
pg("huotari-sauna-1st", "Huotari Well sauna table", W, "On the table inside the sauna in the Huotari Well Overlap, 1st loop.", note="Also on the well itself after the Overlap is closed.")
pg("huotari-sauna-2nd", "Huotari Well outside table", W, "On the table outside the sauna in the Huotari Well Overlap, 2nd loop.", note="Also on the table near Mocha the Moose's pen after the Overlap is closed.")
pg("lodge-car", "Car outside the Lodge", LATE, "Next to the car outside the Elderwood Palace Lodge.")
pg("river-shore-ranger", "River shore west of Ranger Station", BF, "On the river shore west of the Bright Falls Ranger Station.", "Later in the story")
pg("watery-dock-end", "Watery dock end", W, "At the end of the dock near the Watery sauna, after the flooding recedes.")
pg("hunting-shack", "Hunting Shack", W, "Inside the Hunting Shack on the path to Coffee World: turn on the generator; page is on a small table left of the door.")
pg("workshop-secret-room", "Workshop secret room", W, "In the secret room beneath the Kalevala Knights Workshop, centre of the floor; appears after a story event there.")
pg("coffee-world-outcrop", "Outcrop near Coffee World path", W, "On a small outcrop near the path to Coffee World, east of the Hunting Shack.")
pg("coffee-world-gift-shop", "Coffee World Gift Shop", W, "Inside the Coffee World Gift Shop, on a small table near the door.")

pg("nh-front-path", "Nursing Home front path", NH, "Outside the Valhalla Nursing Home, on the path up to the front door.")
pg("nh-wellness-computer", "Wellness Center patient room", NH, "On the computer desk in the Wellness Center patient room.")
pg("nh-mezzanine", "Nursing Home mezzanine", NH, "On the mezzanine between the first and second floors, after the power goes out.")
pg("nh-pond-npc", "Given at the nursing home pond", NH, "Given to you by a character you talk to on the Valhalla Nursing Home pond.")
pg("bunker-woods-break-room", "Bunker Woods Break Room", BF, "On a table in the Bunker Woods Break Room shack.")
pg("nh-boiler-room", "Boiler room corner", NH, "In the corner of the boiler room, nursing home basement.")
pg("nh-third-floor-room", "Third-floor resident room", NH, "In a resident room on the 3rd floor of the nursing home.", "Keyfob (from the pond conversation)")
pg("nh-basement-workbench", "Basement workbench", NH, "On a green workbench in the basement storage room.")
pg("nh-weaver-bathroom", "Cynthia Weaver's bathroom", NH, "On the bathroom floor of Cynthia Weaver's room.")
pg("nh-pond-bridge", "Nursing Home pond bridge", NH, "On the bridge over the nursing home pond, after the Overlap is closed.")
pg("nh-exam-room-2", "Wellness Center Examination Room 2", NH, "On the floor of Examination Room 2 in the Wellness Center.", "Unlock the door via the computer in the Security Room")
pg("bunker-woods-shed", "Bunker Woods shed", BF, "In the small shed in the south-west Bunker Woods: turn on the nearby generator; page appears on the floor.")
pg("bunker-picnic", "Bunker picnic area", BF, "On the ground at the picnic area overlooking the abandoned military bunker.")
pg("nh-red-box", "Basement red box", NH, "On a red wooden box in the basement, near the crawlspace passage.")
pg("nh-weaver-carpet", "Cynthia Weaver's carpet", NH, "On the carpet of Cynthia Weaver's room.", extra=[NGP])

pg("boat-yard", "Billie's Boat Yard", BF, "Outside Billie's Boat Yard near the riverbank, next to an Alex Casey lunchbox.")
pg("sheriff-cell", "Sheriff Station cell", LATE, "Inside a cell at the Bright Falls Sheriff Station.", "Prison Cell Key (from Agent Estevez)")
pg("sheriff-cell-ngplus", "Sheriff Station cell (New Game+)", LATE, "Inside the same cell at the Bright Falls Sheriff Station.", "Prison Cell Key (from Agent Estevez)", extra=[NGP])
pg("sheriff-hallway-ngplus", "Sheriff Station hallway (New Game+)", LATE, "In the hallway of the Bright Falls Sheriff Station, after restoring the power.", extra=[NGP])

pg("lighthouse-table", "Watery Lighthouse table", LATE, "On a small table in the Watery Lighthouse.", "Lighthouse Key (reward for finding all Cult Stashes)")
pg("wellness-workshop", "Wellness Center workshop", NH, "On a desk in the Wellness Center workshop.", "Door Knob (found in the reception area)", note="Can be collected well before the late game.")
pg("lighthouse-floor", "Watery Lighthouse floor", LATE, "On the floor of the Watery Lighthouse.", "Lighthouse Key (reward for finding all Cult Stashes)")
pg("nh-gazebo", "Nursing Home gazebo", NH, "On the Valhalla Nursing Home gazebo, after the Overlap is closed.", note="Can be collected earlier than its wiki chapter suggests.")
pg("lake-shore-path-ngplus", "Path to the Cauldron Lake shore (New Game+)", LATE, "On the path to the Cauldron Lake shore, just before reaching the shore.", extra=[NGP])
pg("late-handed-page", "Handed over late in the game", LATE, "Given to you by a character late in the game.")

LHR = [
 ("lh-evaluation-1", "Sublevel 3 evaluation room whiteboard (1)", "On the whiteboard in the ATD Output Evaluation & Grading room, sublevel 3.", ""),
 ("lh-false-sublevel-4", "False sublevel 4 hallway", "On the floor of the hallway on the false sublevel 4.", ""),
 ("lh-inventory-office", "Inventory Management office", "On a table in the Inventory Management office, sublevel 1.", "Security Clearance 02 or higher"),
 ("lh-atd-chamber-office", "ATD Chamber first office", "On a table in the first office on the left in the Automated Typing Device Chamber, sublevel 3.", "Security Clearance 02 or higher"),
 ("lh-holding-cell", "Holding cell", "On the floor of the holding cell on sublevel 2.", ""),
 ("lh-evaluation-2", "Sublevel 3 evaluation room whiteboard (2)", "On the whiteboard in the ATD Output Evaluation & Grading room, sublevel 3.", ""),
 ("lh-doctors-office", "Doctors' office", "On the desk in the doctors' office, sublevel 4.", ""),
 ("lh-archives-cabinet", "Research Archives filing cabinet", "On the filing cabinet marked \"M 725\" in the Research Archives labyrinth, sublevel 4.", ""),
]
for id, n, loc, req in LHR:
    pg(id, n, LH, loc, req)

order = [BF, CL, W, NH, LATE, LH]
P.sort(key=lambda x: order.index(x["area"]))  # stable

# ---------------- Cult stashes ----------------
S = []
def st(id, name, area, loc, lock, tip="", contents="", req="", cutters=False, verify=False, note="", late=False):
    tags = [area, lock] + (["Bolt Cutters"] if cutters else []) + ([LATE] if late else [])
    n = ("Contents: " + contents + ". " if contents else "") + note
    r = ("Bolt Cutters" + ("; " + req if req else "")) if cutters else req
    S.append(item(id, name, tags, area=area, location=loc, requires=r, tip=tip, note=n.strip(), verify=verify))
COMBO, KEY, MEM = "Combination lock", "Keyed padlock", "Memory lock"
st("cl-1", "Cauldron Lake #1", CL, "Near the mobile home close to the Lake House entrance.", COMBO,
   "Inside the mobile home, follow the note's step order: bathroom sink symbol, fridge symbol, bedroom mattress symbol.", "Handgun Ammo, Trauma Pad")
st("cl-2", "Cauldron Lake #2", CL, "Among the branches on the south side of the lake shore.", MEM,
   "Press the buttons in the order they light up.", "Hand Flare, Shotgun Ammo, Propane Tank, Inventory Upgrade")
st("cl-3", "Cauldron Lake #3", CL, "Campsite near Witch's Ladle.", KEY,
   "Follow the light-paint arrows (use your flashlight) to the Streamside Stash Key.", "Hand Flare, Shotgun Ammo, Trauma Pad",
   req="Flood must have receded (Overlap closed)", verify=True,
   note="Mind Place text puts a creek stash as #3 and a bridge stash as #4; numbering of #3/#4 may be swapped.")
st("cl-4", "Cauldron Lake #4", CL, "Below the Private Cabin, next to the creek.", COMBO,
   "Code 6-5-8 (light-paint sums on the rock wall, a rock across the stream and a tree).", "Hand Flare, Propane Tank, First Aid Kit")
st("cl-5", "Cauldron Lake #5", CL, "Inside Rental Cabin 1.", KEY,
   "Key is on a tree with a painted 2; route: Cabin 3, under the fallen tree, cabin with the open fridge, past gazebo and wreck.",
   "Rifle Ammo, Flashbang, Rocket Flare", cutters=True)
st("w-1", "Watery #1", W, "Outcrop near the path to Coffee World, east of the Hunting Shack, past the fallen tree.", MEM,
   "Press the buttons in the order they light up.", "Propane Tank, Shotgun Ammo")
st("w-2", "Watery #2", W, "Outside the Hunting Shack, on the path to Coffee World.", COMBO,
   "Code 5-2-7 (crossbow bolts at the nearby shooting range).", "Hunting Crossbow")
st("w-3", "Watery #3", W, "Next to the Slow Roaster in Coffee World.", COMBO,
   "Code 1-4-7 (numbers on the striped cups).", "Handgun Ammo, Shotgun Ammo")
st("w-4", "Watery #4", W, "Near the Huotari Well.", KEY,
   "Coffee World Stash Key is behind the Coffee World mascot statue near the gazebo.", "Crossbow Bolts, Handgun Ammo, Shotgun Ammo")
st("w-5", "Watery #5", W, "Next to a trailer in the Watery Lighthouse Trailer Park.", KEY,
   "Trailer Park Stash Key is on a pole to the right, hard to reach; an email on a trailer computer hints at it.", "Crossbow Bolts, Propane Tank, Trauma Pad",
   req="Flood must have receded (Overlap closed)")
st("w-6", "Watery #6", W, "Outcrop near the Watery Lighthouse.", COMBO,
   "Follow the light-paint roman numerals: stacked triangles pointing down, stacked up, then overlapping pointing down.", "Propane Tank, Crossbow Bolts, Handgun Ammo")
st("w-7", "Watery #7", W, "On the right pier of the Watery dock.", COMBO,
   "Math riddle on the note; answer 496.", "Shotgun Ammo, Crossbow Bolts, Trauma Pad")
st("w-8", "Watery #8", W, "Behind the Kalevala Knights Workshop.", COMBO,
   "Code 5-4-2: count spare ride parts (Slow Roaster cups, Expresso Express wagons, Latte Lagoon boats).", "Shotgun Ammo, Rifle Ammo, Hand Flare, Flashbang", cutters=True)
st("bf-1", "Bright Falls #1", BF, "North-west of the Bunker Woods Break Room.", MEM,
   "Press the buttons in the order they light up.", "Rifle Ammo, First Aid Kit, Hand Flare")
st("bf-2", "Bright Falls #2", BF, "In an abandoned pickup truck near the south Bunker Woods bridge.", COMBO,
   "Math riddle on the note; answer 177.", "Hand Flare, Propane Tank, Shotgun Ammo")
st("bf-3", "Bright Falls #3", BF, "Bunker Woods, south of the Valhalla Nursing Home.", KEY,
   "Follow the blue light-paint arrows to the Bunker Woods Stash Key.", "Shotgun Ammo, Rocket Flare")
st("bf-4", "Bright Falls #4", BF, "Between the south Bunker Woods Break Room and the Ranger Station.", COMBO,
   "Follow the light-paint arrows to the symbols: horizontal opposed triangles, overlapping down-pointing triangles, vertical hourglass.", "Rocket Flare, Flashbang, Rifle Ammo")
st("bf-5", "Bright Falls #5", BF, "On the ridge in front of the Ranger Station.", KEY,
   "Ranger Station Stash Key is outside the station next to its chimney.", "Rifle Ammo, Flashbang, Rocket Flare")
st("bf-6", "Bright Falls #6", BF, "Outside the Elderwood Palace Lodge, next to the parked truck.", MEM,
   "Press the buttons in the order they light up.", "Handgun Ammo, Trauma Pad, Shotgun Ammo")
st("bf-7", "Bright Falls #7", BF, "In the small storage shed at the Bright Falls docks.", COMBO,
   "Code 6-9-7 (numbers on the wooden poles in the water).", "Inventory Upgrade", cutters=True)
st("bf-8", "Bright Falls #8", BF, "Empty lot behind the Wahlberg warehouse.", COMBO,
   "Symbols from the note's work log: satellite dish, flowers near the entrance, gazebo, in that order.", "Rocket Flare, Flashbang", cutters=True, verify=True,
   note="Wiki collectible page says empty lot behind Wahlberg warehouse; Mind Place text says behind the Sheriff Station.")
st("bf-9", "Bright Falls #9", BF, "In the evidence room of the Bright Falls Sheriff Station.", COMBO,
   "Code 1-4-6 (count the lines in each drawn shape).", "Flashbang, Hand Flare, Shotgun Ammo, Rifle Ammo", cutters=True, late=True)

# ---------------- Nursery rhymes ----------------
R = []
def rh(id, name, area, loc, sol, charm, req="", extra=(), verify=False, note=""):
    tags = [area] + list(extra)
    R.append(item(id, name, tags, area=area, location=loc, requires=req,
                  tip="Doll solution: " + sol + ".", note=("Reward: " + charm + ". " + note).strip(), verify=verify))
rh("cl-streamside", "Streamside picnic area", CL, "Picnic area by the stream at Cauldron Lake.", "Crow = Sun", "Hammer Charm")
rh("cl-witchfinder-1", "Witchfinder's Station (1)", CL, "Witchfinder's Station (the Cauldron Lake ranger cabin).", "Hero = Boat, Wolf = Tree", "Coffee Mug Charm")
rh("cl-witchfinder-2", "Witchfinder's Station (2)", CL, "Witchfinder's Station (the Cauldron Lake ranger cabin).", "Crow = Hatchling, Hero = Heart, Wolf = House", "Kalevala Knights Charm")
rh("cl-rental-cabins", "Rental Cabins", CL, "Cauldron Lake Rental Cabins.", "Hero = Jewelry, Crow = Eye, Monster = Hatchling", "Coffee Mug Charm", req="Bolt Cutters", extra=["Bolt Cutters"])
rh("w-woods", "Watery Woods", W, "Woods north of downtown Watery.", "Moose = Tree", "Coffee Mug Charm")
rh("w-radio-tower", "Radio Tower", W, "By the radio tower near Watery.", "Deer = House", "Deer Charm")
rh("w-trailer-wharf", "Trailer Park wharf", W, "Wharf at the Watery Lighthouse Trailer Park.", "Wise Elder = Waves, Bear = Candy", "Coffee World Token Charm")
rh("w-lighthouse", "Watery Lighthouse", W, "Outside the Watery Lighthouse.", "Wise Elder = Eye, Trickster = Waves", "Lighthouse Charm")
rh("w-latte-lagoon", "Latte Lagoon", W, "Latte Lagoon ride in Coffee World.", "Deer = Boat, Moose = Waves, Trickster = Jewelry", "Mr. Drippy Charm")
rh("w-ranger-cabin", "Watery Ranger Cabin", W, "Ranger Cabin near Watery.", "Maiden = Tree, Bear = Heart", "FBC Charm")
rh("w-downtown", "Downtown Watery", W, "A mobile home in downtown Watery.", "Maiden = House, Trickster = Jewelry", "Coffee Mug Charm", req="Screwdriver", extra=["Screwdriver"])
rh("w-trailer-fish", "Trailer Park fish station", W, "Fish station at the Watery Lighthouse Trailer Park.", "Wise Elder = Eye, Deer = Heart", "Deerfest Charm", req="Bolt Cutters", extra=["Bolt Cutters"])
rh("bf-bunker-woods", "Bunker Woods campsite", BF, "Campsite in the woods near Bright Falls.", "Mother = House, Child = Tree", "Lantern Charm")
rh("bf-ranger-station", "Ranger Station", BF, "Inside a ranger cabin near Bright Falls (Ranger Station).", "Monster = Candy, Child = House", "Coffee Mug Charm")
rh("bf-beach", "Southern shoreline beach", BF, "Beach on the southern shoreline.", "Monster = Waves, Child = Jewelry, Mother = Boat", "Valhalla Nursing Home Charm")
rh("bf-boat-yard", "Billie's Boat Yard wharf", BF, "Wharf at Billie's Boat Yard.", "Monster = Boat, Mother = Waves", "Anchor Charm")
rh("final-witchfinder", "Final rhyme (Witchfinder's Station)", CL, "Witchfinder's Station (audio rhyme).", "Father = Eye, Hero = Sun, Mother = Heart, Child = Hatchling, Trickster = Waves",
   "4th charm slot", req="Solve the other 16 rhymes first", extra=["Final"], verify=True,
   note="The Father Doll sits in an FBC crate next to the last rhyme you solve; the wiki also places it at the Rental Cabins, so check both.")

# ---------------- Charms ----------------
C = []
def ch(id, name, effect, tags, area, loc, unlock, verify=False, note=""):
    C.append(item(id, name, tags, area=area, location=loc, requires=unlock, note=(effect + ". " + note).strip(), verify=verify))
ch("starting-charm", "Starting charm", "Increases maximum health", ["Health", "Starting"], "Start", "You begin the game with it.", "")
ch("hammer", "Hammer Charm", "Attacks stagger enemies more often", ["Combat"], CL, "Streamside picnic area (Cauldron Lake).", "Solve the nursery rhyme there",
   verify=True, note="Charm page lists Witchfinder's Station and swaps this with the Kalevala Knights Charm; rhymes page used.")
ch("kalevala-knights", "Kalevala Knights Charm", "Increases Hand Flare duration and area", ["Flares"], CL, "Witchfinder's Station (Cauldron Lake).", "Solve the nursery rhyme there",
   verify=True, note="Charm page lists Streamside; rhymes page (and rhyme descriptions) used.")
ch("coffee-mug-1", "Coffee Mug Charm (1)", "Saves you from death, then shatters", ["Revive"], CL, "Witchfinder's Station (Cauldron Lake).", "Solve the nursery rhyme there")
ch("coffee-mug-5", "Coffee Mug Charm (5)", "Saves you from death, then shatters", ["Revive"], CL, "Rental Cabins (Cauldron Lake).", "Solve the nursery rhyme there; Bolt Cutters")
ch("coffee-mug-2", "Coffee Mug Charm (2)", "Saves you from death, then shatters", ["Revive"], W, "Watery Woods.", "Solve the nursery rhyme there")
ch("deer", "Deer Charm", "More resilient against being staggered or interrupted", ["Defense"], W, "Radio tower near Watery.", "Solve the nursery rhyme there")
ch("coffee-world-token", "Coffee World Token Charm", "Increases quality and quantity of resources found", ["Resources"], W, "Trailer Park wharf.", "Solve the nursery rhyme there")
ch("lighthouse", "Lighthouse Charm", "Increases max health restored in Safe Havens", ["Health"], W, "Watery Lighthouse.", "Solve the nursery rhyme there")
ch("mr-drippy", "Mr. Drippy Charm", "Increases damage dealt when low on health", ["Combat"], W, "Latte Lagoon, Coffee World.", "Solve the nursery rhyme there")
ch("fbc", "FBC Charm", "Increases damage to enemies that haven't detected you", ["Stealth"], W, "Ranger Cabin near Watery.", "Solve the nursery rhyme there")
ch("coffee-mug-3", "Coffee Mug Charm (3)", "Saves you from death, then shatters", ["Revive"], W, "Downtown Watery mobile home.", "Solve the nursery rhyme there; Screwdriver")
ch("deerfest", "Deerfest Charm", "Greatly delays Darkness Shield regeneration", ["Defense"], W, "Trailer Park fish station.", "Solve the nursery rhyme there; Bolt Cutters")
ch("mayor-setter", "Mayor Setter Charm", "Marks nearby resources and points of interest on the map", ["Resources"], W, "Suomi Hall, downtown Watery.", "Pet Mayor Setter at Suomi Hall")
ch("lantern", "Lantern Charm", "Adds one Flashlight charge", ["Flashlight"], BF, "Campsite in the woods near Bright Falls.", "Solve the nursery rhyme there")
ch("coffee-mug-4", "Coffee Mug Charm (4)", "Saves you from death, then shatters", ["Revive"], BF, "Ranger Station cabin.", "Solve the nursery rhyme there")
ch("valhalla", "Valhalla Nursing Home Charm", "Boosts Painkillers and Trauma Pads", ["Healing"], BF, "Southern shoreline beach.", "Solve the nursery rhyme there")
ch("anchor", "Anchor Charm", "Chance to stun enemies on Flashlight Boost", ["Flashlight"], BF, "Billie's Boat Yard wharf.", "Solve the nursery rhyme there")

# ---------------- Words of Power ----------------
WP = []
def wp(cat, name, eff):
    WP.append(item("w-" + name.lower().replace("'", "").replace(" ", "-"), name, [cat], category=cat, note=eff))
for cat, lst in [
 ("Words of Fix", [("Wellness Retreat", "Increases maximum health"), ("God Rays", "Increases health restored in Safe Havens"), ("Wheels Within Wheels", "Restores health when a new Word of Power is discovered")]),
 ("Words of Gun", [("Roulette", "Chance to not consume ammo with the Revolver"), ("Personal Space", "More Shotgun knockback"), ("Sunny Skies", "Bigger Flare Gun area of effect")]),
 ("Words of War", [("Full Stop", "More damage from the last Revolver bullet"), ("Paint the Town", "Double-Barreled Shotgun deals more when hitting several enemies"), ("Goes Around", "Restores health on a direct Flare Gun hit")]),
 ("Words of Stuff", [("Tourist Map", "Marks nearby resources and points of interest on the map"), ("Magic Pocket", "Expands inventory by 1 row"), ("Battery", "Adds one Flashlight charge")]),
 ("Words of Aid", [("Torchbearer", "Bigger, longer-lasting Hand Flare"), ("ER", "Trauma Pads work better"), ("Prescription", "Painkillers last longer")]),
 ("Words of Action", [("It's Personal", "More damage to nearby enemies"), ("Never There", "Harder for enemies to detect you"), ("Turning Tables", "Less damage from Darkness Projectiles")]),
 ("Words of Lamp", [("Main Attraction", "Flashlight Boost on Hostile Shadows restores health"), ("In the Headlights", "Chance to stun enemies on Flashlight Boost"), ("Lucky Strike", "Chance to regain a Flashlight charge on a kill")]),
]:
    for n, e in lst:
        wp(cat, n, e)

# ---------------- Lunchboxes ----------------
L = []
def lb(id, name, area, loc, frag, cutters=False):
    tags = [area] + (["Bolt Cutters"] if cutters else [])
    L.append(item(id, name, tags, area=area, location=loc, requires="Bolt Cutters" if cutters else "",
                  note=f"Holds {frag} manuscript fragment{'s' if frag != 1 else ''}."))
lb("cl-1", "Cauldron Lake #1", CL, "Among the bushes at the Mortar Falls viewing area.", 2)
lb("cl-2", "Cauldron Lake #2", CL, "North of the General Store, near the landslide that blocks the road.", 1)
lb("cl-3", "Cauldron Lake #3", CL, "On the south campground.", 3)
lb("cl-4", "Cauldron Lake #4", CL, "Near the Witch's Hut, where the fuse is found.", 1)
lb("cl-5", "Cauldron Lake #5", CL, "On the ledge behind the FBC Monitoring Station.", 2)
lb("cl-6", "Cauldron Lake #6", CL, "East of Witchfinder's Station.", 9)
lb("cl-7", "Cauldron Lake #7", CL, "At the bottom of Mortar Falls.", 9)
lb("cl-8", "Cauldron Lake #8", CL, "Inside Rental Cabin #2.", 9, cutters=True)
lb("w-1", "Watery #1", W, "Next to the Watery radio tower.", 7)
lb("w-2", "Watery #2", W, "At a small campsite before Coffee World.", 5)
lb("w-3", "Watery #3", W, "Coffee World parking lot, inside the right coffee jug.", 9)
lb("w-4", "Watery #4", W, "Watery Lighthouse Trailer Park, near the swings.", 7)
lb("w-5", "Watery #5", W, "Behind the Kalevala Knights Workshop, between a boat under repair and the shed.", 6)
lb("w-6", "Watery #6", W, "Outside the Watery Lighthouse Break Room.", 9)
lb("bf-1", "Bright Falls #1", BF, "At the base of a tree in the Bright Falls park.", 5)
lb("bf-2", "Bright Falls #2", BF, "Off the path to the Valhalla Nursing Home, near the fork to the Ranger Station.", 7)
lb("bf-3", "Bright Falls #3", BF, "On a desk in the first-floor office of the Valhalla Nursing Home.", 5)
lb("bf-4", "Bright Falls #4", BF, "Bunker Woods, west of the nursing home, near the picnic area overlooking the bunker.", 9)
lb("bf-5", "Bright Falls #5", BF, "North of the Ranger Station.", 8)
lb("bf-6", "Bright Falls #6", BF, "Beach north-east of the Ranger Station.", 6)
lb("bf-7", "Bright Falls #7", BF, "Outside Billie's Boat Yard, near the riverbank.", 9)

# ---------------- Echoes ----------------
E = []
SUB, HOT, CIN = "Subway and streets", "Hotel", "Cinema"
def ec(id, name, area, loc, variant=False, verify=False, note="", late=False):
    tags = [area] + ([LATE] if late else [])
    E.append(item(id, name, tags, area=area, location=loc,
                  requires="Needs an altered scene variant (Plot Board)" if variant else "",
                  verify=verify, note=note))
ec("alley", "Echo: Alley", SUB, "Alley; triggered in a cutscene.", note="Its audio replay was reported bugged on the wiki.")
ec("caldera-street-station", "Echo: Caldera Street Station", SUB, "Caldera Street Station, on the unaltered station scene.")
ec("main-tunnel-1", "Echo: Main Tunnel (1)", SUB, "Subway Main Tunnel.")
ec("shrine-street-1", "Echo: Shrine Street Station (1)", SUB, "Shrine Street Station.")
ec("abandoned-station", "Echo: Abandoned Station", SUB, "Subway Abandoned Station, derailed train scene.", variant=True)
ec("shrine-street-2", "Echo: Shrine Street Station (2)", SUB, "Shrine Street Station, end-of-the-line scene.", variant=True)
ec("tunnel-exit", "Echo: Tunnel exit", SUB, "On the tunnel leading away from the subway murder site.")
ec("main-tunnel-2", "Echo: Main Tunnel (2)", SUB, "Main Tunnel, collapsed tunnel scene.", variant=True)
ec("main-tunnel-3", "Echo: Main Tunnel (3)", SUB, "Main Tunnel, collapsed tunnel scene (a different variant).", variant=True)
ec("parliament-tower", "Echo: Parliament Tower", SUB, "Parliament Tower.")
ec("hotel-outside-665", "Echo: Outside Room 665", HOT, "Outside Room 665, Oceanview Hotel.")
ec("hotel-reception-1", "Echo: Hotel reception (1)", HOT, "Oceanview Hotel reception.")
ec("hotel-room-202", "Echo: Room 202", HOT, "Room 202, rehearsal room scene.", variant=True)
ec("hotel-ballroom", "Echo: Ballroom", HOT, "Ballroom, Oceanview Hotel.", variant=True)
ec("hotel-stairs-666", "Echo: Stairs to Room 666", HOT, "On the stairs leading to Room 666.")
ec("hotel-room-666", "Echo: Room 666", HOT, "Room 666, Oceanview Hotel.")
ec("hotel-outside", "Echo: Outside the hotel", HOT, "Outside the Oceanview Hotel.")
ec("hotel-reception-2", "Echo: Hotel reception (2)", HOT, "Reception, entrance hall scene.", variant=True)
ec("cinema-ocean-avenue", "Echo: Ocean Avenue", CIN, "Ocean Avenue.", late=True)
ec("cinema-lobby", "Echo: Cinema lobby", CIN, "Cinema lobby.", late=True)
ec("cinema-concession", "Echo: Concession stand", CIN, "Concession stand, lobby scene.", variant=True, late=True)
ec("cinema-screen", "Echo: Screen", CIN, "Cinema screen.", late=True)
ec("cinema-theater-hall", "Echo: Theater Hall", CIN, "Theater Hall, altered scene.", variant=True, late=True)
ec("cinema-backlot", "Echo: Backlot", CIN, "Backlot, altered scene.", variant=True, late=True)
ec("cinema-sign", "Echo: Cinema sign", CIN, "Cinema sign, altered scene.", variant=True, late=True)
ec("cinema-late-1", "Echo: Late game (1)", CIN, "", verify=True, late=True, note="Wiki gives no location for this Echo.")
ec("cinema-late-2", "Echo: Late game (2)", CIN, "", verify=True, late=True, note="Wiki gives no location for this Echo.")

# ---------------- Deer heads ----------------
D = []
def dh(id, name, area, loc, req=""):
    D.append(item(id, name, [area], area=area, location=loc, requires=req))
dh("cl-mobile-home", "Cauldron Lake mobile home", CL, "Mounted on a wall inside the mobile home near the General Store.")
dh("lodge", "Elderwood Palace Lodge", BF, "Inside the Elderwood Palace Lodge.")
dh("oh-deer-diner", "Oh Deer Diner", BF, "Inside the Oh Deer Diner.")
dh("witchfinder", "Witchfinder's Station", CL, "Above the ground-floor fireplace.", "Overlap completed")
dh("suomi-hall", "Suomi Hall", W, "Inside Suomi Hall, downtown Watery.")
dh("w-trailer-park", "Watery Lighthouse Trailer Park", W, "Watery Lighthouse Trailer Park.")
dh("kalevala-workshop", "Kalevala Knights Workshop", W, "Inside the Kalevala Knights Workshop.")
dh("w-ranger-cabin", "Watery Ranger Cabin", W, "Watery Ranger Cabin.", "Screwdriver; Overlap completed")
dh("nursing-home", "Valhalla Nursing Home", BF, "Inside the Valhalla Nursing Home.")
dh("wellness-center", "Wellness Center", BF, "Inside the Wellness Center.")
dh("bf-ranger-station", "Bright Falls Ranger Station", BF, "Inside the Bright Falls Ranger Station.")
dh("rental-cabin-6", "Cauldron Lake Rental Cabins", CL, "Inside Cabin 6 at the Rental Cabins.", "Bolt Cutters")

# ---------------- Tips ----------------
T = [
 ("Mind Place is your tracker", "Collected pages, rhymes, stashes and lunchboxes get case boards in Saga's Mind Place. Check them to see what you still have left in each area.", "Overview"),
 ("Use the flashlight to explore", "Hints and codes for stashes, plus hidden Words of Power, are painted in light-sensitive paint. Sweep your flashlight over walls, rocks and trees, and follow painted arrows.", "Exploration"),
 ("Spot lunchboxes by their decorations", "Alex Casey lunchboxes are marked with knitted ornaments and painted rocks on the ground and in nearby trees or signs. If you see them, a lunchbox is close.", "Collectibles"),
 ("Bolt Cutters and Screwdriver open new spots", "Gated stashes, lunchboxes and rhymes need Bolt Cutters or a Screwdriver. Keep a note of locked places and come back once you have the tool.", "Exploration"),
 ("Cult stash map", "A map of every Cult Stash location can be found in the back room of the Kalevala Knights Workshop. It marks them on Saga's maps.", "Collectibles"),
 ("Stash contents are worth it", "Stashes hold ammo, flares and healing, and a couple give an Inventory Upgrade. They are some of the best supply sources, so do them before tough fights.", "Economy"),
 ("Nursery rhymes: pick up the dolls", "Solve each rhyme puzzle by placing the right dolls on the symbols, then pick the dolls back up for the next puzzle. A final rhyme unlocks after the first 16 and gives a 4th charm slot.", "Puzzles"),
 ("Charms are strong, so equip them", "Saga's charm bracelet has 3 slots. Coffee Mug charms revive you once, Mayor Setter marks nearby resources, and the Coffee World Token charm improves loot.", "Economy"),
 ("Safe Havens heal a limited amount", "Safe Havens restore only part of your health. The Lighthouse Charm and Words of Fix raise how much, so do not count on a free full heal.", "Combat"),
 ("Alan's upgrades come from Words of Power", "Alan upgrades gear in the Writer's Room by spending Words of Power found while exploring. Put them into health, flashlight or ammo perks that suit your style.", "Combat"),
 ("Echoes need aligned symbols", "Echoes appear when you line up pairs of illusory symbols in the world. Replay them later in the Writer's Room.", "Exploration"),
 ("Plan around New Game+ and the DLC", "Six manuscript pages only exist in New Game+ (The Final Draft) and eight need the Lake House expansion. Do not worry about them on a first run.", "Collectibles"),
 ("Some pages appear after events", "Several pages only show up after you restore power, turn on a generator, or finish an Overlap. If a spot looks empty, finish the local objective and check again.", "Exploration"),
]
TIPS = [{"title": t, "text": x, "tag": g} for t, x, g in T]

def tagset(items):
    s = []
    for i in items:
        for t in i["tags"]:
            if t not in s: s.append(t)
    return s

data = {
 "id": "aw2", "title": "Alan Wake 2", "source": "alanwake.fandom.com", "accent": 1,
 "sections": [
  {"id": "pages", "label": "\U0001F4C4 Manuscript pages", "type": "checklist", "doneLabel": "Found",
   "hint": "65 pages listed on the wiki (6 New Game+ only, 8 Lake House DLC). Names are by location to avoid spoilers.", "groupBy": "area", "items": P},
  {"id": "stashes", "label": "\U0001F5DD Cult stashes", "type": "checklist", "doneLabel": "Opened",
   "hint": "22 stashes. Finding and opening all of them unlocks the Watery Lighthouse. Tips contain puzzle codes, so open them only if you want the answer.", "groupBy": "area", "items": S},
  {"id": "rhymes", "label": "\U0001F4DC Nursery rhymes", "type": "checklist", "doneLabel": "Solved",
   "hint": "16 rhymes plus a final one. Each solved rhyme gives a charm. Tips are doll solutions.", "groupBy": "area", "items": R},
  {"id": "charms", "label": "\U0001F4FF Charms", "type": "checklist", "doneLabel": "Collected",
   "hint": "Saga's charm bracelet: 3 slots, 4 after the final rhyme. You start with one charm (two with the Deluxe Upgrade).", "groupBy": "area", "items": C},
  {"id": "words", "label": "\u2728 Words of Power", "type": "checklist", "doneLabel": "Found",
   "hint": "Hidden in light-sensitive paint, used to upgrade Alan's gear. The wiki lists the upgrades but not individual locations, so tick off each upgrade as you unlock it.", "groupBy": "category", "items": WP},
  {"id": "lunchboxes", "label": "\U0001F96A Alex Casey lunchboxes", "type": "checklist", "doneLabel": "Found",
   "hint": "21 lunchboxes holding manuscript fragments for weapon upgrades.", "groupBy": "area", "items": L},
  {"id": "echoes", "label": "\U0001F441 Echoes", "type": "checklist", "doneLabel": "Found",
   "hint": "Alan's visions. Wiki lists 27. Names are by location to avoid spoilers.", "groupBy": "area", "items": E},
  {"id": "deerheads", "label": "\U0001F98C Mounted deer heads", "type": "checklist", "doneLabel": "Found",
   "hint": "12 heads. Finding all of them opens Room 108 at the Elderwood Palace Lodge, which holds useful supplies.", "groupBy": "area", "items": D},
  {"id": "tips", "label": "\U0001F4A1 Tips", "type": "tips", "hint": "Spoiler-free", "items": TIPS},
 ]
}
out = "const COMPANION = " + json.dumps(data, ensure_ascii=False, indent=1) + ";\n"
open(r"C:\Users\z004mfrs\gaming-plan\companions\aw2.js", "w", encoding="utf-8").write(out)
for s in data["sections"]:
    ids = [i.get("id") for i in s["items"] if "id" in i]
    tg = tagset(s["items"]) if s["type"] == "checklist" else []
    print(s["id"], len(s["items"]), "tags", len(tg), "dupids", len(ids) - len(set(ids)), "verify", sum(1 for i in s["items"] if i.get("verify")))
