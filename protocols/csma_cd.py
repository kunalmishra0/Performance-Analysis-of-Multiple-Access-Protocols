import random
import heapq

def simulate(G, simulation_time=10000.0, frame_time=1.0):
    """
    Simulates CSMA/CD.
    Nodes sense the channel. If busy, they defer.
    If idle, they transmit. Collsion is detected if multiple nodes 
    transmit within propagation delay. Transmitters then stop and backoff.
    """
    prop_delay = 0.05
    num_frames = int(G * simulation_time)
    
    if num_frames == 0:
        return 0.0
        
    # Event queue: priority queue based on event time
    # Events format: (time, packet_id)
    events = []
    for i in range(num_frames):
        heapq.heappush(events, (random.uniform(0, simulation_time), i))
        
    t_end = 0       # Time until which the channel is busy and propagation effects vanish
    t_start = 0     # Start time of current ongoing transmission
    
    success_count = 0
    attempt_count = 0
    
    while events:
        t, packet_id = heapq.heappop(events)
        
        if t >= simulation_time:
            continue
            
        attempt_count += 1
            
        # Sense channel
        channel_busy = False
        # The channel is sensed busy if someone started transmitting > prop_delay ago
        if t > t_start + prop_delay and t < t_end:
            channel_busy = True
            
        if channel_busy:
            # Sensed busy: persistent defer to t_end + small random backoff
            heapq.heappush(events, (t_end + random.uniform(0.1, 1.5), packet_id))
        else:
            # Sensed idle: transmit
            t_tx = t
            t_start = t_tx
            
            # Find any other packets that transmit within prop_delay (which will cause collision)
            colliding_nodes = [packet_id]
            colliding_times = [t_tx]
            
            while events and events[0][0] <= t_tx + prop_delay:
                tc, ic = heapq.heappop(events)
                colliding_nodes.append(ic)
                colliding_times.append(tc)
                
            if len(colliding_nodes) == 1:
                # Success
                t_end = t_tx + frame_time
                success_count += 1
            else:
                # Collision detected!
                # Everyone stops shortly after the last colliding packet starts + prop delay
                # Transmission aborted prematurely, saving channel time
                last_tx_time = max(colliding_times)
                t_end = last_tx_time + prop_delay + 0.1 # Small jam signal
                
                # Backoff and retransmit later
                for n_idx, ic in enumerate(colliding_nodes):
                    # Exponential or random backoff
                    new_time = t_end + random.uniform(1.0, 5.0) 
                    heapq.heappush(events, (new_time, ic))
                    
    # The true throughput is successful frames delivered over simulation time
    return success_count / simulation_time
