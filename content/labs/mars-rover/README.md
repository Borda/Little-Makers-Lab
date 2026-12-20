# 🪐 Mars rover

## 🧪 Family trial

Ask when to send the same stop command so the lid comes to rest beside the rock. Set a 55 × 6 cm paper strip on a clear indoor table. Leave about 2.5 cm before mark 0 and add marks every 5 cm through mark 10. Set a crumpled paper rock beside mark 8 and centre the lid on 0. A partner moves the lid to the next mark every 2 seconds after start. Give the first STOP command right after the lid reaches 1. Count five more moves under the same clock, so the partner makes the last move as 10 seconds end and then stops. Reset to 0 and issue the next STOP commands just after the lid reaches 3 and 5. Keep the track, target, lid, pace and delay fixed. Record the stopping mark and compare it with the target. Restart a trial if a beat is missed.

The paper rock and tabletop setup avoid carrying stones and work indoors. Allow about 20 minutes and CZK 0–10 for reused paper and optional tape to join scraps. A borrowed ruler, lid and clock or counting aloud require no purchase. No purchases are recorded.

## 📐 Geometry

The [model](scripts/mars_rover.py) measures 11 marks spaced 5 cm apart on a 55 × 6 cm track. A 4 cm lid fits at both ends. The 3 cm paper rock sits beside mark 8, clear of the track. Five moves in the 10-second delay give stops at marks 6, 8 and 10 and a model displacement of 25 cm after each command. A physical family trial is needed to check the cadence and instructions. The render shows the starting setup.

## 💡 Science

Signals take time to travel between Earth and Mars. The time varies with distance. This model isolates one-way command travel time and makes it short enough to act out. Earth crews plan runs and send instructions for rovers to execute, which can include onboard driving decisions. The classroom game leaves out return telemetry and autonomy. See [NASA's account of how missions drive a Mars rover](https://www.nasa.gov/podcasts/on-a-mission/how-to-drive-a-mars-rover-s4e8/) and [NASA's explanation of Mars communications delay](https://www.nasa.gov/wp-content/uploads/2024/01/mars-communications-disruption-and-delay.pdf#page=1).

## 🔬 Checked science

- A radio signal between Earth and Mars takes several minutes one way, about 4 to 22 minutes.[^1]
- The delay remains even though the signal travels at the speed of light, because Earth and Mars are far apart.[^2]
- Real rovers are not driven live: the team sends a plan. The card's live STOP command is a game that only isolates the delay, and a real rover would run the plan it already holds.[^3]
- A car keeps rolling after the driver starts to brake, so it stops past the spot where the pedal was pressed. The source is a page for truck drivers that defines braking distance for any vehicle.[^4]

## 📝 Changelog

- **v2.0** — Add family play and discovery tasks to *Mars rover* and revise the trial instructions.
- **v1.1** — Add checked-science sources and explain why STOP must be sent early.
- **v1.0** — Introduce *Mars rover* with Czech and English instructions, printable illustrations and a 3D assembly model.

[^1]: How to Drive a Mars Rover (On a Mission, season 4, episode 8), NASA. <https://www.nasa.gov/podcasts/on-a-mission/how-to-drive-a-mars-rover-s4e8/>. "It can take anywhere from 4 minutes to 22 minutes just for a one-way light time signal." Fetched 2026-12-15.

[^2]: Mars Communications Disruption and Delay, NASA. <https://www.nasa.gov/wp-content/uploads/2024/01/mars-communications-disruption-and-delay.pdf>. "Communications signals travel at the speed of light in a vacuum". Fetched 2026-12-15.

[^3]: How to Drive a Mars Rover (On a Mission, season 4, episode 8), NASA. <https://www.nasa.gov/podcasts/on-a-mission/how-to-drive-a-mars-rover-s4e8/>. "Because Earth is so far from Mars, we don’t actually drive the rovers in real time." Fetched 2026-12-15.

[^4]: Stopping Distances, Truck Smart, Utah Department of Transportation. <https://trucksmart.udot.utah.gov/stopping-distances/>. "The distance a vehicle travels from the time a driver begins pressing on the brake pedal until the vehicle comes to a stop." Fetched 2026-12-15.
