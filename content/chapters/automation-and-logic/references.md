# 🔬 Checked science · Automation and logic

## 🔬 conditions

- principle: Automatic doors at shops are mostly activated by mats or overhead sensors, without the user doing anything by hand.[^25] A logical AND is true only if both parts are true, and a logical OR is true as soon as one part is.[^12][^13] Simplified: the second source is about programming language operators; the card uses the same rule for a shop door. The card does not say what the sensor measures, because the source does not either.
- case paper-lock: A light controlled by both a photo sensor and an occupancy sensor stays off in daylight and, when it is dark, follows the occupancy sensor.[^1] Simplified: the source is a guide for parking-structure luminaires, and the card applies the same two-sensor rule to a garden lamp.
- case tap: A tap with an infrared or ultrasonic sensor starts the flow when hands are below the outlet and stops it when they move away.[^20]
- case ticket-rule: An OR condition is true as soon as one of its parts is true.[^13] Simplified: the source is about programming; the zoo gate is the card's own illustration of the rule.

## 🔬 sequence

- principle: A program runs sequential commands in the order listed.[^14] Changing the order of the same commands can change where a floor robot ends up.[^15] The two paths in the picture follow from counting the squares.
- case sock-shoe-order: The commands are carried out one after another.[^14] The same instructions in another order can give another outcome.[^15] What covers the toes follows from which thing goes on last.
- case music-box: A music box has pins on a cylinder that pluck a metal comb.[^2] Simplified: the source shows the pins plucking the comb. That the order of the pins sets the order of the notes follows from the pins being plucked as the cylinder turns.
- case paper-robot: A program runs its commands one after another in the order listed.[^14] Simplified: the robot and its cards are the card's own model of a program.

## 🔬 memory

- principle: A traffic-light controller keeps the current state of the lights in memory,[^26] and transition rules set the next state from the current state and the inputs.[^27] Simplified: a real controller also uses timers and requests from people; the paper wheel shows only the stored place and the step to the next one.
- case traffic-lights: On a traffic light red means stop, green means go if the way is clear, and amber means stop at the stop line.[^16][^17] The number in front that shows which light is on is the card's own paper model.
- case pen: A retractable ballpoint pen is a thing whose state changes over time and that needs memory to hold that state.[^28] Simplified: the pen holds its state in a mechanism, not in a computer.
- case maze-search: A search that marks each vertex as visited does not visit it again.[^5] Simplified: the source is about graph search in a computer program, and a maze is the card's picture of a graph.

## 🔬 sorting-questions

- principle: A search that looks at one half and drops the other cuts the search interval about in half each time.[^4] An AND of two conditions is true only if both are true, whichever is checked first.[^12] Simplified: the first source is about a sorted array; the card's questions split a pile of buttons into two parts that need not be equal.
- case mystery-object: A yes or no answer lets the search continue in only one of two parts.[^4] Simplified: the source is about a sorted array; the guessing game is the card's own illustration.
- case book-page: Binary search looks at the middle of a sorted list and cuts the search interval about in half each time.[^4] Simplified: the source is about a sorted array in a program, and the card applies it to the pages of a book.
- case rolling-sorter: Friction makes a cylinder roll down a slope instead of slipping,[^29] and friction can also hold a thing at rest.[^30] Simplified: on a steep or smooth slope the things that do not roll slide down too; the lab sets a slope on which they stay.

## 🔬 routing

- principle: A railway switch has two rails that move from one side of the track to the other and select the route.[^6]
- case marble-diverter: A fork with a movable part lets one route lead to either of two.[^6] Simplified: the source is about railway points; the tongue in the marble track is the lab's own model, and the card leaves the result as a question.
- case shower: A tub spout diverter stops flow into the tub and redirects it to the showerhead.[^23]
- case luggage: Airports use sortation devices, including pushers, to divert bags from main lines to branch lines, and bags for each flight end up on carts for the aircraft.[^7][^8] Simplified: the source names pushers but does not describe an arm pushing a suitcase onto a side belt.

## 🔬 feedback

