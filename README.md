# Quantum Telescope Entanglement Cost

**How can two telescopes learn when a photon arrived without learning which telescope received it?** A single Bell pair handles four possible arrival times. Five Bell pairs handle 1,024. These statements assume one photon in the block and allow the stations to exchange classical messages while their quantum memories are still coherent.

Split the time label into two digits. The station that received the photon keeps one and teleports the other. Both stations run a coherent local operation so the messages reveal no information about the direction. The [receiver proof](science/receiver.md) shows why the path state survives separately for every message pair.

| Task for one photon in $`M`$ bins | Minimum shared maximally entangled rank |
| --- | --- |
| Read the phase sign with one-way communication | $`M`$ |
| Read the phase sign with two-way communication | $`\lceil\sqrt M\rceil`$ |
| Report the bin and retain the path qubit with two-way communication | $`\lceil\sqrt M\rceil`$ |

## Purpose and contact

This repository serves as a record of the work and a guide for the author’s self-directed learning. For discussion or potential collaboration, please contact Ruge Lin at [gogoko699@gmail.com](mailto:gogoko699@gmail.com).
