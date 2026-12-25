# 🪐 Mars rover

## 🧪 Family trial

Ask when to send STOP so the rover comes to rest beside the rock. Cut one A4 sheet lengthways into two strips 8 cm wide and a leftover of about 5 cm. Glue the strips with a 3 cm overlap to make a track about 56 cm long. Draw the first line 3 cm from the left end and ten more lines 5 cm apart. Number them 0 to 10. Crumple the leftover into the rock and put it beside mark 8.

The rover is one 10 × 8 cm rectangle of thin card with a line 2 cm from every edge. Four 2 cm cuts free the corner tabs. The sides fold down, the tabs turn round the corners and the short walls are glued over them, so every corner is double. Three wheels are drawn on each side and small gaps are cut between them. The middle wheel has a red dot and stands exactly halfway along the rover. The child reads every position there. A drink bottle cap is taped under the middle of the roof as a small weight above that wheel. The mast is a 12 × 2 cm strip folded in half and glued, with a 1 cm foot bent out on each side.

The track and the test are the same for the bare cap. The simpler start moves only the cap, with its middle on the line, before it is taped into the rover.

The child is the controller and a partner or an adult is the driver. The driver says "one, two" and moves the rover one mark, so a step takes 2 seconds. A practice drive from 0 to 10 should take 20 seconds. The controller writes a guess and says STOP as the rover reaches 1. The driver makes five more moves while counting down from five, which stands for the 10 seconds the command travels. Reset to 0 and repeat with STOP at 5. The child then picks a mark from 1 to 5 to stop beside the rock. STOP at 3 hits it. Commands after 5 would run off the track. Keep the track, target, rover, pace and delay fixed. Restart a drive if anyone loses count.

Allow 30 to 50 minutes, about 15 to 30 of them for the track and rover, and CZK 0–10 for paper, card and glue. No purchases are recorded. A child of 7 can do every step alone. An adult watches the work with scissors and can be the driver.

## 📐 Geometry

The [model](scripts/mars_rover.py) joins two 29.7 × 8 cm strips with a 3 cm overlap into a 56.4 cm track and measures 11 marks spaced 5 cm apart. The folded rover is 6 × 4 × 2 cm with a 5 cm mast. It fits at both end marks, stays clear of the lines on either side and leaves 0.4 cm of its own line and the number visible below the middle wheel. The two tabs of each end meet behind the short wall, and a cap 3 cm wide and 1.5 cm high fits under the roof without touching the track. The 3 cm paper rock sits beside mark 8, clear of the track. Five moves in the 10-second delay give stops at marks 6, 8 and 10 for commands at 1, 3 and 5, a displacement of 25 cm after each command. The rover has not been built by hand yet. A physical family trial is needed to check the glued corners, the straightness of the mast, the pace and the instructions. The render shows the starting setup.

## 💡 Science

Signals take time to travel between Earth and Mars. The time varies with distance. This model isolates one-way command travel time and makes it short enough to act out. Earth crews plan runs and send instructions for rovers to execute, which can include onboard driving decisions. The classroom game leaves out return telemetry and autonomy. See [NASA's account of how missions drive a Mars rover](https://www.nasa.gov/podcasts/on-a-mission/how-to-drive-a-mars-rover-s4e8/) and [NASA's explanation of Mars communications delay](https://www.nasa.gov/wp-content/uploads/2024/01/mars-communications-disruption-and-delay.pdf#page=1).

## 🔬 Checked science

- A radio signal between Earth and Mars takes several minutes one way, about 4 to 22 minutes.[^1]
- The delay remains even though the signal travels at the speed of light, because Earth and Mars are far apart.[^2]
- Real rovers are not driven live: the team sends a plan. The card's live STOP command is a game that only isolates the delay, and a real rover would run the plan it already holds.[^3]
- A car travels some way while the driver reacts, before the brake is pressed. The source is a page for truck drivers that defines reaction distance for any vehicle.[^4]

## 📝 Changelog

- **v4.0** — Replace the sliding lid by a folded card rover with drawn wheels and a camera mast, read at its middle wheel. Add two building steps and troubleshooting. Set the time to 35–70 minutes. Redraw the opening, comparison and building pictures.
- **v3.0** — Add a simpler start and a link to *Algorithm on a square grid*. Set the suggested age to 7–12 instead of 7–13. Set the time to 25 minutes instead of 20. Redraw the illustrations in the shared style. Revise the question, steps, supplies, adult guidance and explanation. Update the model dimensions.
- **v2.0** — Add family play and discovery tasks to *Mars rover* and revise the trial instructions.
- **v1.1** — Add checked-science sources and explain why STOP must be sent early.
- **v1.0** — Introduce *Mars rover* with Czech and English instructions, printable illustrations and a 3D assembly model.

[^1]: How to Drive a Mars Rover (On a Mission, season 4, episode 8), NASA. <https://www.nasa.gov/podcasts/on-a-mission/how-to-drive-a-mars-rover-s4e8/>. "It can take anywhere from 4 minutes to 22 minutes just for a one-way light time signal." Fetched 2026-12-15.

[^2]: Mars Communications Disruption and Delay, NASA. <https://www.nasa.gov/wp-content/uploads/2024/01/mars-communications-disruption-and-delay.pdf>. "Communications signals travel at the speed of light in a vacuum". Fetched 2026-12-15.

[^3]: How to Drive a Mars Rover (On a Mission, season 4, episode 8), NASA. <https://www.nasa.gov/podcasts/on-a-mission/how-to-drive-a-mars-rover-s4e8/>. "To make fast progress, we send commands to the rover to execute a drive for an entire Martian day". Fetched 2026-12-24.

[^4]: Stopping Distances, Truck Smart, Utah Department of Transportation. <https://trucksmart.udot.utah.gov/stopping-distances/>. "The distance your vehicle travels while you react is called a reaction distance." Fetched 2026-12-24.
