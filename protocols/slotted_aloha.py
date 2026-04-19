import random

def simulate(G, simulation_time=10000.0, frame_time=1.0):
    """
    Simulates Slotted ALOHA.
    Time is divided into discrete slots. Nodes can only transmit at slot boundaries.
    Collision occurs if more than 1 frame attempts to transmit in the same slot.
    """
    num_frames = int(G * simulation_time)
    
    if num_frames == 0:
        return 0.0
        
    # Count packets per slot
    slots = {}
    for _ in range(num_frames):
        t = random.uniform(0, simulation_time)
        slot_index = int(t / frame_time)
        slots[slot_index] = slots.get(slot_index, 0) + 1
        
    # A slot is successful if exactly one packet is transmitted
    success_count = sum(1 for count in slots.values() if count == 1)
    
    # Throughput S = successes / simulation_time
    throughput = success_count / (simulation_time / frame_time)
    return throughput