- principle: In a toilet cistern the water level rises until the float ball floats, and when the water reaches a certain level it causes the inlet valve to close.[^9][^18] After a flush the float ball drops and opens the inlet valve again.[^10] The card says only that the valve shuts at a certain height, as the source does.
- case float-regulator: As the water level rises, the float ends up floating on the water.[^18] Simplified: the source is a toilet cistern; the trough with two bowls is the card's own model.
- case fridge: An on-off refrigerator controller uses the measured temperature to start the compressor above the upper threshold and stop cooling at the lower threshold.[^24]
- case ball-keeper-tray: By comparing what should happen with what does happen, the senses let the body correct a movement while it goes on.[^31] Unable to verify: no allowed source was found that describes this tray game itself, so the card asks what happens with closed eyes.

[^25]: Chapter 4: Entrances, Doors, and Gates, Guide to the ADA Accessibility Standards, U.S. Access Board. <https://www.access-board.gov/ada/guides/chapter-4-entrances-doors-and-gates/>. "Most are automatically activated by mats or overhead sensors and do not require manual activation by users." Fetched 2026-12-24.

[^12]: 7.2 Programming Language Constructs, Introduction to Computer Science, OpenStax. <https://openstax.org/books/introduction-computer-science/pages/7-2-programming-language-constructs>. "in a && operation, the only way a result of true can be obtained is if both operands are true" Fetched 2026-12-15.

[^13]: 7.2 Programming Language Constructs, Introduction to Computer Science, OpenStax. <https://openstax.org/books/introduction-computer-science/pages/7-2-programming-language-constructs>. "If the operand on the left side of the logical operator || evaluates to true, then the expression is true" Fetched 2026-12-15.

[^1]: Guide to FEMP-Designated Parking Structure Lighting, U.S. Department of Energy. <https://www.energy.gov/sites/prod/files/2014/02/f7/parking_structure_lighting_guide.pdf>. "When daylight is available, the luminaire is off. When it is dark outside, the luminaire is controlled by the occupancy sensor." Fetched 2026-12-15.

[^20]: A Water Conservation Guide for Commercial, Institutional and Industrial Users, New Mexico Office of the State Engineer, "Faucets", p. 37, archived by the U.S. Environmental Protection Agency. <https://www.epa.gov/sites/default/files/2021-01/documents/cii-users-guide.pdf#page=37>. "infrared and ultrasonic sensor faucets— are activated when the user’s hands are placed beneath the faucet; they shut off the water flow" Fetched 2026-12-24.

[^14]: Sequential Execution, CS 310, University of Wisconsin–Madison. <https://pages.cs.wisc.edu/~cs310-1/modules/Programming/Sequential%20and%20Iterative%20Execution/Sequential%20Execution/TopicDiscussion.xhtml>. "Sequential execution means that each command in a program script executes in the order in which it is listed in the program." Fetched 2026-12-15.

[^15]: Same but different, Teach Computing, lesson 2. <https://teachcomputing.org/curriculum/key-stage-1/programming-a-robot-algorithms/same-but-different>. "They will then test these sequences to see how the different orders affect the outcome." Fetched 2026-12-15.

[^2]: Inlaid wood Top Cylinder music box #26239, University Museums, Iowa State University eMuseum. <https://emuseum.its.iastate.edu/objects/11965/inlaid-wood-top-cylinder-music-box-26239>. "These pins directly pluck the comb in the front of the music box." Fetched 2026-12-15.

[^26]: Lecture 4: Finite State Machines and Memory, COMP 102, McGill University, slide 11. <https://www.cs.mcgill.ca/~jpineau/comp102/Lectures/04FiniteStateMachines.pdf>. "Memory = Current state of the light in both directions." Fetched 2026-12-24.

[^27]: Computation Structures, 6.1 Annotated Slides, MIT OpenCourseWare. <https://ocw.mit.edu/courses/6-004-computation-structures-spring-2017/pages/c6/c6s1/>. "There are a set of transition rules, specifying how the next state S-prime is determined from the current state S and the inputs I." Fetched 2026-12-24.

[^16]: Light signals controlling traffic, The Highway Code, GOV.UK. <https://www.gov.uk/guidance/the-highway-code/light-signals-controlling-traffic>. "RED means ‘Stop’." and "GREEN means you may go on if the way is clear." Fetched 2026-12-15.

