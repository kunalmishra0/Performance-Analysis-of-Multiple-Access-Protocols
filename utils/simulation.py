import numpy as np
from protocols import pure_aloha, slotted_aloha, csma_cd, csma_ca

def run_simulations(G_start, G_end, step, simulation_time=300.0, frame_time=1.0):
    """
    Core Execution Engine: Maps mathematical models against logical Python matrices.
    
    Args:
        G_start, G_end, step (float): Defines the boundaries of the Offered Load (G) to test.
        simulation_time (float): The arbitrary duration window given to the simulation.
        frame_time (float): The default length (Tp) of a single frame transmission.
        
    Returns:
        dict: A comprehensive dictionary holding populated Numpy arrays mapping the 'S' coordinates mapped iteratively against the generated 'G' array.
    """
    # Generate Numpy array, using step/2 to securely capture the upper bound against float anomalies
    G_values = np.arange(G_start, G_end + step/2, step)
    
    results = {
        'G': G_values.tolist(),
        'pure_aloha_sim': [],
        'pure_aloha_theo': [],
        'slotted_aloha_sim': [],
        'slotted_aloha_theo': [],
        'csma_cd_sim': [],
        'csma_ca_sim': []
    }
    
    for g in G_values:
        # Edge case handler: If Network Load parameter is strictly 0, logically nothing transfers.
        if g <= 0:
            for key in results.keys():
                if key != 'G':
                    results[key].append(0.0)
            continue
            
        # [1] Pure ALOHA - Calculate empirical sim array & structural math boundary
        p_sim = pure_aloha.simulate(g, simulation_time, frame_time)
        p_theo = g * np.exp(-2 * g) # CO3 Mapping: Theoretical Yield S = G * e^(-2G)
        results['pure_aloha_sim'].append(p_sim)
        results['pure_aloha_theo'].append(p_theo)
        
        # [2] Slotted ALOHA - Calculate empirical sim array & structural math boundary
        s_sim = slotted_aloha.simulate(g, simulation_time, frame_time)
        s_theo = g * np.exp(-g) # CO3 Mapping: S = G * e^(-G) (Efficiency doubled)
        results['slotted_aloha_sim'].append(s_sim)
        results['slotted_aloha_theo'].append(s_theo)
        
        # [3] CSMA/CD - Simulates physical wire listen/abort thresholds natively
        cd_sim = csma_cd.simulate(g, simulation_time, frame_time)
        results['csma_cd_sim'].append(cd_sim)
        
        # [4] CSMA/CA - Simulates Radio-based Random Backoff limits 
        ca_sim = csma_ca.simulate(g, simulation_time, frame_time)
        results['csma_ca_sim'].append(ca_sim)
        
    return results
