from flask import Flask, render_template, request, url_for
from utils import simulation, plotting, analysis
import os

app = Flask(__name__)
# Ensure directories exist
os.makedirs('static', exist_ok=True)
os.makedirs('results', exist_ok=True)

@app.route("/", methods=["GET", "POST"])
def index():
    """
    Primary Orchestration Route. 
    Intercepts frontend configuration constraints (G-load limits, Capacities), 
    passes them through OSI logic matrices in `simulation.py`, and triggers rendering variables.
    """
    if request.method == "POST":
        try:
            g_start = float(request.form.get("g_start", 0.1))
            g_end = float(request.form.get("g_end", 3.0))
            step = float(request.form.get("step", 0.1))
            capacity = float(request.form.get("capacity", 100))
            
            if g_start >= g_end or step <= 0:
                raise ValueError("Invalid range or step values.")
            
            # Run simulation
            sim_results = simulation.run_simulations(g_start, g_end, step)
            
            # Plot graph directly to memory
            graph_url = plotting.generate_graph(sim_results)
            
            # Generate Analysis and file
            mapping_results = analysis.analyze_and_map(sim_results, "results/summary.txt")
            
            return render_template("index.html", 
                                   graph_url=graph_url,
                                   mapping_data=mapping_results['mapping_data'],
                                   cheatsheet_data=mapping_results['cheatsheet_data'],
                                   observations=mapping_results['observations'],
                                   last_g=mapping_results['last_g'],
                                   best_high_load=mapping_results['best_high_load'],
                                   worst_efficiency=mapping_results['worst_efficiency'],
                                   g_start=g_start, g_end=g_end, step=step, capacity=capacity)
        except Exception as e:
            return render_template("index.html", error=f"Invalid parameter format: {str(e)}", g_start=0.1, g_end=3.0, step=0.1, capacity=100)

    return render_template("index.html", g_start=0.1, g_end=3.0, step=0.1, capacity=100)

