# 🧰 Reaching grabber

Keep the same hand position and cup while testing three cup distances. The drawing and sheet carry the same cut and pivot coordinates as the model. *Mechanical hand* tests how a tendon bends a finger. This guide compares where a remote jaw can reach after a single pull.

## 📐 Geometry

The [model](scripts/grabber.py) checks that the mirrored links close both jaws through a 7 mm pull. At 50 and 51 cm from the tube's back, the unloaded jaw gap is 7.60 cm open and 6.39 cm and 6.24 cm at the stroke limit respectively. The 6.5 cm nominal cup cross-section thus has room to enter. The 56 cm cup sits 1.04 cm clear of the closest closed inner jaw edge in the model. The linkage clears the rear of the cup when the near settings are used. The lower card plate extends into the tube for 2.50 cm. Adjust the front stop towards its bridge if the paper cup creases. Use the same stopper adjustment and same spot beneath the rim for all trials.

This is a geometry record. The model omits fastening deformation and holding force. Physical tests of the string sliding through the tube, the return band's tension, tape retention, pin play and lifting without crushing are pending. A correctly sized empty paper cup is the only specified load. No child trial or physical print calibration has been completed.

## 🧰 Supplies and safety

Reuse a 38 cm cardboard tube and stiff packaging card. Estimate CZK 50–150 for the tube, fasteners, paper cup and tape if needed. An adult cuts over a mat, pierces holes, splits and tapes the pin legs and assists with the first adjustment. Stop if tape or pins loosen. Keep fingers out of the jaws and the string away from the neck. Use a short pull tab instead of a string loop.

## 🔬 Checked science

- A drawbar guided along a straight path can drive two linked jaws together through symmetric pivot motion.[^1]
- Long-handled grabbers can lift dropped objects by closing a claw remotely.[^2]

## 📝 Changelog

- **v2.0** — Add family play and discovery tasks to *Reaching grabber* and revise the trial instructions.
- **v1.0** — Introduce *Reaching grabber* as a Czech and English construction guide with illustrations, a checked 3D model.

[^1]: 03.4 Kinematic Analysis, Robot Mechanism Design, University of Texas at Austin. <https://cloud.wikis.utexas.edu/wiki/spaces/RMD/pages/666960213/03.4%2BKinematic%2BAnalysis>. "its motion is then transmitted to the symmetric finger linkage, producing coordinated opening and closing of the claw." Fetched 2026-12-20.

[^2]: Assistive Devices for Daily Living, Stanford University. <https://parkinsonsblog.stanford.edu/2022/06/assistive-devices-for-daily-living-webinar-notes/>. "Pulling the trigger causes the claw on the end of the device to close, allowing you to pick up things" Fetched 2026-12-20.
