"""Content of the ES 51 companion site. Edit here, then run: python3 tools/build_site.py

LECTURES: one entry per class meeting (Spring 2027 plan, draft v4).
WEEKS: lab and due items per week. DEMOS: hands-on demos, keyed by lecture number.
LIBRARY: further resources; 'lectures' lists the lecture numbers each one supports.
"""

MODULES = [
    {"n": 1, "title": "Chassis", "weeks": [1, 2, 3, 4],
     "about": "Communicate a design with sketches, drawings and CAD; make parts by laser cutting, 3D printing and machining; "
              "and use statics, load paths and materials to design a chassis."},
    {"n": 2, "title": "Drivetrain", "weeks": [5, 6, 7, 8, 9],
     "about": "Choose a motor and gear ratio, lay out gears and shafts, size them against the forces they carry, "
              "and specify the fits and tolerances that make a gearbox work."},
    {"n": 3, "title": "Mechanism", "weeks": [10, 11, 12, 13],
     "about": "Design a mechanism for Turf Wars, check that the actuator can drive it, size its links for strength and "
              "stiffness, then build, test and report."},
]

# (number, week, date, title, kind) kind: L lecture, X exam, N no class, S studio
LECTURES = [
    (1, 1, "Mon Jan 25", "Course introduction", "L"),
    (2, 1, "Wed Jan 27", "Sketching and orthographic projection", "L"),
    (3, 1, "Fri Jan 29", "Drawing views and sections", "L"),
    (4, 2, "Mon Feb 1", "Dimensioning and tolerances", "L"),
    (5, 2, "Wed Feb 3", "Parametric CAD with design intent", "L"),
    (6, 2, "Fri Feb 5", "Prototyping DFM: laser cutting and 3D printing", "L"),
    (7, 3, "Mon Feb 8", "Machining: turning, milling and design for machining", "L"),
    (8, 3, "Wed Feb 10", "Design process: requirements to concepts", "L"),
    (9, 3, "Fri Feb 12", "Statics: free-body diagrams, centre of mass and tipping", "L"),
    (None, 4, "Mon Feb 15", "No class (Presidents' Day)", "N"),
    (10, 4, "Wed Feb 17", "Load paths, stiffness and materials", "L"),
    (11, 4, "Fri Feb 19", "Joining and fastening", "L"),
    (12, 5, "Mon Feb 22", "Electric motors", "L"),
    (13, 5, "Wed Feb 24", "Gear ratio and power", "L"),
    (None, 5, "Fri Feb 26", "Midterm 1 (Module 1)", "X"),
    (14, 6, "Mon Mar 1", "Wheel molding and CNC milling", "L"),
    (15, 6, "Wed Mar 3", "Drivetrain design: operating points to total ratio", "L"),
    (16, 6, "Fri Mar 5", "Gear trains and belts: specifying and laying out", "L"),
    (17, 7, "Mon Mar 8", "Gear and shaft forces", "L"),
    (18, 7, "Wed Mar 10", "Shafts and bearings", "L"),
    (19, 7, "Fri Mar 12", "Drivetrain integration and DR2 workshop", "L"),
    (20, 8, "Mon Mar 22", "Stress, failure and factor of safety", "L"),
    (21, 8, "Wed Mar 24", "Fits and tolerance stack-ups", "L"),
    (22, 8, "Fri Mar 26", "GD&T for precision assemblies", "L"),
    (23, 9, "Mon Mar 29", "Adjustability, compliance and wiring", "L"),
    (24, 9, "Wed Mar 31", "Testing and failure diagnosis", "L"),
    (None, 9, "Fri Apr 2", "Midterm 2 (Module 2)", "X"),
    (25, 10, "Mon Apr 5", "Mechanisms 1: degrees of freedom and linkages", "L"),
    (26, 10, "Wed Apr 7", "Mechanisms 2: actuator matching", "L"),
    (27, 10, "Fri Apr 9", "Will it work in real life?", "L"),
    (28, 11, "Mon Apr 12", "Shear-force and bending-moment diagrams", "L"),
    (29, 11, "Wed Apr 14", "Bending stress and sizing", "L"),
    (30, 11, "Fri Apr 16", "Deflection and stiffness", "L"),
    (31, 12, "Mon Apr 19", "Studio", "S"),
    (32, 12, "Wed Apr 21", "Final video and report", "L"),
    (33, 12, "Fri Apr 23", "Studio", "S"),
    (34, 13, "Mon Apr 26", "Engineering ethics", "L"),
    (35, 13, "Wed Apr 28", "Final review and wrap-up", "L"),
]