[^17]: Light signals controlling traffic, The Highway Code, GOV.UK. <https://www.gov.uk/guidance/the-highway-code/light-signals-controlling-traffic>. "AMBER means ‘Stop’ at the stop line." Fetched 2026-12-15.

[^28]: Lecture 4: Finite State Machines and Memory, COMP 102, McGill University, slide 4. <https://www.cs.mcgill.ca/~jpineau/comp102/Lectures/04FiniteStateMachines.pdf>. "Need memory to capture the state of the system at any point in time." Fetched 2026-12-24.

[^5]: 4.1 Undirected Graphs, Algorithms 4th edition, Princeton University. <https://algs4.cs.princeton.edu/41graph/>. "Mark it as having been visited. Visit (recursively) all the vertices that are adjacent to it and that have not yet been marked." Fetched 2026-12-15.

[^4]: 1.1 Programming Model, Algorithms 4th edition, Princeton University. <https://algs4.cs.princeton.edu/11model/>. "the method cuts the interval size about in half, looking at the left half if the key is less than a[mid]" Fetched 2026-12-15.

[^29]: University Physics Volume 1, 11.1 Rolling Motion, OpenStax. <https://openstax.org/books/university-physics-volume-1/pages/11-1-rolling-motion>. "Friction makes the cylinder roll down the plane rather than slip." Fetched 2026-12-24.

[^30]: University Physics Volume 1, 6.2 Friction, OpenStax. <https://openstax.org/books/university-physics-volume-1/pages/6-2-friction>. "When objects are stationary, static friction can act between them" Fetched 2026-12-24.

[^6]: Train derailment at Grayrigg, Cumbria, 23 February 2007, interim report, Rail Accident Investigation Branch. <https://assets.publishing.service.gov.uk/media/547c903840f0b60244000197/IR12007_070226_Grayrigg.pdf>. "Points are used to enable trains to divert or join between two routes." Fetched 2026-12-15.

[^23]: Tub Spout Diverters, p. 36, California Energy Commission. <https://efiling.energy.ca.gov/GetDocument.aspx?DocumentContentId=26649&tn=217523#page=37>. "stop the flow of water into a bathtub and to divert it so that the water discharges through a showerhead." Fetched 2026-12-16.

[^7]: Terminal Planning Guidelines, Aviation Department, Port Authority of New York and New Jersey. <https://www.panynj.gov/content/dam/port-authority/pdfs/-available-engineering-documents/panynj-terminal-planning-guidelines.pdf>. "sortation devices that divert bags from main lines to branch lines, including vertical sortation units (VSU), pushers, tilt-trays" Fetched 2026-12-15.

[^8]: Terminal Planning Guidelines, Aviation Department, Port Authority of New York and New Jersey. <https://www.panynj.gov/content/dam/port-authority/pdfs/-available-engineering-documents/panynj-terminal-planning-guidelines.pdf>. "it is picked from the makeup devices and placed on carts to then be transferred and loaded onto the aircraft" Fetched 2026-12-15.

[^9]: How A Toilet Works, 2.972 course report, MIT. <https://web.mit.edu/2.972/www/reports/toilet/toilet.html>. "it causes the inlet valve to close" Fetched 2026-12-15.

[^18]: How A Toilet Works, 2.972 course report, MIT. <https://web.mit.edu/2.972/www/reports/toilet/toilet.html>. "float ball is floating on the water" Fetched 2026-12-15.

[^10]: How A Toilet Works, 2.972 course report, MIT. <https://web.mit.edu/2.972/www/reports/toilet/toilet.html>. "opening the inlet valve to let more water into the tank" Fetched 2026-12-15.

[^24]: Key Residential Building Equipment Technologies for Control and Grid Support – PART I (Residential), §3.5, Oak Ridge National Laboratory. <https://info.ornl.gov/sites/publications/files/Pub30408.pdf#page=31>. "As the temperature of the refrigerator increases beyond the set point, the thermostat reactivates the relay and starts the compressor." Fetched 2026-12-16.

[^31]: Section 3, Chapter 1, Neuroscience Online, UTHealth Houston. <https://nba.uth.tmc.edu/neuroscience/m/s3/chapter01.html>. "By comparing desired activity with actual activity, sensory feedback allows for corrections in movements as they take place" Fetched 2026-12-24.
