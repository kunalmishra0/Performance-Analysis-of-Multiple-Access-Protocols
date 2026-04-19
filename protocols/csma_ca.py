import random
import heapq

def simulate(G, simulation_time=10000.0, frame_time=1.0):
    """
    Simulates CSMA/CA.
    Nodes wait for channel to be idle. Even if idle, they wait a random backoff
    before transmitting (Collision Avoidance). Once transmitting, they cannot detect
    collisions, so they transmit for the full frame_time regardless of overlap.
    """
    prop_delay = 0.05
    num_frames = int(G * simulation_time)
    
    if num_frames == 0:
        return 0.0
        
    # Queue format: (time, packet_id)
    events = []
    for i in range(num_frames):
        # Initial CA backoff: even if idle initially, we add some backoff
        arrival_t = random.uniform(0, simulation_time)
        heapq.heappush(events, (arrival_t + random.uniform(0, 1), i))
        
    t_end = 0       
    t_start = 0     
    
    success_count = 0
    
    while events:
        t, packet_id = heapq.heappop(events)
        
        if t >= simulation_time:
            continue
            
        # Sense channel
        channel_busy = False
        if t > t_start + prop_delay and t < t_end:
            channel_busy = True
            
        if channel_busy:
            # Sensed busy: wait until t_end, then wait a random backoff (Collision Avoidance)
            heapq.heappush(events, (t_end + random.uniform(0.1, 2.0), packet_id))
        else:
            # Sensed idle: begin transmission immediately
            # (Note: the backoff has already been inherently added when we deferred or originated)
            t_tx = t
            t_start = t_tx
            
            # Find any other packets that transmit within prop_delay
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
                # Collision!
                # Unaware of collision, full frame is consumed wasting the channel capacity fully
                last_tx_time = max(colliding_times)
                t_end = last_tx_time + frame_time
                
                # Reschedule packets
                for ic in colliding_nodes:
                    # New random backoff
                    new_time = t_end + random.uniform(1.0, 5.0) 
                    heapq.heappush(events, (new_time, ic))
                    
    return success_count / simulation_time