WEEKS = {
    1: {"dates": "Jan 25 to 29", "lab": "Hand tools, measuring and 3D printing", "due": ""},
    2: {"dates": "Feb 1 to 5", "lab": "Basic shop training", "due": ""},
    3: {"dates": "Feb 8 to 12", "lab": "Laser cutter and lathe training; individual chassis prototype", "due": ""},
    4: {"dates": "Feb 15 to 19", "lab": "Chassis comparison, centre-of-gravity experiment, team formation, gearbox lathe work",
        "due": "Quiz 1; Design Review 1 slides (Sun Feb 21)"},
    5: {"dates": "Feb 22 to 26", "lab": "Mill training; Design Review 1: Chassis", "due": "Midterm 1 (Fri Feb 26)"},
    6: {"dates": "Mar 1 to 5", "lab": "Gearbox parts on the mill; wheel CAD", "due": ""},
    7: {"dates": "Mar 8 to 12", "lab": "Screwdriver dissection (prelab); motor characterization",
        "due": "Quiz 2; Design Review 2 slides (Sun Mar 21, end of recess)"},
    8: {"dates": "Mar 22 to 26", "lab": "Gearbox demonstration; Design Review 2: Drivetrain", "due": ""},
    9: {"dates": "Mar 29 to Apr 2", "lab": "CNC wheel mold and cast wheel; bill of materials", "due": "Midterm 2 (Fri Apr 2)"},
    10: {"dates": "Apr 5 to 9", "lab": "Drivetrain demonstration", "due": "Design Review 3 slides (Sun Apr 11)"},
    11: {"dates": "Apr 12 to 16", "lab": "Design Review 3: Mechanism or Revision", "due": "Quiz 3; final CAD and BOM (Sun Apr 18)"},
    12: {"dates": "Apr 19 to 23", "lab": "Final vehicle build", "due": ""},
    13: {"dates": "Apr 26 to 28", "lab": "Final testing and debugging", "due": "Final video; final report and vehicle impound"},
}

# Key idea for each lecture (shown on the week page). Filled in as lectures are prepared.
KEY_IDEAS = {
    1: "ES 51 follows one robot through three modules: chassis, drivetrain and mechanism. Each module teaches you to "
       "communicate a design, make it, and analyse it, and ends in a design review.",
    2: "An orthographic view is what you see looking straight at one face of a part. A 3D part becomes three aligned "
       "views, and one view is rarely enough to tell two parts apart.",
    3: "A section view shows the inside of a part as if it were cut by a plane. Material the plane cuts is hatched; "
       "the arrows on the cutting-plane line show which way you look.",
    4: "No part comes out exactly as drawn. A tolerance says how far off is acceptable, and the way you dimension a part "
       "decides whether small errors stay small or add up.",
    5: "Parametric CAD stores how a part is built, not just its shape. Model with design intent, using constraints, "
       "variables and stable references, so a change in one number updates the part the way you mean.",
    6: "Laser cutting and 3D printing each change your part in a predictable way: the laser removes a kerf, and a print "
       "is weaker across its layers. Measure both once, then design for them.",
    7: "Lathes and mills cut with tools of a real size and shape. Set the spindle speed from the cutting speed and "
       "tool diameter, and design every inside corner, slot and pocket so a real tool can reach it.",
    8: "Good design starts from requirements you can check: what the robot must do, by how much, under which limits. "
       "Generate many concepts, compare them against the requirements, and build quick prototypes to answer questions.",
    9: "A free-body diagram shows every force on a part. A vehicle tips when the vertical line through its centre of "
       "mass passes outside its wheels, so where you put the heavy parts decides how steep a ramp it can climb.",
    10: "Stiffness depends on shape as well as material. A beam's second moment of area I grows with its depth cubed, so "
        "a strip turned on edge is 16 times stiffer. A frame of pinned bars needs triangles: without a diagonal, a "
        "rectangle folds sideways.",
    11: "Locate a part with pins, then hold it with screws. Six contact points (3-2-1) fix a part; a seventh only fights "
        "the others. Use one round hole and one slot pointing at it, and size clearance holes for the spacing error.",
    12: "A DC motor's speed falls in a straight line as its torque rises, from free speed with no load to zero at stall. "
        "Power, torque times speed, is largest halfway, at half the stall torque.",
    13: "A gear pair trades speed for torque: the ratio G multiplies torque and divides speed, and the power stays the same "
        "apart from friction. The fastest climb uses the ratio that puts the motor at about half its stall torque.",
    14: "A moulded part comes out only if its walls taper away from the way it leaves (draft) and nothing hooks behind the "
        "mould wall (an undercut). Make the cavity larger by the material's shrinkage, and cut it with tools that can reach.",
    15: "Two operating points set the total gear ratio: the steepest ramp sets the least ratio that keeps the motor below "
        "half stall, and the top speed sets the most. Choose a ratio in that window, then build it from stages.",
    16: "Gears mesh only at the centre distance m(z1 + z2)/2: closer and they bind, farther and they rattle. A belt sets "
        "its own centre distance from its length, and needs a slot so it can be tensioned.",
    17: "A gear tooth's force leans by the pressure angle: its tangential part F_t = T/r turns the gear, and its radial part "
        "F_t tan 20 degrees pushes the gears apart. Both load the shafts and bearings.",
    18: "A shaft in two bearings with an overhung load is a lever: close bearings carry several times the load and magnify "
        "any play at the tip. Space bearings at least as far apart as the overhang, and check the bearing's rating.",
    20: "Stress is force per unit area, and a part fails when the stress reaches its strength. A hole removes material and "
        "also concentrates the stress at its edges, which matters most for brittle materials such as printed PLA. "
        "A factor of safety covers what you do not know.",
    21: "A stack of parts collects every part's error. Worst case adds all the tolerances; root-sum-square assumes random "
        "errors that partly cancel, and matches what a batch of parts really does. Fits such as H7/g6 set clearance by standard.",
    22: "A position tolerance gives each hole a round zone for its centre. Checked at maximum material condition, a larger "
        "hole earns bonus tolerance, and a functional gauge with pins at the virtual condition checks it in one go.",
    23: "Not every part should be rigid. A flexure moves by bending, with no play or friction; slots and springs make room "
        "for adjustment; and wires that cross a moving joint need a loop and a strain relief.",
    24: "Test like a scientist: predict, change one thing at a time, repeat each test, and look at the evidence before you "
        "fix anything. Where a crack starts and which way it runs usually names the cause.",
    25: "Count a linkage's degrees of freedom with M = 3(n - 1) - 2j: four links and four pins give one, so one motor drives "
        "it all. The Grashof condition s + l <= p + q tells you whether a link can turn all the way round.",
    26: "An actuator must hold its load at the worst point of the motion, with a margin: for a weight on an arm the torque is "
        "m g r cos(theta), largest when the arm is level. Plan on half of the stall torque or less.",
    27: "Real mechanisms meet friction, play and lost power. Friction can hold a slender wedge in place, and two links "
        "pushed just past straight lock a toggle: both let a mechanism hold with no power at all.",
    28: "The supports' reactions balance the loads. The shear force drops at every load, and the bending moment, the area "
        "under the shear-force diagram, peaks where the shear force crosses zero: that is where the beam works hardest.",
    29: "Bending stress is sigma = M c / I: zero on the neutral axis, largest at the faces. Size a beam so the stress at "
        "the largest moment stays below the strength divided by the factor of safety; holes belong where the moment is small.",
    30: "Deflections from separate loads add up (superposition). Supporting a part at both ends makes it 16 times stiffer "
        "than a cantilever of the same length, and depth counts with its cube.",
}

