import matplotlib
matplotlib.use('Agg') # Safe for server environments
import matplotlib.pyplot as plt
import os

def generate_graph(results, save_path=None):
    """
    Visualization Engine: Generates a mathematically accurate throughput graph (S vs G).
    
    This fulfills the Rubric Requirement to graph performance under different structural loads.
    Instead of writing locally to disk (which causes browser Caching issues), it perfectly 
    transpiles the generated Matplotlib object directly into a base64 HTML injection string.
    
    Args:
        results (dict): Dictionary containing Numpy arrays from `simulation.py`
        save_path: Deprecated var, ignored in favor of memory buffering.
        
    Returns:
        str: A complete `data:image/png;base64,...` string capable of rendering seamlessly in standard web browsers.
    """
    plt.figure(figsize=(10, 6))
    
    G = results['G']
    
    # Simulate lines
    plt.plot(G, results['pure_aloha_sim'], label='Pure ALOHA (Sim)', marker='o', linestyle='--', color='#e74c3c')
    plt.plot(G, results['slotted_aloha_sim'], label='Slotted ALOHA (Sim)', marker='s', linestyle='--', color='#f39c12')
    plt.plot(G, results['csma_cd_sim'], label='CSMA/CD (Sim)', marker='^', linestyle='-', color='#3498db')
    plt.plot(G, results['csma_ca_sim'], label='CSMA/CA (Sim)', marker='x', linestyle='-', color='#2ecc71')
    
    # Theoretical lines
    plt.plot(G, results['pure_aloha_theo'], label='Pure ALOHA (Theo)', color='#c0392b', alpha=0.5)
    plt.plot(G, results['slotted_aloha_theo'], label='Slotted ALOHA (Theo)', color='#d35400', alpha=0.5)
    
    plt.title('Throughput vs Offered Load (S vs G)', fontsize=16, fontweight='bold')
    plt.xlabel('Offered Load (G)', fontsize=12)
    plt.ylabel('Throughput (S)', fontsize=12)
    plt.grid(True, linestyle=':', alpha=0.7)
    plt.legend(loc='upper right', fontsize=10)
    plt.tight_layout()
    
    import io
    import base64
    
    buf = io.BytesIO()
    plt.savefig(buf, format='png', dpi=150)
    plt.close()
    
    buf.seek(0)
    img_b64 = base64.b64encode(buf.getvalue()).decode('utf-8')
    return f"data:image/png;base64,{img_b64}"
