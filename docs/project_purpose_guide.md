# Project Overview & Purpose Guide

This document breaks down the "Why" and "What" of the Network Simulation Dashboard. It is structurally designed to be directly copied into the **Problem Understanding** and **Methodology** sections of your mandatory 8-10 page academic Project Report.

## 1. Problem Statement & Objective
**The Goal:** To apply theoretical concepts of computer networks in solving real-world problems through design, simulation, and analysis.

**The Specific Problem:** Analyzing which multiple-access protocol is mathematically optimal for handling traffic in a highly congested network environment (e.g., a massive Wi-Fi node in a busy shopping mall). 

When hundreds of devices (phones, IoT sensors, laptops) attempt to transmit data rapidly over a shared medium (radio waves or a single copper wire), collisions occur. Our objective is to simulate standard Medium Access protocols (Pure ALOHA, Slotted ALOHA, CSMA/CD, and CSMA/CA) against varied mathematical loads to empirically prove which method survives under stress.

---

## 2. Methodology & Simulation Implementation

### Why Python?
Unlike packet sniffers (Wireshark) or hardware simulators (Cisco Packet Tracer), we chose to build a native **Python-based Mathematics Simulator**. This allows us to rapidly inject custom traffic load curves (`G`) computationally without needing to build thousands of dummy network nodes in NS3. 

1. **Backend Computation (Numpy):** We use Numpy vectorization to fire arrays of simulated load requests (`G = 0.1 to 3.0`) through the exact theoretical collision probability algorithms (Markov Chains, Poisson distributions) that govern OSI Layer 2 protocols.
2. **Dynamic Comparison:** As `G` scales (representing more aggressive congestion), the simulator records the resulting "Successful Throughput" (`S`) and visualizes the curve decay to find the 'peak efficiency' breakpoint.

### The Protocols Evaluated
*   **Pure ALOHA:** The baseline. Devices blindly transmit. Any structural overlap destroys packets universally. 
*   **Slotted ALOHA:** We simulate absolute GPS clock synchronization. Devices wait for a designated time-block.
*   **CSMA/CD:** Wired Collision Detection. The simulator mimics early-abort mechanisms, yielding high initial yields that plummet radially as wire-length propagation delays compound.
*   **CSMA/CA:** Wireless Collision Avoidance. The simulator accurately graphs its ability to enforce random backoff timers (DIFS), maintaining a flatline >50% throughput curve indefinitely even when $G > 2.0$.

---

## 3. Real-World Findings & Conclusion
If modeling a *Busy Mall Wi-Fi Network*, the simulation objectively proves that **Pure ALOHA**, **Slotted ALOHA**, and **CSMA/CD** all trend towards $0\%$ efficiency at high congestion points. 

Because Wi-Fi mediums cannot physically 'detect' collisions (the transmitting antenna blinds the receiving antenna), the mandatory waiting timers engineered into **CSMA/CA (802.11)** make it the only mathematically stable protocol under mass congestion. 