DEMOS = {
    2: {"title": "Six mystery blocks",
        "image": "assets/img/blocks.jpg",
        "caption": "Rendering of the six printed blocks.",
        "text": "Six 3D-printed blocks, numbered underneath. Two of them share a front view, hidden line included, and "
                "two share a top view. Can you tell which view decides each one?",
        "interactive": ("Projection trainer", "interactives/week1_projection_trainer.html",
                        "Unfold the glass box, identify blocks from their views, and pick the right view of a block."),
        "worksheet": ("Worksheet: Reading and drawing views", "assets/worksheets/W1-Views-Classwork.pdf")},
    3: {"title": "A flange split along its section plane",
        "image": "assets/img/flange_open.jpg",
        "caption": "Rendering of the printed flange, opened at section A–A.",
        "text": "A printed flange made in two halves held by magnets. Sketch section A–A first, then open it: the "
                "cut faces carry the hatching and show the bore, counterbore, cross hole and blind holes.",
        "interactive": ("Section view explorer", "interactives/week1_section_explorer.html",
                        "Move a cutting plane through the flange and watch the section view form."),
        "worksheet": ("Worksheet: Seeing inside, section views", "assets/worksheets/W1-Sections-Classwork.pdf")},
    4: {"title": "A fit ladder, two hole strips and a stack of blocks",
        "image": "assets/img/tolerance_kit.jpg",
        "caption": "Rendering of the fit and bearing ladders, pin bar, laser-cut strips and stack-up channel.",
        "text": "Find the first printed hole a 6 mm steel pin slides through, and the hole and bearing bore that give a "
                "press fit: you will use those sizes for the rest of the term. Try two strips whose every dimension is "
                "within \u00b10.2 mm on a bar of pins: only one drops on. Then predict the gap at the end of a stack of "
                "three blocks, by worst case and by root-sum-square.",
        "interactive": ("Tolerance lab", "interactives/week2_tolerance_lab.html",
                        "Fits, chain vs baseline dimensioning, and stack-ups, with a 3D view of the kit that follows your settings."),
        "worksheet": ("Worksheet: Tolerances you can feel", "assets/worksheets/W2-Tolerances-Classwork.pdf")},
    6: {"title": "A kerf comb and two print coupons",
        "image": "assets/img/dfm_kit.jpg",
        "caption": "Rendering of the kerf combs (3 mm acrylic, 6 mm plywood) with their tabs, and coupons printed flat and upright.",
        "text": "Find which drawn slot grips a tab cut from the same sheet, in 3 mm acrylic and in 6 mm plywood, and work "
                "out your laser's kerf for each. Then bend two identical printed bars until one breaks, and see why print "
                "orientation matters.",
        "interactive": ("Laser and print rules", "interactives/week2_laser_print_rules.html",
                        "Turn your kerf measurement into slot and hole sizes, see the comb as cut in 3D, and see why layers matter."),
        "worksheet": ("Worksheet: Designing for the laser and the printer", "assets/worksheets/W2-DFM-Classwork.pdf")},
    7: {"title": "Pockets, slots and a dummy end mill",
        "image": "assets/img/machining_kit.jpg",
        "caption": "Rendering of the printed machining samples and a dummy 6 mm end mill.",
        "text": "Drop a round end mill into a sharp-cornered pocket and a rounded one, and see what it can and cannot cut. "
                "Then decide how to change a slot that is too deep and an undercut no straight tool can reach, and set "
                "the spindle speed and feed for a real cut.",
        "interactive": ("Machining check", "interactives/week3_machining.html",
                        "Speeds and feeds for the mill and lathe, and a corner and reach checker with a 3D pocket and tool."),
        "worksheet": ("Worksheet: Can a real tool make it?", "assets/worksheets/W3-Machining-Classwork.pdf")},
    9: {"title": "A tipping model on a ramp",
        "image": "assets/img/tipping.jpg",
        "caption": "Rendering of the tipping model on the ramp (on sandpaper), with a weight stack high on the mast.",
        "text": "Hang weights on the model's mast, predict the angle at which it tips over backward from its centre of "
                "mass, then raise the ramp and measure the angle at which the front wheels lift. Will it survive the "
                "30\u00b0 Turf Wars ramp?",
        "interactive": ("Tipping on a ramp", "interactives/week3_tipping.html",
                        "Place the weights, tilt the ramp, and watch the model in 3D and the free-body diagram."),
        "worksheet": ("Worksheet: When does it tip?", "assets/worksheets/W3-Tipping-Classwork.pdf")},
    10: {"title": "Beams of equal area, and a frame that folds",
         "image": "assets/img/beams.jpg",
         "caption": "Rendering of the beam test: a printed I-beam clamped at the desk edge, with a load at the tip and a gauge behind it.",
         "text": "Clamp an acrylic strip flat, then on edge, and hang a load on its tip: turned on edge, it takes 16 times the load "
                 "to bend as far. Compare printed beams that all use the same amount of plastic, and an aluminium strip. Then push "
                 "a pinned frame sideways, with and without a diagonal.",
         "interactive": ("Beam stiffness", "interactives/week4_beams.html",
                         "Choose a section and a material; see I, the tip deflection and the stiffness per gram."),
         "extra": [("Racking frame", "interactives/week4_frame.html",
                    "Push a pinned frame and see the force in each bar, with a strip, a string or no diagonal.",
                    "assets/img/frame.jpg")],
         "worksheet": ("Worksheet: Flat, on edge, or aluminium?", "assets/worksheets/W4-Stiffness-Classwork.pdf")},
    11: {"title": "A locating base and six plates",
         "image": "assets/img/locating.jpg",
         "caption": "Rendering of the locating base: one plate against three pins, one on the pin pair, three more beside it.",
         "text": "Push a plate against three pins, then add a fourth and watch it rock. Try four plates on a pair of pins: two "
                 "round holes bind when the spacing is a little off, a hole and a slot fit, unless the slot points the wrong way.",
         "interactive": ("Locating and fastening", "interactives/week4_locating.html",
                         "Pins, holes and slots with the clearances magnified; how far apart two screw holes may be."),
         "worksheet": ("Worksheet: Pins to locate, screws to hold", "assets/worksheets/W4-Locating-Classwork.pdf")},
    12: {"title": "A motor lifting a load",
         "image": "assets/img/motor_lift.jpg",
         "caption": "Rendering of the lift test: a small gearmotor with a printed spool, tied to an arm clamped at the desk edge.",
         "text": "Time a small gearmotor lifting 200 g and then 400 g by half a metre. Two points give the motor's line: its "
                 "free speed, its stall torque, and the load at which it gives the most power.",
         "interactive": ("Motor curve", "interactives/week5_motor.html",
                         "Enter your loads and times; see the fitted torque-speed line and the power curve."),
         "worksheet": ("Worksheet: How much power does a motor give?", "assets/worksheets/W5-Motor-Classwork.pdf")},
    13: {"title": "A gear balance",
         "image": "assets/img/gear_balance.jpg",
         "caption": "Rendering of the gear balance: printed 54- and 18-tooth gears with string drums on a board at the desk edge.",
         "text": "Find the load on the small gear that holds 300 g on the large one, then turn the gears and watch how far each "
                 "load moves. Then choose the ratio that gets a robot up the 30-degree ramp fastest.",
         "interactive": ("Choosing a gear ratio", "interactives/week5_gearing.html",
                         "Climb speed against gear ratio for your robot, motor and ramp."),
         "worksheet": ("Worksheet: Which gear ratio climbs fastest?", "assets/worksheets/W5-Gearing-Classwork.pdf")},
    14: {"title": "Plugs with and without draft, and a split mould",
         "image": "assets/img/moulding.jpg",
         "caption": "Rendering of the draft block with its three plugs, and the split mould with the beaded plug.",
         "text": "Pull three plugs out of their pockets: the one with no draft drags all the way, the tapered ones come free "
                 "after a millimetre or two. A plug with a bead only leaves when the mould splits in two.",
         "interactive": ("Draft and shrinkage", "interactives/week6_moulding.html",
                         "Lift a part out of a mould with or without draft; size the cavity for shrinkage."),
         "worksheet": ("Worksheet: Will it come out of the mould?", "assets/worksheets/W6-Moulding-Classwork.pdf")},
    15: {"title": "The ratio window",
         "image": "assets/img/drivetrain.jpg",
         "caption": "Rendering of one gear stage between a motor and a wheel.",
         "text": "Find the least gear ratio that gets the robot up the ramp without overloading its motors, and the most that "
                 "still reaches its top speed. Then build a ratio in that window from gear stages.",
         "interactive": ("From operating points to a total ratio", "interactives/week6_drivetrain.html",
                         "Set the motor, robot and targets; see the window of ratios that work."),
         "worksheet": ("Worksheet: How much gearing does the robot need?", "assets/worksheets/W6-Drivetrain-Classwork.pdf")},
    16: {"title": "A layout plate for gears and a belt",
         "image": "assets/img/layout.jpg",
         "caption": "Rendering of the layout plate with the gears on the correct holes and a GT2 belt.",
         "text": "Mount the gears on three hole pairs, one correct, one 0.9 mm too close and one 1 mm too far, and feel the "
                 "difference. Then fit a belt on a fixed pair and on a slot.",
         "interactive": ("Laying out gears and belts", "interactives/week6_layout.html",
                         "Centre distance, backlash and belt length for your own stage."),
         "worksheet": ("Worksheet: Where do the holes go?", "assets/worksheets/W6-Layout-Classwork.pdf")},
    17: {"title": "Gears that push apart",
         "image": "assets/img/gear_forces.jpg",
         "caption": "Rendering of the gear-force rig: the pinion hangs in a slot above a locked gear and is pulled by a string.",
         "text": "Lock the large gear and pull the small one's string sideways: the teeth push the pinion up out of mesh. "
                 "Predict the pull from the pressure angle and the pinion's weight, then measure it.",
         "interactive": ("Gear forces", "interactives/week7_gear_forces.html",
                         "Tangential and separating forces for any torque and gear, and the lift-off rig with friction."),
         "worksheet": ("Worksheet: How hard do gears push apart?", "assets/worksheets/W7-GearForces-Classwork.pdf")},
    18: {"title": "Bearings close together and far apart",
         "image": "assets/img/bearings.jpg",
         "caption": "Rendering of two printed housings with 608 bearings, an 8 mm shaft and a load past the outer bearing.",
         "text": "Hang a load past the outer bearing and move the inner one: close together, the bearings carry several times "
                 "the load and the shaft tip wobbles; far apart, both shrink.",
         "interactive": ("Bearing spacing", "interactives/week7_bearings.html",
                         "Bearing loads, tip play, shaft stress and bearing life against spacing."),
         "worksheet": ("Worksheet: Where should the bearings go?", "assets/worksheets/W7-Bearings-Classwork.pdf")},
    20: {"title": "Two strips, one with a hole",
         "image": "assets/img/coupons.jpg",
         "caption": "Rendering of the printed tensile coupons: one plain, one broken at its hole.",
         "text": "Pull two printed strips apart with a luggage scale. The hole removes 40% of the width, but it costs more than "
                 "40% of the strength. Then size a bracket with a factor of safety.",
         "interactive": ("Stress at a hole", "interactives/week8_stress.html",
                         "Stress, stress concentration and the factor of safety for a strip with a hole."),
         "worksheet": ("Worksheet: Why did it break at the hole?", "assets/worksheets/W8-Stress-Classwork.pdf")},
    21: {"title": "The stack-up channel returns",
         "image": "assets/img/tolerance_kit.jpg",
         "caption": "Rendering of the week 2 tolerance kit; the channel and its blocks are at the front.",
         "text": "Every team measures the gap at the end of its channel from week 2. The class's gaps go on one histogram, "
                 "against the worst-case and root-sum-square predictions.",
         "interactive": ("Stack-up with class data", "interactives/week8_stackup.html",
                         "Paste the class's gaps; see them against worst case and RSS."),
         "worksheet": ("Worksheet: Worst case or RSS?", "assets/worksheets/W8-Stackup-Classwork.pdf")},
    22: {"title": "A functional gauge",
         "image": "assets/img/gdt.jpg",
         "caption": "Rendering of the functional gauge with one plate on its pins, and two plates beside it.",
         "text": "Drop four plates onto a gauge whose pins sit at the true positions. Two plates have the same misplaced hole; "
                 "only the one with larger holes passes. That is bonus tolerance.",
         "interactive": ("Position tolerance", "interactives/week8_gdt.html",
                         "The round tolerance zone, MMC, bonus tolerance and the gauge pin size."),
         "worksheet": ("Worksheet: Will the plate pass the gauge?", "assets/worksheets/W8-GDT-Classwork.pdf")},
    23: {"title": "One blade, or two in parallel",
         "image": "assets/img/flexure.jpg",
         "caption": "Rendering of the printed parallel flexure on the desk edge, read on the week 4 gauge.",
         "text": "Hang a load on a single printed blade and on a pair of parallel blades. The pair is about nine times stiffer, "
                 "and its platform moves straight down without tilting: a joint with no play.",
         "interactive": ("Flexures", "interactives/week9_flexure.html",
                         "Blade size and material against stiffness, tilt and stress for one blade or two."),
         "worksheet": ("Worksheet: Stiff one way, free the other", "assets/worksheets/W9-Flexure-Classwork.pdf")},
    24: {"title": "Three brackets, three corners",
         "image": "assets/img/brackets.jpg",
         "caption": "Rendering of the three printed corner brackets: sharp (broken), 2 mm and 5 mm fillets.",
         "text": "Break three brackets that differ only in their inside corner and see where each cracks. Then use the evidence "
                 "to diagnose failures on a robot.",
         "interactive": ("Corners and fault finding", "interactives/week9_brackets.html",
                         "Corner stress with a fillet, and a guide from symptom to test, cause and fix."),
         "worksheet": ("Worksheet: Why did it crack at the corner?", "assets/worksheets/W9-Testing-Classwork.pdf")},
    25: {"title": "A four-bar kit",
         "image": "assets/img/fourbar.jpg",
         "caption": "Rendering of a crank-rocker four-bar built from the laser-cut strips on its base.",
         "text": "Build a four-bar from strips with holes every 10 mm, count its degrees of freedom, and find which link turns "
                 "all the way round. Then measure the rocker's swing on the protractor.",
         "interactive": ("Four-bar linkages", "interactives/week10_fourbar.html",
                         "Change the link lengths; see the Grashof type, the swing and the coupler path."),
         "worksheet": ("Worksheet: Which link goes all the way round?", "assets/worksheets/W10-Linkages-Classwork.pdf")},
    26: {"title": "A servo and its arm",
         "image": "assets/img/servo.jpg",
         "caption": "Rendering of a small servo on its mount, with a load hanging from the arm.",
         "text": "Hang loads at 10 to 50 mm from a small servo's shaft and find the heaviest it can hold level. Then match a "
                 "servo to your mechanism with a margin.",
         "interactive": ("Matching a servo", "interactives/week10_servo.html",
                         "Load, radius and angle against the servo's torque."),
         "worksheet": ("Worksheet: Can the servo lift it?", "assets/worksheets/W10-Servo-Classwork.pdf")},
    27: {"title": "Wedges that hold, and a toggle that locks",
         "image": "assets/img/toggle.jpg",
         "caption": "Rendering of the toggle on its base, with the wedge jaws behind it.",
         "text": "Push four wedges between two jaws and see which stay in. Then press on a toggle's knee and read how hard its "
                 "slider pushes as the links come into line.",
         "interactive": ("Wedges and toggles", "interactives/week10_toggle.html",
                         "Self-locking against friction, and the force gain of a toggle."),
         "worksheet": ("Worksheet: Will it hold without power?", "assets/worksheets/W10-Toggle-Classwork.pdf")},
    28: {"title": "A beam on two kitchen scales",
         "image": "assets/img/beam_scales.jpg",
         "caption": "Rendering of the beam on two support stands, each standing on a kitchen scale.",
         "text": "Each support stands on a kitchen scale, so you can read the reactions directly. Predict them, measure them, "
                 "then draw the shear-force and bending-moment diagrams. A load on the overhang makes one scale read below zero.",
         "interactive": ("Shear and moment diagrams", "interactives/week11_sfd.html",
                         "Put loads anywhere; see the reactions and the shear-force and bending-moment diagrams."),
         "worksheet": ("Worksheet: Where does the beam work hardest?", "assets/worksheets/W11-Diagrams-Classwork.pdf")},
    29: {"title": "Three bars, one hole",
         "image": "assets/img/bars.jpg",
         "caption": "Rendering of the three printed bars; the one with a hole at mid-span has broken there.",
         "text": "Break three printed bars that differ only in where a small hole is. A hole at mid-span costs almost half the "
                 "strength; the same hole near a support costs nothing.",
         "interactive": ("Bending stress", "interactives/week11_bending.html",
                         "Stress along a bar with a hole, and where it breaks first."),
         "worksheet": ("Worksheet: Where will it break?", "assets/worksheets/W11-Bending-Classwork.pdf")},
    30: {"title": "The week 4 cantilever, two loads at once",
         "image": "assets/img/beams.jpg",
         "caption": "Rendering of the week 4 cantilever rig.",
         "text": "Hang one load at the tip and one at the middle of the week 4 cantilever. Predict the tip deflection by adding "
                 "the two effects, then measure it, and size a chassis rail for stiffness.",
         "interactive": ("Deflection by superposition", "interactives/week11_deflection.html",
                         "Two loads on a cantilever: each one's deflection, and the sum."),
         "worksheet": ("Worksheet: Do deflections add up?", "assets/worksheets/W11-Deflection-Classwork.pdf")},
}

