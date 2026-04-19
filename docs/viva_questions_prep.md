# Viva Questions Preparation (Mapped to CO1 & CO3)

> **CO1**: Understand the fundamentals of data communication, computer network models and protocols across all layers.
> **CO3**: Apply and simulate the functionalities of Data Link layer and Network layer protocols.

### General Concept / Physical Setup (CO1 & CO3)
1. **Q: What is the fundamental difference between Pure ALOHA and Slotted ALOHA physically?**
   *A:* Pure ALOHA allows transmission blindly at any microsecond. Slotted ALOHA organizes network time into rigid, globally synchronized slots, meaning devices can only start transmitting exactly at the beginning of a tick, entirely eliminating partial tail-end collisions. 
   
2. **Q: How does `G` (Offered Load) differ practically from `S` (Throughput) inside our Numpy Arrays?**
   *A:* `G` represents the total volume of frames attempting to cross the wire (both successful and failed data!). `S` represents strictly the successful volume of frames that did not hit a collision. 

3. **Q: Looking at the simulated graph, why does every single protocol eventually bend downwards (except CSMA/CA) as the load increases?**
   *A:* Because as the network becomes saturated, the probability of two devices trying to transmit at the exact same millisecond geometrically explodes. More overlap causes frame destruction, which triggers randomized retransmissions, creating an endless congestion loop that crashes efficiency.

### CSMA Mechanics & Collision Triggers (CO1 & CO3)
4. **Q: Why does CSMA drop sharply under heavy structural load compared to when it's under low load?**
   *A:* Because CSMA protocols rely on "Carrier Sensing" (listening). However, the speed of electricity through copper is finite (Propagation Delay). If Node A transmits, Node B on the other side of the building might listen, think it's quiet, and transmit before Node A's voltage physically reaches it, resulting in a collision anyway!

5. **Q: In your Real-World mapping, you correctly pointed out Wi-Fi uses CSMA/CA. Why can't Wi-Fi routers simply use CSMA/CD?**
   *A:* Collision *Detection* requires the hardware to listen *while* transmitting. Due to the physics of radio waves, transmitting at high power completely blinds the device's own receiving antenna. Thus, Wi-Fi cannot tell a collision happened, so it is mathematically forced to use randomized timers to 'avoid' them proactively.

6. **Q: What is the Vulnerable Period for Pure ALOHA and how does it restrict its Max Throughput to ~18%?**
   *A:* The vulnerable period is $2 \times T_{p}$ (Frame transmission time). A frame is destroyed if someone transmits before it finishes, OR if someone transmitted earlier and is currently running over the top of our start time!

### Analytical Interpretations of the Specific Project (CO3 Application)
7. **Q: According to your project's theoretical calculations, if I gave your simulation a Baseline Capacity of 100 Mbps, how many actual physical Megabits per second would Slotted ALOHA yield?**
   *A:* Because the theoretical peak efficiency maxes at roughly ~36%, an optimal 100 Mbps environment would yield effectively ~36 Mbps of flawless data transfer. 

8. **Q: Explain the Hidden Terminal Problem relative to our CSMA/CA graph stability.**
   *A:* Node A can hear the Router. Node B can hear the Router. But Node A and Node B are physically too far apart to hear each other! CSMA/CA requires nodes to "listen" first. But A can't hear B transmitting to the router. So A transmits, destroying B's packet at the router.

9. **Q: You modeled these using mathematical equations $(S = G e^{-2G})$. Why did you use Python matrices instead of Cisco Packet Tracer?**
   *A:* Packet Tracer is a visual hardware simulator, excellent for configuring routing tables. By utilizing Python and Numpy, we were able to run raw mathematical calculations at lightspeed to plot exact collision boundaries over thousands of micro-variations, giving us perfect deterministic theoretical models!
