import random

def simulate(G, simulation_time=10000.0, frame_time=1.0):
    """
    Simulates Pure ALOHA.
    Nodes transmit at any time. A collision occurs if any two frames overlap in time.
    Vulnerable period = 2 * frame_time.
    """
    # Number of frames generated follows G * simulation_time
    num_frames = int(G * simulation_time)
    
    if num_frames == 0:
        return 0.0
        
    # Arrival times are uniformly distributed across simulation_time
    arrival_times = [random.uniform(0, simulation_time) for _ in range(num_frames)]
    arrival_times.sort()
    
    success_count = 0
    
    for i in range(num_frames):
        t = arrival_times[i]
        collision = False
        
        # Check previous frame overlap
        if i > 0 and (t - arrival_times[i-1]) < frame_time:
            collision = True
            
        # Check next frame overlap
        if i < num_frames - 1 and (arrival_times[i+1] - t) < frame_time:
            collision = True
            
        if not collision:
            success_count += 1
            
    # Throughput S = successes / simulation_time
    # Since each frame is 1 unit of time, we just divide by simulation_time
    throughput = success_count / simulation_time
    return throughput