# Further resources (curated list carried over from the Fall 2026 teaching team, mapped to Spring 2027 lectures).
LIBRARY = [
    # Engineering drawings
    {"topic": "Engineering drawings", "title": "Understanding Engineering Drawings", "kind": "Video",
     "url": "https://www.youtube.com/watch?v=ht9GwXQMgpo&t=957s", "note": "", "lectures": [2, 3, 4]},
    # GD&T and surface finish
    {"topic": "GD&T and surface finish", "title": "Understanding GD&T", "kind": "Video",
     "url": "https://www.youtube.com/watch?v=G7wnGeR_69k", "note": "Start here: 30 minutes covering the essentials.", "lectures": [22]},
    {"topic": "GD&T and surface finish", "title": "GD&T Basics: symbols", "kind": "Reference",
     "url": "https://www.gdandtbasics.com/gdt-symbols/", "note": "A page for each symbol: definition, use and how it is measured.", "lectures": [22]},
    {"topic": "GD&T and surface finish", "title": "Basics of surface finish", "kind": "Reference",
     "url": "https://www.gdandtbasics.com/basics-of-surface-finish/", "note": "", "lectures": [21]},
    # CAD practice
    {"topic": "Good CAD practice", "title": "How to Avoid 3 Common CAD Sketching Mistakes", "kind": "Article",
     "url": "https://www.onshape.com/en/resource-center/tech-tips/how-to-avoid-3-common-cad-sketching-mistakes",
     "note": "A five-minute read; skim it at least.", "lectures": [5]},
    {"topic": "Good CAD practice", "title": "Multi-Part Part Studios vs. Assemblies in Onshape", "kind": "Article",
     "url": "https://www.onshape.com/en/resource-center/tech-tips/multi-part-studio-vs-assembly",
     "note": "How much should go in one Part Studio?", "lectures": [5, 19]},
    {"topic": "Good CAD practice", "title": "Top-Down Design learning pathway", "kind": "Course",
     "url": "https://learn.onshape.com/learning-paths/top-down-design", "note": "Onshape course on robust CAD practice.", "lectures": [5]},
    {"topic": "Good CAD practice", "title": "Mastering Top-Down Design", "kind": "Video",
     "url": "https://www.onshape.com/en/resource-center/videos/mastering-top-down-design",
     "note": "One webinar instead of the learning pathway.", "lectures": [5]},
    {"topic": "Good CAD practice", "title": "CAD Best Practices (FRC Design)", "kind": "Guide",
     "url": "https://www.frcdesign.org/best-practices/", "note": "From robotics competition teams; also has mechanism guides.", "lectures": [5]},
    # Design process
    {"topic": "Requirements and specifications", "title": "How to Write a Good Requirement (NASA)", "kind": "Guide",
     "url": "https://www.nasa.gov/reference/appendix-c-how-to-write-a-good-requirement/", "note": "Thorough; goes deep.", "lectures": [8]},
    {"topic": "Requirements and specifications", "title": "How to write your engineering requirements document", "kind": "Article",
     "url": "https://kaibrooks.medium.com/how-to-write-your-engineering-requirements-document-with-18-point-template-91ff484eb38c",
     "note": "Shorter, with examples of useful and less useful requirements.", "lectures": [8]},
    # Fabrication
    {"topic": "Prototyping and fabrication", "title": "Building Prototypes (Dan Gelbart)", "kind": "Video series",
     "url": "https://www.youtube.com/watch?v=xMP_AfiNlX4&list=PLSGA1wWSdWaTXNhz_YkoPADUUmF1L5x2F",
     "note": "Classic, very practical fabrication tips that last well beyond ES 51.", "lectures": [6, 7]},
    {"topic": "Prototyping and fabrication", "title": "How Things Are Made", "kind": "Video",
     "url": "https://www.youtube.com/watch?v=Um_g8sQ_p3Y", "note": "", "lectures": [6, 7, 14]},
    # Statics
    {"topic": "Free-body diagrams and stability", "title": "Understanding and Analysing Trusses", "kind": "Video",
     "url": "https://www.youtube.com/watch?v=Hn_iozUo9m4", "note": "Good coverage of trigonometry and the FBD process.", "lectures": [9, 10]},
    {"topic": "Free-body diagrams and stability", "title": "Understanding Friction", "kind": "Video",
     "url": "https://www.youtube.com/watch?v=mx7NYrUXDB0", "note": "", "lectures": [9]},
    {"topic": "Free-body diagrams and stability", "title": "Rigid Body Equilibrium (Engineering Statics, ch. 5)", "kind": "Open textbook",
     "url": "https://engineeringstatics.org/Chapter_05-2.html",
     "note": "Sections 5.1 to 5.4 are most relevant; 5.7 and 5.8 are good practice. A free statics course with interactive problems.",
     "lectures": [9, 27]},
    # Structures and materials
    {"topic": "Structures and materials", "title": "Understanding the Area Moment of Inertia", "kind": "Video",
     "url": "https://www.youtube.com/watch?v=Bls5KnQOWkY", "note": "Why section depth makes a part stiffer, with the maths.", "lectures": [10, 29]},
    {"topic": "Structures and materials", "title": "Understanding Buckling", "kind": "Video",
     "url": "https://www.youtube.com/watch?v=21G7LA2DcGQ&t=595s", "note": "More depth than ES 51 needs, on a fundamental topic.", "lectures": [10]},
    {"topic": "Structures and materials", "title": "An Introduction to Stress and Strain", "kind": "Video",
     "url": "https://www.youtube.com/watch?v=aQf6Q8t1FQE", "note": "", "lectures": [10, 20]},
    {"topic": "Structures and materials", "title": "Understanding Material Strength, Ductility and Toughness", "kind": "Video",
     "url": "https://www.youtube.com/watch?v=WSRqJdT2COE", "note": "", "lectures": [10, 20]},
    # Fastening
    {"topic": "Fastening and joining", "title": "The Incredible Strength of Bolted Joints", "kind": "Video",
     "url": "https://www.youtube.com/watch?v=XLzTB4KLCxU", "note": "", "lectures": [11]},
    # Beams
    {"topic": "Beams", "title": "Understanding Shear Force and Bending Moment Diagrams", "kind": "Video",
     "url": "https://www.youtube.com/watch?v=C-FEVzI8oe8", "note": "", "lectures": [28]},
    {"topic": "Beams", "title": "Understanding Stresses in Beams", "kind": "Video",
     "url": "https://www.youtube.com/watch?v=f08Y39UiC-o", "note": "Predicting stress is the main way to predict failure.", "lectures": [29]},
    {"topic": "Beams", "title": "Understanding the Deflection of Beams", "kind": "Video",
     "url": "https://www.youtube.com/watch?v=MvBqCeZllpQ&list=PLEYqyyrm-hQ3wtF34smyJSAOqUJqnf1ch&index=10&t=5s", "note": "", "lectures": [30]},
    # Motors and gearing
    {"topic": "Motors and gearing", "title": "Understanding motors, episode 1: the physics", "kind": "Video",
     "url": "https://www.youtube.com/watch?v=EHYEQM1sA3o&list=PLaBr_WzeIAixidGwqfcrQlwKZX4RZ2E7D", "note": "", "lectures": [12]},
    {"topic": "Motors and gearing", "title": "How do brushed motors turn? (episode 2)", "kind": "Video",
     "url": "https://www.youtube.com/watch?v=h-fiF28_-Qg&list=PLaBr_WzeIAixidGwqfcrQlwKZX4RZ2E7D&index=2", "note": "", "lectures": [12]},
    {"topic": "Motors and gearing", "title": "How Levers, Pulleys and Gears Work", "kind": "Video",
     "url": "https://www.youtube.com/watch?v=JnYVz1TSmBQ&t=803s", "note": "", "lectures": [13, 16]},
    {"topic": "Motors and gearing", "title": "Spinning Levers: How a Transmission Works (1936)", "kind": "Video",
     "url": "https://www.youtube.com/watch?v=JOLtS4VUcvQ&t=306s", "note": "", "lectures": [13, 16]},
    {"topic": "Motors and gearing", "title": "Around the Corner: How Differential Steering Works (1937)", "kind": "Video",
     "url": "https://youtu.be/yYAw79386WI", "note": "A classic that explains a complicated idea in small steps.", "lectures": [16]},
    # Wiring
    {"topic": "Wiring", "title": "Robot Wiring Guide (FIRST Tech Challenge)", "kind": "Guide",
     "url": "https://ftc-docs.firstinspires.org/en/latest/robot_building/wiring_guide/wiring-guide.html", "note": "", "lectures": [23]},
    # Mechanisms
    {"topic": "Mechanisms", "title": "PMKS+ linkage simulator", "kind": "Tool",
     "url": "https://pmksplus.com/", "note": "Free, no login. Build and animate linkages.", "lectures": [25, 26]},
    {"topic": "Mechanisms", "title": "507 Mechanical Movements", "kind": "Book",
     "url": "https://507movements.com/", "note": "A classic catalogue of mechanisms, animated online.", "lectures": [25, 26]},
    {"topic": "Mechanisms", "title": "507 Mechanical Movements (Harvard Library copy)", "kind": "Book",
     "url": "https://hollis.harvard.edu/discovery/fulldisplay?docid=alma99160247758703941&context=L&vid=01HVD_INST:HVD2",
     "note": "", "lectures": [25]},
    {"topic": "Mechanisms", "title": "Over-centre mechanisms", "kind": "Video",
     "url": "https://www.youtube.com/watch?v=Ia3Iieejyg8",
     "note": "Over-centre latches and four-bar arrangements, with quick, low-cost prototyping.", "lectures": [26]},
    {"topic": "Mechanisms", "title": "LEGO Mangle rack mechanisms", "kind": "Video",
     "url": "https://www.youtube.com/watch?v=LbRijQcFI-4", "note": "One degree of freedom creating complex motion.", "lectures": [26]},
    {"topic": "Mechanisms", "title": "Destroying 28 LEGO Mechanisms", "kind": "Video",
     "url": "https://www.youtube.com/watch?v=NI0rDaEpTvI",
     "note": "A gallery of mechanisms and how they fail. How would you make each one more durable?", "lectures": [27]},
    {"topic": "Mechanisms", "title": "How a Simple Mechanism Brought Down Flight 981", "kind": "Video",
     "url": "https://www.youtube.com/watch?v=2zsBwnZlYRs", "note": "Four-bar linkages in a real design failure.", "lectures": [25, 34]},
    # Ethics
    {"topic": "Engineering ethics", "title": "Space Shuttle Challenger Disaster: Ethics Case Study", "kind": "Video",
     "url": "https://www.youtube.com/watch?v=QbtY_Wl-hYI", "note": "", "lectures": [34]},
    {"topic": "Engineering ethics", "title": "NSPE Code of Ethics for Engineers", "kind": "Reference",
     "url": "https://www.nspe.org/career-growth/ethics/nspe-code-ethics-engineers", "note": "", "lectures": [34]},
]
