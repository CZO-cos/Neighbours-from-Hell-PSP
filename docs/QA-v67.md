# v67 verification scope

The code was clean-built independently with PSPSDK; DATA.PSP section SHA-256 25d7bf55aeeb1b44470657a7baa25f4249be47946f643ae47ea6d392db13db90 matches the frozen tested build. Offline local assembly also regenerates all nine new P44 pages byte-for-byte and verifies the full 2,528-file runtime. No private input data or captures are distributed.

A complete controller-input PPSSPP run on the exact immutable v67 assembled EBOOT (SHA-256 77c0ac556122a75dba45e424457663619f9572dbf57c574b0cda41021bbfaf54) achieved actual victorious results across all 17 episodes. Test harnesses used read-only debugger frame scheduling (TAS) to send real controller inputs, not guest memory modifications. All tested results were actual terminal victories; tests do not establish human speedrun timing, hardware performance, or every alternative prank combination.

| Episode | Score / minimum |
|---|---:|
| Tutorial 1 | 100 / 100 |
| Tutorial 2 | 97 / 97 |
| Tutorial 3 | 100 / 100 |
| Peep | 100 / 50 |
| Sofa | 100 / 55 |
| Mail | 61 / 60 |
| Pie | 68 / 65 |
| Piano | 73 / 70 |
| Bath | 81 / 75 |
| Art | 66 / 60 |
| Suntan | 79 / 65 |
| Pig | 71 / 70 |
| Barbecue | 79 / 75 |
| Laundry | 71 / 60 |
| Fitness | 72 / 65 |
| DIY | 73 / 70 |
| Hunter | 75 / 75 |

Tutorial 3 specifically confirms actual source-exact slip 150 frames, followed by the final player door completion before result at frame 2869. No action-asset load failures were observed in the tested paths. Prior corrected reaction chains were independently checked on v66, and v67 changes only the tutorial completion guard.

Known limitations: the exact compiled original HAL is unavailable; Fitness skate motion/window fallout is a source-backed trajectory reconstruction. Some source object states and animations were verified via runtime readback rather than visible pixels. The authored DIY water texture has a faint opaque donor-background boundary; the imported pixels match the local source conversion. Separate Laundry bird fly-in/out behavior and every alternate prank combination have not been independently established. No physical-console performance or playthrough claim.