@app.route("/protocol/<protocol_id>")
def protocol_detail(protocol_id):
    # Dictionary routing knowledge to the template
    details = {
        "pure_aloha": {
            "name": "Pure ALOHA",
            "desc": "Developed in the 1970s for a radio network in Hawaii, Pure ALOHA is mathematically the simplest wireless protocol. It operates on exactly one rule: if a node has data to send, it transmits it instantly on the shared channel. There is zero time synchronization and zero listening beforehand. Because of this blind transmission, collisions are extremely common. If two frames overlap even a fraction of a millisecond, both are destroyed. Nodes must wait a pseudo-random backoff time before retrying.",
            "formula": "S = G &times; e<sup>-2G</sup>",
            "peak": "Max S ≈ 18.4% at G = 0.5",
            "diagram": '<div style="margin:1rem 0; padding:1.5rem; background:#161b22; border:1px solid #30363d; border-radius:0.5rem;"><p style="color:#8b949e; margin-bottom:1rem; text-align:center;">Vulnerability Period (2 &times; T<sub>p</sub>)</p><div style="position:relative; height:80px; width:100%; max-width:600px; margin:0 auto; background:rgba(255,255,255,0.05); border-left:2px dashed #8b949e; border-right:2px dashed #8b949e;"><div style="position:absolute; left:20%; top:10px; width:40%; padding:0.25rem 0; background:var(--danger); color:#fff; text-align:center; border-radius:4px; z-index:2; border:1px solid #fff;">Node A Transmits</div><div style="position:absolute; left:45%; top:45px; width:40%; padding:0.25rem 0; background:var(--danger); color:#fff; text-align:center; border-radius:4px; z-index:1; opacity:0.8;">Node B Transmits</div><div style="position:absolute; left:48%; top:25px; font-weight:bold; color:#fff; text-shadow:0 0 5px red; z-index:3; font-size:1.5rem;">💥</div><div style="position:absolute; top:-25px; left:0; width:100%; text-align:center; font-family:monospace; color:#58a6ff;">&larr; Critical Window where overlap destroys A &rarr;</div></div></div>',
            "pros": ["Extremely simple hardware implementation", "No global clock synchronization required", "Highly scalable for bursty, uncoordinated data"],
            "cons": ["Atrociously inefficient under heavy structural load", "Massive overhead due to double vulnerable period (2T)"]
        },
        "slotted_aloha": {
            "name": "Slotted ALOHA",
            "desc": "Slotted ALOHA was designed directly to patch the physical flaw of Pure ALOHA's double vulnerability window. In this network, time is sliced into discrete, globally synchronized slots (exactly the size of one packet transmission time). A node is physically incapable of transmitting freely; it must wait until the exact microsecond the next slot begins. This mathematically cuts the collision probability in half, because packets can now only ever collide perfectly on top of each other, completely eliminating partial 'tail-end' overlaps.",
            "formula": "S = G &times; e<sup>-G</sup>",
            "peak": "Max S ≈ 36.8% at G = 1.0",
            "diagram": '<div style="margin:1rem 0; padding:1.5rem; background:#161b22; border:1px solid #30363d; border-radius:0.5rem;"><p style="color:#8b949e; margin-bottom:1rem; text-align:center;">Synchronized Vulnerability Period (1 &times; T<sub>p</sub>)</p><div style="display:flex; justify-content:center; gap:0px; max-width:600px; margin:0 auto;"><div style="border-right:2px dashed #58a6ff; border-left:2px dashed #58a6ff; padding:1rem; flex:1; text-align:center; position:relative;"><div style="background:var(--primary); padding:0.5rem; color:#fff; border-radius:0.25rem;">Node A</div><span style="display:block; margin-top:0.5rem; color:#8b949e; font-size:0.8rem;">Slot 1 (Success)</span></div><div style="border-right:2px dashed #58a6ff; padding:1rem; flex:1; text-align:center; position:relative;"><div style="background:var(--danger); padding:0.5rem; color:#fff; border-radius:0.25rem; margin-bottom:2px;">Node B</div><div style="background:var(--danger); padding:0.5rem; color:#fff; border-radius:0.25rem;">Node C</div><span style="display:block; margin-top:0.5rem; color:#8b949e; font-size:0.8rem;">Slot 2 (Collision)</span></div><div style="border-right:2px dashed #58a6ff; padding:1rem; flex:1; text-align:center;"><div style="background:var(--primary); padding:0.5rem; color:#fff; border-radius:0.25rem;">Node D</div><span style="display:block; margin-top:0.5rem; color:#8b949e; font-size:0.8rem;">Slot 3 (Success)</span></div></div></div>',
            "pros": ["Doubles the throughput efficiency compared to Pure ALOHA", "Significantly reduces the window of collision vulnerability"],
            "cons": ["Requires all hardware to sync to a master clock", "Performance still collapses into zeroes under extreme load"]
        },
        "csma_cd": {
            "name": "CSMA/CD (Collision Detection)",
            "desc": "Carrier Sense Multiple Access with Collision Detection is the fundamental backbone of classic Wired Ethernet (IEEE 802.3). Unlike ALOHA, nodes possess 'Carrier Sense'—they physically listen to the copper wire. If voltage is detected, they wait. If quiet, they transmit. If two nodes transmit simultaneously, they 'detect' the collision by noticing a sudden spike in wire voltage energy. Under CSMA/CD, they instantly abort the transmission to save time rather than pointlessly finishing a doomed packet.",
            "formula": 'S &approx; <span style="display:inline-block; vertical-align:middle; text-align:center; margin: 0 0.5rem;">1<hr style="border:none; border-top:1px solid currentColor; margin:2px 0;">1 + 5a</span><br><br><span style="font-size:0.85em; color:#8b949e;">where <code>a</code> = Propagation Delay / Frame Transmission Time</span>',
            "peak": "High efficiency near 80-90%+ in optimal wired environments (low a)",
            "diagram": '<div style="margin:1rem 0; padding:1.5rem; background:#161b22; border:1px solid #30363d; border-radius:0.5rem; text-align:center;"><p style="color:#8b949e; margin-bottom:1rem;">Listen → Transmit → Detect</p><div style="display:flex; justify-content:center; align-items:center; gap:1rem;"><div style="text-align:center;"><span style="font-size:1.5rem;">🎧</span><br><span style="font-size:0.8rem; color:#8b949e;">Idle?</span></div><div>&rarr;</div><div style="background:var(--primary); padding:0.5rem 2rem; border-radius:0.25rem; color:#fff;">Transmitting Frame</div><div>&rarr;</div><div style="text-align:center;"><span style="font-size:1.5rem;">⚡</span><br><span style="font-size:0.8rem; color:var(--danger);">Jam & Abort!</span></div></div></div>',
            "pros": ["Astoundingly efficient due to early-abort mechanisms", "'Listen before talk' prevents massive collisions logically"],
            "cons": ["Efficiency drops geometrically if wire length increases", "Physically impossible to implement on radio/wireless networks"]
        },
        "csma_ca": {
            "name": "CSMA/CA (Collision Avoidance)",
            "desc": "Because Wi-Fi (IEEE 802.11) utilizes radio waves instead of wires, a transmitting antenna physically blinds its own receiving antenna, making it literally impossible to detect a collision while talking! CSMA/CA swaps 'Detection' for 'Avoidance'. Even if the channel is idle, nodes execute a mandatory randomized 'backoff timer'. Devices politely count down their timers; whoever hits zero first wins the channel. Because of this proactive random pacing, CSMA/CA rarely crashes.",
            "formula": "",
            "peak": "Highly stable at all loads, locking roughly >50% efficiency indefinitely",
            "diagram": '<div style="margin:1rem 0; padding:1.5rem; background:#161b22; border:1px solid #30363d; border-radius:0.5rem; text-align:center;"><p style="color:#8b949e; margin-bottom:1rem;">Listen → Wait Backoff → Transmit</p><div style="display:flex; justify-content:center; align-items:center; gap:1rem; flex-wrap:wrap;"><div style="text-align:center;"><span style="font-size:1.5rem;">🎧</span><br><span style="font-size:0.8rem; color:#8b949e;">Idle?</span></div><div>&rarr;</div><div style="background:var(--card-border); padding:0.5rem 1rem; border-radius:0.25rem; color:#fff; border:1px solid #8b949e;">Wait Interframe (DIFS)</div><div>&rarr;</div><div style="background:rgba(88,166,255,0.2); padding:0.5rem 1rem; border-radius:0.25rem; color:#58a6ff; border:1px dashed #58a6ff;">Random Backoff</div><div>&rarr;</div><div style="background:var(--primary); padding:0.5rem 2rem; border-radius:0.25rem; color:#fff;">Transmit</div></div></div>',
            "pros": ["Highly resistant to congestion crashes compared to older setups", "Makes wireless radio communication functionally viable"],
            "cons": ["Mandatory backoff waiting makes each frame inherently slower", "Highly vulnerable to the 'Hidden Terminal Problem' geometry"]
        }
    }
    
    if protocol_id not in details:
        return "Protocol not found", 404
        
    return render_template("protocol.html", protocol=details[protocol_id])

if __name__ == "__main__":
    app.run(debug=True, port=5000)
