from pathlib import Path
from html import escape
P=Path(__file__).parent
projects=[
("neuristors","Modelling artificial neurons with VO₂","Semiconductors · Research","Prof. Yoav Kalcheim’s Lab · Technion","I use mathematical models to study how vanadium dioxide devices mimic the electrical activity of neurons.","Neuromorphic computing explores new ways of building computers inspired by the behaviour of biological neurons.\n\nVanadium dioxide (VO₂) is a particularly interesting material because its electrical resistance changes dramatically with temperature. Under certain conditions, devices made from this material can produce electrical oscillations that resemble aspects of neuronal activity.\n\nAt Prof. Yoav Kalcheim’s Lab, I develop mathematical and computational models to understand how the electrical and thermal behaviour of these devices interact, comparing model predictions with experimental measurements.\n\nThis research is ongoing, and we hope to publish our findings in a scientific paper.",None,None),
("robotics","Reliable robotic manipulation","Robotics · Independent project","Independent project","I built a simulated UR5e that sorts objects into stacks by colour, verifies its placements and detects failed insertion attempts.","The Python implementation uses Cartesian feedback, kinematics, task logic and MuJoCo physics. The recorded sorting and insertion scenarios are documented in the public repository.",None,"https://github.com/gabebere/UR5e-autonomous-robot-automation"),
("thermal-pinn","An adaptive digital twin for rocket-wall temperatures","Thermal engineering · Technion","Applied Machine Learning for Science and Engineering","We built a physics-informed neural network that estimates the temperature throughout a rocket-engine wall using just four simulated temperature sensors.","",None,"https://github.com/gabebere/adaptive-thermal-pinn-final-project"),
("electronics-cooling","Cooling a PCB in direct sunlight","Thermal engineering · Technion","Thermal Cooling and Management of Electronic Components","We designed and simulated two cooling configurations for a communications PCB, reducing the temperature of its limiting component by 37°C in the sealed design.","",None,"https://github.com/gabebere/pcb-thermal-design"),
("gimbal","Designing a professional smartphone gimbal","Mechanical design · Technion","Mechanical Design for Manufacturing · Technion","We designed a two-handed, three-axis smartphone gimbal in SolidWorks, from the adjustable phone grip to the motor arms, enclosure and manufacturing documentation.","",None,None),
("truck-trailer","Autonomous truck and trailer docking","Robotics · Independent project","Independent project with Adam Vaughan","We built a simulated truck that plans its route, controls its own steering and pedals, and corrects its alignment to reverse into a loading bay.","",None,"https://github.com/gabebere/autonomous-truck-trailer"),
("p300","Understanding a P300 brain-computer interface","Signal processing · Technion","Signal Processing · Technion","We analysed real EEG recordings to understand how a person’s attention to a letter appears in brain signals, comparing averaging, spectral analysis and dimensionality reduction.","",None,None),
]
# Curated project-specific capabilities. Avoid duplicating generic tools across entries.
project_skills={
    "p300": ["Python", "SciPy", "Digital filtering", "EEG signal processing", "Spectral analysis", "PCA"],
    "gimbal": ["SolidWorks", "Design for manufacturing", "GD&T", "Assembly design", "Bills of materials"],
    "neuristors": ["Python", "NumPy", "SciPy", "Matplotlib", "Numerical optimisation"],
    "robotics": ["MuJoCo", "Robot kinematics", "Feedback control", "Computer vision", "State machines"],
    "truck-trailer": ["Hybrid A*", "Nonlinear MPC", "LQR", "CasADi", "System identification", "OpenCV"],
    "thermal-pinn": ["PyTorch", "DeepXDE", "Neural network training", "Finite-difference methods"],
    "electronics-cooling": ["ANSYS Icepak", "SolidWorks", "CFD", "Thermal resistance networks", "Fan sizing"],
}
def shell(title,current,body,prefix=""):
    nav=''.join(f'<a href="{prefix}{url}"'+(' aria-current="page"' if current==label else '')+f'>{label}</a>' for label,url in [('Home','index.html'),('Work','work.html'),('CV &amp; Socials','cv.html')])
    return f'''<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="description" content="Gabriel Berezovsky — mechanical engineering, robotics and computational modelling."><title>{escape(title)} — Gabriel Berezovsky</title><script src="{prefix}theme.js"></script><link rel="stylesheet" href="{prefix}styles.css"></head><body><div class="site"><header class="header"><a class="brand" href="{prefix}index.html" aria-label="Home">Gabriel Berezovsky</a><nav class="nav" aria-label="Main navigation">{nav}</nav></header><main>{body}</main><footer class="footer"><span>Gabriel Berezovsky</span><div class="footer-right"><a class="text-link" href="https://github.com/gabebere">GitHub ↗</a><button class="theme" type="button" data-theme-button>Appearance: system</button></div></footer></div></body></html>'''
def art(p,prefix="",detail=False):
    if not p[6]:return ""
    cls="robot" if p[0]=="robotics" else "contain"
    if detail: cls+=" original"
    alt={"robotics":"UR5e on a circular table with four completed colour-sorted stacks","gimbal":"SolidWorks render of the complete two-handed smartphone gimbal"}.get(p[0],"Thermal model validation plots")
    return f'<div class="art {cls}"><img src="{prefix}assets/{p[6]}" alt="{alt}" loading="lazy"></div>'
def card(p):
    return f'<a class="project-card{"" if p[6] else " plain"}" href="projects/{p[0]}.html">{art(p)}<div class="project-info"><h3>{p[1]}</h3><span class="arrow" aria-hidden="true">↗</span></div><p class="meta">{p[2]}</p></a>'
home='<article class="home-page"><section class="home-intro"><h1 class="visually-hidden">Gabriel Berezovsky</h1><div class="portrait-story"><figure class="portrait-frame grain"><img src="assets/portrait.webp" alt="Gabriel Berezovsky" width="886" height="886" fetchpriority="high"></figure><div class="intro-copy"><p class="intro-role">Hi, nice to meet you!</p><p>I moved from Brazil to Israel in 2022 to study at the Technion, where I earned my degree in mechanical engineering.</p><p>I’m particularly interested in semiconductors, robotics and unconventional computing. I enjoy using mathematical models and experiments to understand how physical systems behave.</p><p class="intro-link"><a class="text-link" href="work.html">Some of my work ↗</a></p></div></div></section></article>'
(P/'index.html').write_text(shell("Home","Home",home))
groups=[("Semiconductors & thermal engineering",[0,2,3]),("Robotics & control",[1,5]),("Mechanical design",[4]),("Signal processing",[6])]
work='<div class="work-page"><h1 class="visually-hidden">Work</h1><section class="work-intro"><div class="portrait-story"><figure class="portrait-frame grain work-print"><img src="assets/lab.webp" alt="Gabriel working with laboratory testing equipment" fetchpriority="high"></figure><div class="intro-copy"><p class="intro-role">Some of my work</p><p>Here are some of the projects I’ve enjoyed working on over the past few years. Some are personal projects, while others come from my research, professional work and university coursework.</p></div></div></section>'
for name,ids in groups:
    work+=f'<section class="work-category"><h2>{name}</h2>'
    for i in ids:
        p=projects[i]
        image=art(p)
        linked_image=f'<a class="work-image" href="projects/{p[0]}.html" aria-label="View {p[1]}">{image}</a>' if image else ''
        skills=project_skills.get(p[0],[])
        skills_line=f'<p class="project-skills"><span>Tools &amp; skills</span> {" · ".join(escape(skill) for skill in skills)}</p>' if skills else ""
        work+=f'<article class="work-item"><div class="work-copy"><p class="meta">{p[3]}</p><h3><a class="text-link" href="projects/{p[0]}.html">{p[1]}<span class="project-arrow" aria-hidden="true">&nbsp;↗</span></a></h3><p>{p[4]}</p>{skills_line}</div>{linked_image}</article>'
    work+='</section>'
(P/'work.html').write_text(shell("Work","Work",work+'</div>'))
cv='''<h1 class="visually-hidden">CV &amp; Socials</h1><div class="body-copy cv-page">
<section class="cv-download" aria-labelledby="cv-heading"><h2 class="intro-role" id="cv-heading">Curriculum vitae</h2><div class="cv-actions"><a class="cv-primary" href="assets/GabrielBerezovsky_CV.pdf" download>Download CV (PDF) ↓</a><a class="text-link" href="assets/GabrielBerezovsky_CV.pdf" target="_blank" rel="noopener">Open PDF ↗</a></div></section>
<section class="cv-socials" aria-labelledby="socials-heading"><h2 class="intro-role" id="socials-heading">Get in touch</h2>
<div class="cv-row"><h3>LinkedIn</h3><p><a class="text-link" href="https://www.linkedin.com/in/gabriel-berezovsky/" target="_blank" rel="noopener">Gabriel Berezovsky ↗</a></p></div>
<div class="cv-row"><h3>Email</h3><p><a class="text-link" href="mailto:berezovskygabriel@gmail.com">berezovskygabriel@gmail.com</a></p></div>
<div class="cv-row"><h3>Phone</h3><p><a class="text-link" href="tel:+972586664125">+972 58-666-4125</a></p></div>
</section></div>'''
(P/'cv.html').write_text(shell("CV & Socials","CV &amp; Socials",cv))
def thermal_bars(rows, maximum, unit, highlight=()):
    out='<div class="thermal-bars">'
    for label,value in rows:
        emphasis=' highlight' if label in highlight else ''
        formatted=f'{value:.2f}' if unit=='%' else f'{value:.1f}'
        out+=f'<div class="thermal-bar-row{emphasis}"><span class="bar-label">{escape(label)}</span><span class="bar-track" aria-hidden="true"><span class="bar-fill" style="width:{value/maximum*100:.3f}%"></span></span><span class="bar-value">{formatted}{unit}</span></div>'
    return out+'</div>'

def thermal_case(p):
    comparison=[
        ("Unexpected hot-side heating",[("Frozen PINN",16.71),("Physics + sensor",5.42),("Sensor-only",3.70),("Reset before update",8.40)]),
        ("Unexpected internal heating",[("Frozen PINN",9.44),("Physics + sensor",3.37),("Sensor-only",2.22),("Reset before update",4.69)])]
    chart=''.join(f'<div class="thermal-chart-group"><h4>{name}</h4>{thermal_bars(rows,18,"%",("Sensor-only",))}</div>' for name,rows in comparison)
    optimized=''.join(f'<div class="thermal-chart-group"><h4>{label}</h4>{thermal_bars(rows,4,"%",("Optimized",))}</div>' for label,rows in [
        ("Hot-side heating",[("Original",3.63),("Optimized",1.72)]),("Internal heating",[("Original",2.19),("Optimized",.96)])])
    timing=thermal_bars([("Hot-side heating",107.7),("Internal heating",101.2)],200," ms",("Hot-side heating","Internal heating"))
    return f'''<article class="detail thermal-case">
    <a href="../work.html" class="text-link back">← All work</a>
    <h1>{p[1]}</h1>
    <div class="case-narrative">
    <p class="case-credit">Team project with <a class="text-link collaborator" href="https://www.linkedin.com/in/josh-blecher-98b1772b2/">Joshua Blecher</a> and <a class="text-link collaborator" href="https://www.linkedin.com/in/florsheim/">Nathan Florsheim</a>.</p>
    <section class="case-section"><h2>The problem</h2>
      <p>Rocket engines operate under intense thermal loads. Temperature measurements are typically available at only a few points, while a simulation can estimate temperatures throughout a wall. But when heating conditions change unexpectedly, a simulation based on the original assumptions may no longer be accurate.</p>
      <p>We wanted to find out whether a digital twin could learn from a small number of measurements and adapt to these changes quickly enough to keep up with the incoming data.</p></section>
    <figure class="thermal-view" data-thermal-view>
      <figcaption><strong>Inside the rocket wall</strong><span>You can see how the temperature distribution changes over time using the slider below. At 0.4 seconds, we increase the heat applied to the wall.</span></figcaption>
      <div class="heat-ends"><span>Hot-gas side</span><span>Coolant side</span></div>
      <div class="heat-strip" role="img" aria-label="Simulated temperature distribution"></div>
      <div class="sensor-markers"><span>S1</span><span>S2</span><span>S3</span><span>S4</span><span aria-hidden="true"></span></div>
      <div class="heat-scale"><span>300 K</span><span class="heat-color-key" aria-hidden="true"></span><span>502 K</span></div>
      <div class="sensor-readings"><div><span>S1</span><strong data-sensor>—</strong></div><div><span>S2</span><strong data-sensor>—</strong></div><div><span>S3</span><strong data-sensor>—</strong></div><div><span>S4</span><strong data-sensor>—</strong></div></div>
      <div class="thermal-controls"><label for="thermal-time">Time: <strong data-time>0.60 s</strong></label><span data-event>Increased heating</span></div>
      <input id="thermal-time" aria-label="Simulation time" type="range" min="0" max="120" step="1" value="72">
      <div class="heat-ends"><span>0 s</span><span>1 s</span></div>
      <p class="summary-note">Illustrative numerical reference from the saved verification run. Displayed values are simulated temperatures at the four sensor locations, not noisy sensor readings or final paper error metrics.</p>
    </figure>
    <script src="../assets/thermal-reference.js" defer></script>
    <section class="case-section"><h2>What we built</h2>
      <p>We modelled one-dimensional heat conduction through a 5 mm copper-like slice of a rocket throat wall. A Crank–Nicolson finite-difference solver generated a reference temperature field, independently checked against analytical solutions.</p>
      <p>We then trained a physics-informed neural network (PINN) to estimate temperature as a continuous function of position and time. Unlike a conventional neural network trained solely on labelled data, a PINN incorporates the governing physical equations into its training objective. Our offline network used the heat equation and boundary and initial conditions, without being trained on reference temperatures.</p>
      <div class="equation-block" aria-label="Heat equation: rho c p times partial T over partial t equals k times partial squared T over partial x squared."><span>ρc<sub>p</sub></span><span class="fraction"><span>∂T</span><span>∂t</span></span><span>= k</span><span class="fraction"><span>∂²T</span><span>∂x²</span></span></div>
      <p>The offline PINN achieved a relative field error of 0.698% against the numerical reference.</p>
      <p>Next, we introduced two unexpected changes into the reference model: a 35% increase in hot-side heat flux and a local heat source within the wall. In each separate experiment, the network received only noisy synthetic readings from four thermocouples, not information about the change itself.</p></section>
    <section class="case-section"><h2>Comparing the update methods</h2>
      <p>We tested four ways of updating the PINN. Continuing to train from the newest sensor measurements, without enforcing outdated physical assumptions, produced the lowest whole-field error in both test cases. The combined physics-and-sensor loss, however, produced smaller worst-point errors.</p>
      <figure class="thermal-chart"><figcaption><strong>Final relative field error (%)</strong><span>Lower is better · mean of three independent noise streams · common 0–18% scale</span></figcaption>{chart}</figure>
    </section>
    <section class="case-section"><h2>Optimizing the digital twin</h2>
      <p>We ran 270 timing-constrained trials, varying the sensor sampling rate, the update frequency and the number of training steps. The selected configuration used five updates per second, 300 readings per second from each sensor and 50 training steps per update.</p>
      <figure class="thermal-chart"><figcaption><strong>Relative field error before and after optimization (%)</strong><span>Fresh three-noise-stream confirmation · common 0–4% scale</span></figcaption>{optimized}</figure>
      <p>Both disturbances achieved substantially lower error, and no measured update missed the 200 ms deadline on an Apple M1 Pro CPU.</p>
      <figure class="thermal-chart"><figcaption><strong>95th-percentile update time</strong><span>200 ms available per update · CPU processing only</span></figcaption>{timing}</figure>
    </section>
    <section class="case-section"><h2>What we learned</h2>
      <p>Physics-informed training provides a useful starting model, while new sensor readings can help correct it when the original physical assumptions become inaccurate. The study was intentionally limited to one-dimensional, constant-property heat conduction and synthetic data; it does not demonstrate real-engine monitoring or safety readiness.</p>
    </section>
    <section class="case-section case-resources"><h2>Report and code</h2>
      <p><a class="text-link" href="https://github.com/gabebere/adaptive-thermal-pinn-final-project/blob/main/docs/Final_Report.pdf">Final report (PDF) ↗</a></p>
      <p><a class="text-link" href="{p[7]}">Source code and reproducibility instructions ↗</a></p>
    </section>
    </div></article>'''
def pcb_layout(mode="board"):
    chips=[
        ("u5",12.5,12),("u5",37.5,12),("u5",62.5,12),("u5",87.5,12),
        ("u3",50,42),
        ("u4",12.5,66.4),("u4",37.5,66.4),("u4",62.5,66.4),("u4",87.5,66.4),
        ("u1",25,81.5),("u1",75,81.5),
        ("u2",25,92.7),("u2",75,92.7),
    ]
    chip_html="".join(f'<span class="pcb-top-chip {family}" style="--x:{x}%;--y:{y}%">{family.upper()}{" <small>16 W</small>" if family=="u3" and mode=="board" else ""}</span>' for family,x,y in chips)
    desc="Four U5 ADCs along the top, central U3 converter, four U4 regulators, two U1 FPGAs and two U2 microcontrollers at the bottom."
    if mode=="board":
        return f'<div class="pcb-top-view" role="img" aria-label="{desc}">{chip_html}</div>'
    extra=""
    if mode=="air":
        extra='<span class="pcb-map-fins"></span>'
        desc+=" Air flows from the U5 end toward U2, over the heat sink attached to U3."
    else:
        extra='<span class="pcb-map-spreader"></span>'
        desc+=" A heat spreader crosses U3 and conducts heat to the enclosure."
        if mode=="iteration":
            extra+='<span class="pcb-map-spreader pcb-map-second"></span>'
    return f'<div class="pcb-map-wrap pcb-map-{mode}"><div class="pcb-top-view" role="img" aria-label="{desc}">{chip_html}{extra}</div></div>'

def pcb_case(p):
    results=[
        ("U1 · FPGA",90.19,88.92,115.25),
        ("U2 · Microcontroller",100.13,62.92,81.06),
        ("U3 · Main converter",73.38,73.11,85.00),
        ("U4 · Regulators",71.77,71.30,123.21),
        ("U5 · ADC",62.92,62.79,104.85),
    ]
    rows=""
    for label,before,after,limit in results:
        rows+=f'<tr><th scope="row">{label}</th><td class="{"over-limit" if before>limit else ""}">{before:.2f}</td><td>{after:.2f}</td><td>{limit:.2f}</td></tr>'
    power=[("Main converter · U3",16),("FPGAs · U1",6),("Microcontrollers · U2",2.8),("Regulators · U4",2.6),("ADCs · U5",2),("PCB losses",1)]
    power_bars="".join(f'<div class="pcb-power-row {family}"><span><i class="pcb-power-key" aria-hidden="true"></i>{label}</span><span class="pcb-power-track"><span style="width:{value/16*100:.2f}%"></span></span><strong>{value:g} W</strong></div>' for (label,value),family in zip(power,("u3","u1","u2","u4","u5","board-loss")))
    margin_rows=""
    for label,before,after,limit in results:
        bm,am=limit-before,limit-after
        margin_rows+=f'<div class="pcb-margin-row"><span>{label}</span><div class="pcb-margin-track" role="img" aria-label="Before: {bm:+.2f} degrees Celsius of margin; after: {am:+.2f} degrees Celsius of margin"><span class="pcb-margin-zero"></span><span class="pcb-margin-before" style="left:{(bm+25)/95*100:.4f}%"></span><span class="pcb-margin-after" style="left:{(am+25)/95*100:.4f}%"></span></div><span class="pcb-margin-value">{am:+.1f}°C</span></div>'
    return f'''<article class="detail thermal-case pcb-case">
    <a href="../work.html" class="text-link back">← All work</a>
    <h1>{p[1]}</h1>
    <div class="case-narrative">
    <p class="case-credit">Final course project with <a class="text-link collaborator" href="https://www.linkedin.com/in/daniel-roth-8a4a13288/">Daniel Roth</a> · Technion, 2026</p>
    <section class="case-section"><h2>The problem</h2>
      <p>Electronic components generate heat as they operate, and each has its own maximum operating temperature. Our task was to design the cooling system for a communications PCB dissipating 30.4 W, keeping every component within its thermal limits.</p>
      <p>We considered two configurations: one using forced airflow and heat sinks, and one inside a sealed aluminium enclosure exposed to direct sunlight at an ambient temperature of 40°C.</p>
      <figure class="pcb-figure">
        <figcaption><strong>Two ways to remove the heat</strong><span>Top views of our two configurations, using the same component positions as our CAD model. Cooling hardware is shown schematically.</span></figcaption>
        <div class="pcb-two-configs">
          <div class="pcb-config">
            <div class="pcb-config-title">A · Forced airflow</div>
            <div class="pcb-map-inlet">Air inlet ↓</div>
            {pcb_layout("air")}
            <div class="pcb-map-outlet">↓ Air outlet</div>
            <div class="pcb-map-key"><i class="pcb-key-fins"></i> U3 heat sink</div>
            <p>Air moves over a heat sink and carries heat out of the enclosure.</p>
          </div>
          <div class="pcb-config">
            <div class="pcb-config-title">B · Sealed enclosure</div>
            <div class="pcb-map-inlet sun">Direct sunlight ↓</div>
            {pcb_layout("sealed")}
            <div class="pcb-map-outlet neutral">Aluminium enclosure</div>
            <div class="pcb-map-key"><i class="pcb-key-spreader"></i> U3 heat spreader</div>
            <p>Heat travels through solid material to the enclosure, then dissipates to the surroundings.</p>
          </div>
        </div>
      </figure>
    </section>
    <section class="case-section"><h2>Designing the cooling system</h2>
      <p>We started by mapping the components and their power dissipation, calculating allowable case temperatures from datasheet limits and thermal resistances.</p>
      <figure class="pcb-figure">
        <figcaption><strong>Where the 30.4 W comes from</strong><span>Combined heat dissipation by component family, using the power inputs in our model.</span></figcaption>
        <div class="pcb-source-layout">
          <div class="pcb-board-illustration">
            <span class="pcb-board-dimension-x">111.15 mm</span>
            {pcb_layout()}
            <span class="pcb-board-dimension-y">167.55 mm</span>
          </div>
          <div class="pcb-power-bars">{power_bars}</div>
        </div>
        <p class="summary-note">Redrawn top view based on our original SolidWorks layout. Component labels match the heat loads listed beside the board; electrical traces are not shown.</p>
      </figure>
      <p>We modelled the board as an anisotropic material to account for heat spreading more readily along its copper layers than through its thickness.</p>
      <figure class="pcb-figure pcb-layer-figure">
        <div class="pcb-layer-stack" role="img" aria-label="Conceptual cross-section of alternating copper and insulating layers. Heat spreads easily along the board and less easily across its thickness.">
          <div class="pcb-layer-arrow">← Along the board →</div><div class="pcb-layer-material"></div><div class="pcb-layer-through">↓ Through</div>
        </div>
        <div class="pcb-layer-values"><div><span>Along the board</span><strong>33 <small>W/m·K</small></strong></div><div><span>Through the board</span><strong>0.338 <small>W/m·K</small></strong></div></div>
        <figcaption><span>Estimated effective thermal conductivity of the PCB. Layers shown schematically, not the exact stack-up.</span></figcaption>
      </figure>
      <p>For the air-cooled configuration, we calculated the heat-transfer requirements and evaluated airflow and pressure drop.</p>
      <figure class="pcb-figure pcb-air-spec">
        <figcaption><strong>Air-cooled design requirement</strong><span>At the 45°C inlet condition</span></figcaption>
        <div class="pcb-air-numbers"><div><strong>25 <small>CFM</small></strong><span>Minimum airflow</span></div><span class="pcb-air-arrow" aria-hidden="true">→</span><div><strong>51 <small>Pa</small></strong><span>Pressure drop at that airflow</span></div></div>
      </figure>
      <p>For the sealed configuration, we built a thermal resistance model and used Python to vary the enclosure dimensions, wall thickness, spreader geometry and contact area. We then modelled the assembly in SolidWorks and simulated conduction, natural convection and solar radiation in ANSYS Icepak.</p>
    </section>
    <section class="case-section"><h2>Finding the thermal bottleneck</h2>
      <p>Although the main power converter dissipated 16 W, it was not the hottest component in our baseline simulation. The two U2 microcontrollers, each dissipating only 1.4 W, reached approximately 100°C because their path for transferring heat to the enclosure was less effective.</p>
      <p>Rather than changing the entire enclosure, we added a second aluminium heat spreader directly above the U2 region, giving those components another path to conduct heat to the enclosure.</p>
      <figure class="pcb-figure pcb-iteration" data-pcb-iteration>
        <figcaption><strong>One change made the difference</strong><span>Switch between the two designs below. The diagram shows the new heat-transfer path, while the temperatures come from our simulations.</span></figcaption>
        <fieldset class="pcb-toggle"><legend class="visually-hidden">Select the cooling design</legend><label><input type="radio" name="pcb-design" value="original" checked>Original</label><label><input type="radio" name="pcb-design" value="revised">Second spreader</label></fieldset>
        <div class="pcb-iter-diagram pcb-full-iteration" role="img" aria-label="Top view of all thirteen components and original heat spreader across U3.">
          {pcb_layout("iteration")}
          <div class="pcb-map-iteration-key"><div class="pcb-map-key"><i class="pcb-key-spreader"></i> Main spreader</div><div class="pcb-map-key pcb-extra-key"><i class="pcb-key-second"></i> Additional U2 spreader</div><p class="summary-note" data-path-note>The original design removes heat directly from the U3 region.</p></div>
        </div>
        <div class="pcb-iter-readings" aria-live="polite"><div><span>Main converter · U3</span><strong data-u3>73.38°C</strong></div><div><span>Microcontrollers · U2</span><strong data-u2>100.13°C</strong><span data-status>19.07°C above limit</span></div></div>
        <p class="summary-note">Top-view schematic of the enclosure and heat-spreader placement. Both U2 devices are shown; reported temperature is the maximum for that component family.</p>
      </figure>
      <script src="../assets/pcb-iteration.js" defer></script>
      <figure class="pcb-figure pcb-source-contours">
        <figcaption><strong>Our original simulation results</strong><span>In the first design, U2 is hottest near the bottom of the board. With the second spreader installed, the hottest components are the larger U1 FPGAs. Both images are from our original ANSYS Icepak simulations.</span></figcaption>
        <div class="pcb-two-configs"><div><img src="../assets/pcb-original-baseline.png" alt="Baseline Icepak temperature contour with hot U2 microcontrollers near the bottom and maximum temperature of 100.127 degrees Celsius" loading="lazy"><p>Original design</p></div><div><img src="../assets/pcb-original-improved.png" alt="Revised Icepak temperature contour with the second heat spreader and maximum board component temperature of 88.921 degrees Celsius" loading="lazy"><p>Second spreader</p></div></div>
        <p class="summary-note">The original plots have different colour scales and viewing angles. Compare the numerical values below rather than the colours alone.</p>
      </figure>
      <figure class="thermal-chart pcb-comparison">
        <figcaption><strong>Maximum U2 case temperature</strong><span>Steady-state ANSYS Icepak simulation · sealed enclosure</span></figcaption>
        <div class="pcb-bars">
          <div class="pcb-bar-row"><span>Original design</span><div class="pcb-track"><span class="pcb-fill hot" style="width:{100.13/120*100:.4f}%"></span><span class="pcb-limit" style="left:{81.06/120*100:.4f}%"></span></div><strong>100.13°C</strong></div>
          <div class="pcb-bar-row"><span>Second spreader</span><div class="pcb-track"><span class="pcb-fill cool" style="width:{62.92/120*100:.4f}%"></span><span class="pcb-limit" style="left:{81.06/120*100:.4f}%"></span></div><strong>62.92°C</strong></div>
        </div>
        <p class="summary-note pcb-scale">0–120°C scale · vertical marker: 81.06°C allowable case temperature</p>
      </figure>
      <p>By adding the spreader, we reduced the simulated U2 temperature by 37.21°C and gained an 18.14°C margin below its allowable case temperature.</p>
      <figure class="pcb-figure">
        <figcaption><strong>Thermal margin across the board</strong><span>Allowable case temperature minus maximum simulated temperature. Values to the left of zero exceed the limit.</span></figcaption>
        <div class="pcb-margin-legend"><span><i></i> Original</span><span><i></i> Second spreader</span></div>
        <div class="pcb-margin-chart">
          <div class="pcb-margin-row pcb-margin-axis"><span></span><div><span style="left:0%">−25</span><span style="left:{25/95*100:.4f}%">0</span><span style="left:{50/95*100:.4f}%">+25</span><span style="left:{75/95*100:.4f}%">+50</span><span style="left:100%">+70°C</span></div><span>After</span></div>
          {margin_rows}
        </div>
        <details class="pcb-exact"><summary>Exact component temperatures (°C)</summary><table class="pcb-results"><thead><tr><th scope="col">Component</th><th scope="col">Before</th><th scope="col">After</th><th scope="col">Limit</th></tr></thead><tbody>{rows}</tbody></table></details>
      </figure>
    </section>
    <section class="case-section"><h2>What we learned</h2>
      <p>Every modelled component was within its allowable case temperature in the revised sealed-enclosure simulation. The project taught us why the hottest component is not necessarily the one dissipating the most power, and how improving a local thermal path can be more effective than changing the entire assembly.</p>
      <p>These results are based on steady-state models and simplified component and PCB properties; we did not validate the design against a physical prototype.</p>
    </section>
    <section class="case-section case-resources"><h2>Report and source files</h2>
      <p><a class="text-link" href="{p[7]}/blob/main/Report.pdf">Final report (PDF) ↗</a></p>
      <p><a class="text-link" href="{p[7]}/tree/main/Solidworks">SolidWorks and STEP files ↗</a></p>
      <p><a class="text-link" href="{p[7]}">All source code, simulation files and documentation ↗</a></p>
    </section>
    </div></article>'''

def insertion_diagram(scenario):
    # Projected nominal geometry: 6 SVG units per mm, X right, Y up.
    hole_x=74 + (18 if scenario=="offset" else 0)
    hole_color="#b95550" if scenario=="blocked" else "var(--bg)"
    blocked_label='<text x="113" y="154" text-anchor="middle" class="ur-diagram-alert">Obstruction</text>' if scenario=="blocked" else ""
    dimensions='''<path d="M74 25V33M152 25V33M74 29H152M160 40H168M160 142H168M164 40V142" class="ur-dimension"/>
    <text x="113" y="22" text-anchor="middle">13 mm</text><text x="176" y="91" text-anchor="middle" transform="rotate(90 176 91)">17 mm</text>
    <text x="113" y="157" text-anchor="middle">Peg: 12 × 16 mm</text>''' if scenario=="aligned" else ""
    offset_marker='''<path d="M113 29V38M131 29V38M113 33H131" class="ur-dimension"/><text x="122" y="24" text-anchor="middle">3 mm</text><text x="113" y="157" text-anchor="middle">Socket displaced</text>''' if scenario=="offset" else ""
    return f'''<svg class="ur-insertion-diagram" viewBox="0 0 226 170" role="img" aria-label="Plan view of {scenario} insertion setup">
    <rect x="46" y="40" width="134" height="102" rx="0" fill="#507b99" opacity=".26"/>
    <rect x="{hole_x}" y="40" width="78" height="102" fill="{hole_color}" stroke="#507b99" stroke-width="1.5"/>
    <rect x="77" y="43" width="72" height="96" fill="#da8b36" fill-opacity=".36" stroke="#da8b36" stroke-width="1.6" stroke-dasharray="4 2"/>
    <path d="M113 83v16M105 91h16" stroke="#da8b36" stroke-width="1"/>
    {dimensions}{offset_marker}{blocked_label}
    </svg>'''

def insertion_comparison():
    scenarios=[("aligned","Aligned","Target depth reached"),("offset","3 mm offset","Contact triggered stop"),("blocked","Blocked opening","Contact triggered stop")]
    return ''.join(f'''<div class="ur-insertion-scenario">
      <h3>{title}</h3>
      <img src="../assets/ur5e-insertion-{scenario}.png" alt="MuJoCo render at the intervention or completion of the {scenario} test" loading="lazy">
      {insertion_diagram(scenario)}
      <span>{result}</span>
    </div>''' for scenario,title,result in scenarios)

def robotics_case(p):
    repo=p[7]
    images=lambda case: ''.join(f'<div><img src="../assets/ur5e-{case}_{state}_oblique.png" alt="{label} of the UR5e sorting scenario" loading="lazy"><span>{label}</span></div>' for state,label in [('initial','Before sorting'),('final','After sorting')])
    closeups=''.join(f'<div><img src="../assets/ur5e-circular_16_{c}_closeup.png" alt="Completed {c} stack" loading="lazy"><span>{c.capitalize()}</span></div>' for c in ['red','green','yellow','blue'])
    return f'''<article class="detail thermal-case robotics-case">
    <a href="../work.html" class="text-link back">← All work</a>
    <h1>{p[1]}</h1>
    <div class="case-narrative">
    <p class="case-credit">Independent project · Version 1.0</p>
    <section class="case-section"><h2>The problem</h2>
      <p>I wanted to build a robot that could do more than follow a prescribed sequence of movements. What if the objects were rearranged, one was hidden underneath another, or the robot encountered unexpected resistance?</p>
      <p>I built a simulation of a six-axis UR5e arm with a Robotiq two-finger gripper in MuJoCo. I started with colour sorting, then added a separate insertion experiment to see how the robot could respond when something did not fit.</p>
      <figure class="ur-figure"><div class="ur-image-pair">{images('circular_16')}</div><figcaption>Sixteen blocks, initially arranged in eight mixed-colour pairs, sorted into four stacks. These are simulation renders from the documented scenario.</figcaption></figure>
    </section>
    <section class="case-section"><h2>Giving the robot eyes</h2>
      <p>An overhead RGB-D camera provides a colour image and a depth measurement at each pixel. I used colour segmentation to identify the visible blocks and depth to estimate where they were in three-dimensional space.</p>
      <figure class="ur-figure"><div class="ur-flow">
        <div><div class="ur-camera-demo" aria-hidden="true"><i></i><i></i><i></i><i></i></div><strong>RGB-D image</strong><small>Colour and depth</small></div><span aria-hidden="true">→</span>
        <div><div class="ur-camera-demo ur-mask-demo" aria-hidden="true"><i></i><i></i><i></i><i></i></div><strong>Segmentation</strong><small>Visible objects</small></div><span aria-hidden="true">→</span>
        <div><div class="ur-coordinates" aria-hidden="true"><span>x</span><span>y</span><span>z</span><b></b></div><strong>3D positions</strong><small>Grasp targets</small></div>
      </div><figcaption>Illustration of the perception pipeline. The simulated camera is calibrated; the controller does not read the actual positions of the blocks from the simulator.</figcaption></figure>
      <p>The camera cannot see a lower block until the one above it is removed. Rather than planning all sixteen grasps at once, the robot takes a new observation as the scene changes.</p>
    </section>
    <section class="case-section"><h2>From a target to a movement</h2>
      <p>Knowing where an object is does not tell the robot how to move its six joints. I implemented forward kinematics and the geometric Jacobian to relate the motion of each joint to the motion of the gripper.</p>
      <figure class="ur-figure ur-control"><div class="ur-control-path"><span>Desired pose</span><i>→</i><span>Pose error</span><i>→</i><span>Jacobian &amp;<br>damped inverse</span><i>→</i><span>Joint targets</span></div><div class="ur-feedback">← Measured joint positions and orientation feedback</div><figcaption>The feedback loop updates joint position targets at 100 Hz. MuJoCo's imported actuator models execute those targets and simulate physical contact.</figcaption></figure>
      <p>At each update, I calculate how far the gripper is from its desired position and orientation, then use damped least squares to translate the desired motion into joint velocities. This lets the controller correct errors continuously while limiting speed and avoiding large joint commands near singular configurations.</p>
      <p>I checked the Jacobian at 103 configurations against both finite differences and MuJoCo's own implementation.</p>
    </section>
    <section class="case-section"><h2>Making it sort</h2>
      <p>The robot chooses a visible block, approaches it, closes the gripper and checks the contact forces and finger opening. It then lifts the block above the table, moves through prescribed waypoints and places it on the corresponding stack. After releasing it, the camera checks whether the placement succeeded.</p>
      <figure class="ur-figure ur-replay" data-ur-replay>
        <figcaption><strong>How the sixteen-block run unfolded</strong><span>Use the slider below to see which block was placed at each step. The numbers on the outer circles show how many blocks are in each destination stack.</span></figcaption>
        <div class="ur-stage" data-ur-stage role="group" aria-label="Circular table and block locations"><div class="ur-base">Robot<br>base</div></div>
        <div class="ur-replay-controls"><button type="button" data-prev aria-label="Previous placement">←</button><input type="range" min="0" max="16" step="1" value="0" aria-label="Recorded placement"><button type="button" data-next aria-label="Next placement">→</button></div>
        <div class="ur-replay-status"><span data-ur-step>0 / 16 placements</span><span data-ur-time>Start</span></div>
        <p data-ur-caption aria-live="polite">Eight mixed-colour pairs</p>
        <p class="summary-note">Replay of the recorded placement sequence and initial coordinates, not a frame-by-frame robot trajectory. Time is simulated time.</p>
        <noscript><p>The interactive replay requires JavaScript. The before-and-after renders above show the same scenario.</p></noscript>
      </figure>
      <script src="../assets/ur5e-replay.js" defer></script>
    </section>
    <section class="case-section"><h2>How well did it work?</h2>
      <p>I tested eight loose blocks and sixteen blocks initially stacked in pairs. Both recorded runs completed all placements within the specified horizontal (10 mm) and vertical (5 mm) tolerances, with no recorded unexpected contacts or joint-limit violations.</p>
      <figure class="ur-figure"><figcaption><strong>Maximum horizontal placement error</strong><span>Final block positions · acceptance limit of 10 mm</span></figcaption>
        <div class="ur-bars"><div><span>8 blocks</span><div class="ur-bar-track"><i style="width:12.23%"></i></div><b>1.223 mm</b></div><div><span>16 blocks</span><div class="ur-bar-track"><i style="width:76.56%"></i></div><b>7.656 mm</b></div></div>
        <div class="ur-axis"><span>0</span><span>10 mm limit</span></div>
      </figure>
      <figure class="ur-figure"><div class="ur-closeups">{closeups}</div><figcaption>The four completed stacks in the sixteen-block scenario. Small placement errors become more noticeable as the stacks grow.</figcaption></figure>
      <p>These are two deterministic simulation cases, not a statistical success rate. The robot uses known block dimensions and a structured table layout; its waypoint strategy is not a general-purpose collision planner.</p>
    </section>
    <section class="case-section"><h2>When things don't fit</h2>
      <p>I also wanted to explore contact-aware assembly: inserting a rectangular piece (a peg) into a tightly fitting socket. For this first experiment, I mounted the peg rigidly to the robot and left the gripper open. The 12 × 16 mm peg fits into a 13 × 17 mm opening, leaving just 0.5 mm of clearance on each side.</p>
      <figure class="ur-figure ur-insertion-intro">
        <img src="../assets/ur5e-insertion-approach.png" loading="lazy" alt="The orange rectangular peg approaching a blue rectangular socket underneath the open Robotiq gripper">
        <figcaption><strong>The test fixture</strong><span>Here you can see the orange peg approaching the blue socket. The gripper remains open; the peg is rigidly mounted to isolate the insertion problem.</span><span class="ur-render-note">Actual MuJoCo geometry from a fresh V1.0 simulation run.</span></figcaption>
      </figure>
      <p>I tested three configurations: the socket aligned with the peg, shifted by 3 mm, and obstructed at the opening. The robot receives the same commanded position in all three cases.</p>
      <figure class="ur-figure"><figcaption><strong>The three insertion scenarios</strong><span>Above each plan view is the corresponding simulated outcome. The drawings show the nominal projected footprint of the peg and opening, at a common scale.</span></figcaption>
        <div class="ur-insertion-key"><span><i class="ur-key-peg"></i>Peg</span><span><i class="ur-key-socket"></i>Socket</span><span><i class="ur-key-obstruction"></i>Obstruction</span></div>
        <div class="ur-insertion-grid">{insertion_comparison()}</div>
        <figcaption>Images captured at the controller's completion or intervention event; the drawings are explanatory plan views, rather than simulated contact measurements.</figcaption>
      </figure>
      <p>When aligned, the peg reached the 15 mm target depth. In the other two cases, the measured mount torque crossed the 0.5 N·m intervention threshold and the robot commanded a retreat rather than continuing to push.</p>
      <figure class="ur-figure"><figcaption><strong>Peak measured mount torque</strong><span>Comparison against the intervention threshold, shown by the dashed line.</span></figcaption>
        <div class="ur-bars ur-torque-bars"><div><span>Aligned</span><div class="ur-bar-track"><i style="width:9.167%"></i></div><b>0.055 N·m</b></div><div><span>Offset</span><div class="ur-bar-track"><i class="ur-amber" style="width:85.833%"></i></div><b>0.515 N·m</b></div><div><span>Blocked</span><div class="ur-bar-track"><i class="ur-amber" style="width:83.667%"></i></div><b>0.502 N·m</b></div></div>
        <div class="ur-axis"><span>0</span><span>0.6 N·m</span></div>
      </figure>
      <details class="ur-original-traces"><summary>Original depth, force and torque traces</summary><figure class="ur-figure"><img class="ur-assembly-image" src="../assets/ur5e-assembly_baseline.png" loading="lazy" alt="Recorded insertion depth, axial force and mount torque versus simulation time"><figcaption>Recorded insertion experiment from my technical report.</figcaption></figure></details>
      <p>This is a first insertion baseline: reaching the target depth is not the same as confirming full seating, and the failed runs had not completed their retreat when recording ended. The intervention threshold is not a guaranteed force or torque limit.</p>
    </section>
    <section class="case-section"><h2>Beyond the robot arm</h2>
      <p>Version 1.0 brought together perception, kinematics and feedback control. I deliberately left more advanced contact-aware alignment and general motion planning open rather than treating this first baseline as a finished assembly system.</p>
      <p>In a separate project with Adam Vaughan, I explored the broader challenges of sensing, planning and control in a truck with a passive trailer. Instead of positioning a gripper in space, we now had to think about how steering and driving the tractor affect the position of a trailer that cannot control itself.</p>
      <p><a class="text-link" href="truck-trailer.html">Our autonomous truck and trailer project ↗</a></p>
    </section>
    <section class="case-section case-resources"><h2>Report and code</h2>
      <p><a class="text-link" href="{repo}/blob/main/docs/UR5e_Technical_Report.pdf">Technical report (PDF) ↗</a></p>
      <p><a class="text-link" href="{repo}">Source code and reproduction instructions ↗</a></p>
      <p><a class="text-link" href="{repo}/tree/main/benchmarks/recorded">Recorded benchmark results ↗</a></p>
    </section>
    </div></article>'''


def truck_planner_demo():
    """Illustrative one-node expansion, using the articulated model, not benchmark data."""
    from math import sin, cos, tan, radians, degrees
    obstacles=[(6.3,3.35,10.3,5.5),(6.8,-5.5,10.3,-3.35)]
    scale=24
    def screen(x,y): return f"{320+x*scale:.2f},{145-y*scale:.2f}"
    def rect_poly(x,y,yaw,xlo,xhi,ylo,yhi):
        return [(x+a*cos(yaw)-b*sin(yaw),y+a*sin(yaw)+b*cos(yaw)) for a,b in [(xlo,ylo),(xhi,ylo),(xhi,yhi),(xlo,yhi)]]
    def footprints(state,pad=0):
        x,y,theta,phi=state
        return [rect_poly(x,y,theta,-.8-pad,4.5+pad,-1.25-pad,1.25+pad),rect_poly(x,y,phi,-12-pad,0+pad,-1.25-pad,1.25+pad)]
    def intersect(p,q):
        for polygon in (p,q):
            for a,b in zip(polygon,polygon[1:]+polygon[:1]):
                nx,ny=b[1]-a[1],a[0]-b[0]
                ap=[x*nx+y*ny for x,y in p];bp=[x*nx+y*ny for x,y in q]
                if max(ap)<min(bp) or max(bp)<min(ap): return False
        return True
    def collides(state):
        return any(intersect(poly,[(a,b),(c,b),(c,d),(a,d)]) for poly in footprints(state,.06) for a,b,c,d in obstacles)
    def polygon(points,cls):return f'<polygon points="{" ".join(screen(x,y) for x,y in points)}" class="{cls}"/>'
    def vehicle(state,cls):
        t,r=footprints(state)
        return f'<g class="{cls}">{polygon(r,"truck-demo-trailer")}{polygon(t,"truck-demo-tractor")}<circle cx="{320+state[0]*scale:.2f}" cy="{145-state[1]*scale:.2f}" r="3" class="truck-demo-hitch"/></g>'
    def deriv(s,delta):
        _,_,theta,phi=s
        return (cos(theta),sin(theta),tan(delta)/3.6,sin(theta-phi)/8)
    states=[]
    paths=[]
    for index,angle in enumerate(range(-30,31,10)):
        state=(0.,0.,0.,0.)
        positions=[state]
        first=None
        for step in range(48):
            k=deriv(state,radians(angle))
            middle=tuple(x+.05*v for x,v in zip(state,k))
            state=tuple(x+.1*v for x,v in zip(state,deriv(middle,radians(angle))))
            positions.append(state)
            if first is None and collides(state):first=state
        rejected=first is not None
        status="Rejected — vehicle footprint intersects an obstacle." if rejected else "Feasible candidate — both vehicle footprints clear the obstacles."
        pose=first if rejected else state
        paths.append(f'<polyline class="truck-demo-path {"rejected" if rejected else "feasible"}" data-primitive="{index}" points="{" ".join(screen(st[0],st[1]) for st in positions)}"/>')
        states.append(f'<g data-primitive-pose="{index}" data-status="{status}" data-angle="{angle}" data-articulation="{abs(degrees(pose[2]-pose[3])):.1f}" {"hidden" if index!=3 else ""} class="truck-demo-pose {"rejected" if rejected else "feasible"}">{vehicle(pose,"truck-demo-selected")}</g>')
    obstacle_shapes=''.join(polygon([(a,b),(c,b),(c,d),(a,d)],"truck-demo-obstacle") for a,b,c,d in obstacles)
    return f'''<figure class="ur-figure truck-planner-demo" data-truck-planner>
      <figcaption><strong>One expansion of the search</strong><span>Move the steering slider to inspect the seven candidate forward movements. Green paths clear both obstacles; dashed red paths are rejected. The highlighted vehicle shows the end pose, or the first detected overlap.</span></figcaption>
      <svg viewBox="0 0 640 290" role="img" aria-label="Articulated vehicle search from an aligned pose, with seven curved alternatives near obstacles">
        {obstacle_shapes}
        <text x="522" y="30" text-anchor="middle">Obstacle</text><text x="522" y="271" text-anchor="middle">Obstacle</text>
        {vehicle((0,0,0,0),"truck-demo-start")}
        <text x="165" y="194" text-anchor="middle">Current search node</text>
        {"".join(paths)}{"".join(states)}
        <circle cx="320" cy="145" r="3" fill="currentColor"/>
      </svg>
      <div class="truck-demo-key"><span><i></i> Feasible</span><span><i></i> Rejected</span><span><i></i> Current vehicle</span></div>
      <div class="truck-demo-controls"><label for="truck-primitive-steering">Candidate steering: <strong data-steering-angle>0°</strong></label><span data-hitch-angle>Articulation: 0.0°</span></div>
      <input id="truck-primitive-steering" type="range" min="0" max="6" step="1" value="3" aria-label="Candidate steering angle">
      <div class="truck-demo-scale"><span>−30°</span><span>0°</span><span>+30°</span></div>
      <p class="truck-demo-status" data-steering-status aria-live="polite">Feasible candidate — both vehicle footprints clear the obstacles.</p>
      <figcaption>Illustrative local expansion using the 3.6 m wheelbase, 8 m trailer length to the axle, 4.8 m motion primitives and sampled rectangular footprints. The obstacles are illustrative, not a recorded benchmark course. The complete planner repeats this expansion across many states.</figcaption>
    </figure>'''


def truck_case(p):
    from json import loads
    repo=p[7]
    branch=repo+'/tree/codex/integrated-truck-trailer'
    rows=loads((P/'assets'/'truck-v1-benchmarks.json').read_text())
    errors=''.join(f'<div><span>{r["case"].removeprefix("course-").capitalize()}</span><div class="ur-bar-track"><i style="width:{r["position_error_m"]/.05*100:.2f}%"></i></div><b>{r["position_error_m"]*100:.2f} cm</b></div>' for r in rows)
    results=''.join(f'<tr><th scope="row">{r["case"].removeprefix("course-").capitalize()}</th><td>{r["heading_error_deg"]:.3f}°</td><td>{r["min_clearance_m"]:.2f} m</td><td>{len(r["recovery_events"])}</td></tr>' for r in rows)
    return f'''<article class="detail thermal-case robotics-case truck-case">
    <a href="../work.html" class="text-link back">← All work</a>
    <h1>{p[1]}</h1>
    <div class="case-narrative">
    <p class="case-credit">Independent project with <a class="text-link collaborator" href="https://github.com/adamvaughan10">Adam Vaughan</a> · Version 1.0</p>
    <section class="case-section"><h2>The problem</h2>
      <p>Adam and I wanted to explore an autonomous vehicle control problem: could we make a truck reverse a trailer into a loading bay without anyone driving it?</p>
      <p>The difficult part is that the trailer has no steering or drive of its own. We can control the tractor's steering, accelerator and brake, but the trailer follows through the hitch. When reversing, small steering errors can grow into large alignment errors. Add narrow passages and obstacles, and even finding a feasible route becomes challenging.</p>
      <figure class="ur-figure truck-video"><video controls playsinline preload="metadata" poster="../assets/truck-v1-poster.jpg" aria-label="Autonomous truck and trailer docking demonstration"><source src="../assets/truck-v1-demo.mp4" type="video/mp4"><a href="../assets/truck-v1-demo.mp4">View the simulation replay</a></video><figcaption><strong>One of our finished docking runs</strong><span>This is the replay of the maneuver course, accelerated eight times. You can see the truck drive forward, reverse, correct its alignment and finally stop at the dock.</span></figcaption></figure>
    </section>
    <section class="case-section"><h2>Building the vehicle</h2>
      <p>I built the physical simulation in MuJoCo with separate rigid bodies, spinning wheels, a passive yaw hinge, front steering and rear-wheel drive. The tractor and trailer have modelled masses of 7 and 15 tonnes, respectively. Adam developed a matching kinematic model and a linear quadratic regulator (LQR) for path following.</p>
      <figure class="ur-figure truck-geometry">
        <svg viewBox="0 0 640 210" role="img" aria-label="Schematic top view showing the passive trailer axle 8 metres behind the hitch and the steerable front tractor axle 3.6 metres ahead of the hitch">
          <rect x="75" y="67" width="360" height="75" rx="2" class="truck-trailer-body"/>
          <rect x="437" y="67" width="143" height="75" rx="3" class="truck-cab-body"/>
          <rect x="525" y="72" width="50" height="65" rx="1" class="truck-cab-window"/>
          <path d="M410 94L438 104L410 115" fill="none" stroke="currentColor" stroke-width="2"/>
          <g class="truck-wheel">
            <path d="M198 65v80M438 65v80M546 65v80" stroke="currentColor" stroke-width="1"/>
            <rect x="186" y="54" width="24" height="15" rx="2"/><rect x="186" y="140" width="24" height="15" rx="2"/>
            <rect x="426" y="54" width="24" height="15" rx="2"/><rect x="426" y="140" width="24" height="15" rx="2"/>
            <rect x="534" y="54" width="24" height="15" rx="2"/><rect x="534" y="140" width="24" height="15" rx="2"/>
          </g>
          <circle cx="438" cy="104" r="6" class="truck-hitch"/>
          <g class="truck-dim"><path d="M198 165v14M438 165v14M546 165v14M198 174h348M198 49V29M438 49V29M546 49V29" />
          <path d="M198 174l6 -3m-6 3l6 3M438 174l-6 -3m6 3l-6 3M438 174l6 -3m-6 3l6 3M546 174l-6 -3m6 3l-6 3"/></g>
          <g text-anchor="middle"><text x="198" y="24">Free axle</text><text x="438" y="24">Hitch / drive axle</text><text x="546" y="24">Steering axle</text><text x="318" y="195">8.0 m</text><text x="492" y="195">3.6 m</text><text x="270" y="111" class="truck-body-label">Passive trailer</text><text x="480" y="111" class="truck-body-label">Tractor</text></g>
        </svg><figcaption>Our vehicle geometry, shown in top view. The distance from the hitch to the trailer axle is 8 m, more than twice the tractor wheelbase. The hitch turns freely; the trailer has no actuators.</figcaption>
      </figure>
      <p>We also built a container yard and simulated wheel encoders, an inertial measurement unit (IMU), LiDAR and a rear camera capable of detecting a docking marker. The final controller uses exact simulator state feedback, rather than fusing those sensor measurements. This allowed us to develop and evaluate the control system independently of perception.</p>
    </section>
    <section class="case-section"><h2>How the system fits together</h2>
      <figure class="ur-figure truck-pipeline"><div class="truck-flow"><span>Path planning<br><small>Where can we drive?</small></span><i>→</i><span>Trajectory<br><small>How fast can we go?</small></span><i>→</i><span>Control<br><small>How do we follow it?</small></span><i>→</i><span>MuJoCo<br><small>What actually happens?</small></span></div><div class="truck-feedback">← Measured vehicle state feeds back into the controller</div></figure>
      <p>We separated the problem into three parts. First we find a route for both vehicles, then we turn it into a reference the truck can realistically follow, and finally we calculate the commands to drive it in the physical simulation.</p>
    </section>
    <section class="case-section"><h2>Path planning with Hybrid A*</h2>
      <p>A conventional A* search finds a route through a graph by balancing the cost already travelled with an estimate of the remaining cost. But a truck cannot move sideways or turn in place, and its trailer makes the problem even harder. I used Hybrid A*, which searches over discretised configurations while integrating physically possible curved motions.</p>
      <p>Each search state represents four quantities: the tractor rear-axle position (x, y), the tractor heading and the trailer heading. From a node, we simulate short movements at seven steering angles, checking both vehicle footprints along the entire primitive. We discard collisions or excessive articulation and prioritise the remaining candidates by route cost plus a weighted heuristic distance to the goal.</p>
      {truck_planner_demo()}
      <script src="../assets/truck-planner-demo.js" defer></script>
      <p>One key improvement was to search <em>from the dock towards the starting position</em>. When driving forward, small hitch-angle errors tend to decay; when reversing, they can grow. By computing a feasible forward departure and reversing the checked motion sequence, our search found routes for all three original courses that the earlier direct search could not find within its node budget. The mixed-gear variant also considers forward and reverse primitives for cases where a change of direction is necessary.</p>
      <p>We added clearance and articulation penalties to favour better routes, as well as a gear-change cost to discourage unnecessary stops. This produces a geometrically feasible route, not a promise that the vehicle can track it perfectly.</p>
    </section>
    <section class="case-section"><h2>Making the path driveable</h2>
      <p>The raw planner joins constant-steering primitives, sometimes with abrupt changes in steering. I built a trajectory generator that replaces these jumps with smooth ramps, rechecks the resulting geometry, and calculates a speed envelope along each gear segment.</p>
      <p>The envelope accounts for steering-rate limits, lateral acceleration, braking distance and mandatory stops before gear changes. It limits the maximum permissible reference speed without forcing the truck to arrive at each point at a predetermined time.</p>
      <figure class="ur-figure"><div class="truck-trajectory-demo"><svg viewBox="0 0 620 200" role="img" aria-label="Conceptual steering reference and speed envelope with a stop at a change from forward to reverse"><path d="M55 15V77H605M55 110V175H605" class="truck-dim"/><path d="M55 51H125V28H220V58H312V51H395V73H500V51H605" class="truck-raw-steer"/><path d="M55 51H112Q125 51 136 40L148 28H205Q220 28 232 43L244 58H300Q312 58 326 51H380Q395 51 410 63L421 73H485Q500 73 515 51H605" class="truck-smoothed-steer"/><path d="M55 175Q100 122 145 119H242Q287 121 335 175Q382 127 426 127H535Q575 132 605 175Z" class="truck-speed-envelope"/><path d="M335 10V182" class="truck-gear-line"/><g class="truck-trajectory-label"><text x="45" y="32" text-anchor="end">Steer</text><text x="45" y="133" text-anchor="end">Speed</text><text x="180" y="194" text-anchor="middle">Forward</text><text x="471" y="194" text-anchor="middle">Reverse</text><text x="335" y="101" text-anchor="middle">Gear change · stop</text></g></svg></div><div class="truck-demo-key"><span><i class="truck-key-raw"></i> Raw steering</span><span><i class="truck-key-smooth"></i> Smoothed steering</span></div><figcaption>Conceptual spatial reference. Smoothing turns steering jumps into ramps, and the speed envelope goes to zero at a gear change. The controller chooses the actual speed below the reference cap.</figcaption></figure>
    </section>
    <section class="case-section"><h2>Our first controller: LQR</h2>
      <p>Adam developed the first controller, a linear quadratic regulator (LQR), using a simplified kinematic model of our truck and trailer. I integrated his controller with the Hybrid A* planner and the physical MuJoCo simulator so we could evaluate it on the actual vehicle dynamics.</p>
      <p>The LQR looks at three errors: the trailer's lateral distance from the reference path, its heading error and the hitch articulation error. It uses a linearised model to calculate steering that balances error correction against steering effort. A curvature-based feedforward term supplies the nominal steering for a turn.</p>
      <figure class="ur-figure truck-controller-diagram">
        <div class="truck-lqr-visual"><svg viewBox="0 0 360 210" role="img" aria-label="Trailer lateral error, heading error and hitch angle relative to a reference path"><path d="M12 157H348" class="truck-lqr-ref"/><path d="M122 105V157" class="truck-lqr-measure"/><text x="113" y="136" text-anchor="end">eᵧ</text><g transform="translate(122 105) rotate(-13)"><rect x="-38" y="-15" width="104" height="30" class="truck-trailer-body"/><path d="M-65 0H105" class="truck-lqr-axis"/></g><g transform="translate(186 90) rotate(-37)"><rect x="0" y="-15" width="53" height="30" class="truck-cab-body"/><path d="M0 0H78" class="truck-lqr-axis"/></g><path d="M122 105H175" class="truck-lqr-ref"/><path d="M152 105A30 30 0 0 0 151.2 98.3M216.2 83A31 31 0 0 0 210.8 71.3" class="truck-lqr-measure"/><text x="153" y="121">eθ</text><text x="221" y="70">β</text><text x="15" y="176">Reference path</text><text x="122" y="82" text-anchor="middle">Trailer axle</text></svg>
        <div class="truck-lqr-copy"><div class="truck-equation">δ = δ<sub>ff</sub> − K · e</div><p>Nominal turn steering minus a correction proportional to the three measured errors. The gain K is chosen to balance tracking and steering effort.</p></div></div>
        <figcaption>Illustrative error geometry; β is the hitch angle and the corresponding error is measured against its reference value.</figcaption>
      </figure>
      <p>This was a useful baseline: it is computationally inexpensive and showed us how feedback could stabilise reversing. But its fixed gains were based on a straight-path linearisation, and it commanded a speed setpoint until the end of a segment. In the physical straight docking trial, it stopped about 39 cm beyond the goal; the medium and hard courses reached the vicinity of the dock but missed the 5 cm tolerance. It also did not choose its braking or steering-rate limits inside the controller optimisation.</p>
    </section>
    <section class="case-section"><h2>Our second controller: nonlinear MPC</h2>
      <p>After testing the LQR, Adam and I decided to explore model predictive control (MPC) together. I worked on integrating the physical pedal interface and developing the nonlinear predictor and calibration. Rather than only correcting the current error, we wanted the controller to anticipate how both vehicles would respond to its next commands.</p>
      <p>Our nonlinear MPC uses CasADi and IPOPT to optimise 18 steps into the future every 0.2 seconds (a 3.6-second horizon). It predicts the positions, headings, articulation, speed and actuator response, balancing tracking error, progress and smooth inputs. The optimisation explicitly limits steering, steering rate and longitudinal commands.</p>
      <figure class="ur-figure truck-horizon"><figcaption><strong>Predict, apply, repeat</strong><span>The controller calculates a sequence of future commands, but applies only the first one before measuring the vehicle again.</span></figcaption><div class="truck-horizon-grid"><div class="truck-horizon-label">Current solve</div><div class="truck-horizon-steps">{"".join(f'<span class="{"first" if n==0 else ""}" title="Step {n+1}"></span>' for n in range(18))}</div><div class="truck-horizon-label">0.2 s later</div><div class="truck-horizon-steps shifted">{"".join(f'<span class="{"first" if n==0 else ""}"></span>' for n in range(18))}</div></div><div class="truck-horizon-scale"><span>Apply first command</span><span>3.6 s prediction horizon</span></div><div class="truck-output"><span>Steering angle</span><span>Accelerator or brake</span><span>Gear</span></div><figcaption>Receding-horizon schematic. The prediction uses a reduced vehicle model, independently of MuJoCo's wheel/contact physics. The global planner supplies the gear segments; the controller handles their transitions.</figcaption></figure>
      <p>Instead of commanding a velocity setpoint, the new controller sends steering and either an acceleration demand or a brake demand. This better represents how a driver controls the vehicle. The LQR remains our simpler comparison baseline; the additional prediction and constraints make NMPC a better fit for this low-speed docking problem, although it is substantially more computationally expensive.</p>
    </section>
    <section class="case-section"><h2>Calibrating the prediction</h2>
      <p>The first NMPC docked on the easier courses but stalled on the harder ones. We found that the ideal geometric model did not reproduce the steering response of the simulated wheels and loaded trailer. I ran independent steering experiments and fitted a curvature model, then evaluated it on held-out steering directions.</p>
      <figure class="ur-figure"><figcaption><strong>Curvature prediction error</strong><span>Root mean square error on held-out samples (m⁻¹). Lower is better.</span></figcaption>
      <div class="truck-calibration-key"><span><i></i>Ideal geometry</span><span><i></i>Calibrated model</span></div>
      <div class="truck-calibration">
        <div><span>Forward</span><div><div><i style="width:93.43%"></i><b>0.03270</b></div><div><i style="width:20.80%"></i><b>0.00728</b></div></div></div>
        <div><span>Reverse</span><div><div><i style="width:83.86%"></i><b>0.02935</b></div><div><i style="width:26.49%"></i><b>0.00927</b></div></div></div>
      </div></figure>
      <p>Calibration reduced curvature prediction error by about 78% in forward gear and 68% in reverse. However, a better model alone did not solve the final docking problem.</p>
    </section>
    <section class="case-section"><h2>Recovering from a bad approach</h2>
      <p>Our calibrated controller navigated the courses but would sometimes stop just short of the target with a small lateral error. A truck and trailer cannot simply move sideways. Continuing to reverse would not necessarily improve the alignment.</p>
      <p>We added a local recovery planner that starts from the current vehicle configuration, finds a collision-checked forward alignment maneuver, stops, and then reverses straight into the bay. The same NMPC operates both segments, without resetting the simulator.</p>
      <figure class="ur-figure truck-recovery">
        <div class="truck-recovery-steps"><div><svg viewBox="0 0 150 95" role="img" aria-label="Trailer approaches the dock at an angle"><path d="M18 12v71M18 48h122" class="truck-lane"/><g transform="translate(61 39) rotate(14)"><rect x="-36" y="-8" width="50" height="16" class="truck-trailer-body"/><rect x="14" y="-8" width="17" height="16" class="truck-cab-body"/></g><path d="M59 48H29" class="truck-motion" stroke-dasharray="3 3"/></svg><span>Misaligned approach</span></div><div><svg viewBox="0 0 150 95" role="img" aria-label="Truck moves forward to align both axles"><path d="M18 12v71M18 48h122" class="truck-lane"/><g transform="translate(98 48)"><rect x="-36" y="-8" width="50" height="16" class="truck-trailer-body"/><rect x="14" y="-8" width="17" height="16" class="truck-cab-body"/></g><path d="M54 33Q90 24 124 35l-7 -6m7 6l-9 2" class="truck-motion"/></svg><span>Pull forward and align</span></div><div><svg viewBox="0 0 150 95" role="img" aria-label="Aligned trailer reverses straight into the bay"><path d="M18 12v71M18 48h122" class="truck-lane"/><g transform="translate(58 48)"><rect x="-36" y="-8" width="50" height="16" class="truck-trailer-body"/><rect x="14" y="-8" width="17" height="16" class="truck-cab-body"/></g><path d="M100 67H31l8 -5m-8 5l8 5" class="truck-motion"/></svg><span>Reverse into the dock</span></div></div>
        <figcaption>Conceptual view of terminal recovery. The actual maneuver is generated from the measured vehicle pose and checked against the scene geometry.</figcaption>
      </figure>
    </section>
    <section class="case-section"><h2>Four courses, four successful dockings</h2>
      <p>We tested the integrated V1.0 system on four fixed obstacle courses of increasing complexity, including an alternating-gate slalom and a forward-to-reverse maneuver. The target was a final position error below 5 cm, a heading error below 3°, and a stationary hold of one second.</p>
      <figure class="ur-figure"><img class="truck-courses-img" src="../assets/truck-v1-courses.png" alt="Four MuJoCo benchmark course maps with paths and corrective alignment routes" loading="lazy"><figcaption>The four recorded successful courses. The corrective routes near the dock are shown alongside the initial route.</figcaption></figure>
      <figure class="ur-figure"><figcaption><strong>Final docking position error</strong><span>All four runs met the 5 cm acceptance threshold.</span></figcaption><div class="ur-bars truck-error-bars">{errors}</div><div class="ur-axis"><span>0</span><span>5 cm limit</span></div></figure>
      <table class="pcb-results truck-metrics"><thead><tr><th scope="col">Course</th><th scope="col">Heading error</th><th scope="col">Min. clearance</th><th scope="col">Recoveries</th></tr></thead><tbody>{results}</tbody></table>
      <p>All four runs satisfied the docking and stationary-hold criteria, without recorded contact or articulation-limit violations. The medium course needed two corrective maneuvers. These were deterministic simulation tests, not a measured real-world success rate.</p>
    </section>
    <section class="case-section"><h2>What we learned</h2>
      <p>One of the most interesting lessons for me was the difference between finding a theoretically feasible path and actually driving a physical model along it. System identification helped us predict the vehicle's response, while the recovery planner made the system less dependent on executing a perfect initial approach.</p>
      <p>V1.0 still uses exact simulated state information. The optimiser frequently reached its iteration limit, and its runtime did not establish a hard real-time guarantee. The planner checks the reference for obstacle clearance, but the NMPC does not explicitly enforce obstacle geometry in its optimisation. Integrating perception, testing against uncertainty and improving controller convergence would be necessary before working with a real vehicle.</p>
    </section>
    <section class="case-section case-resources"><h2>Report and code</h2>
      <p><a class="text-link" href="../assets/truck-v1-technical-report.pdf">Technical report (PDF) ↗</a></p>
      <p><a class="text-link" href="{branch}">Source code · V1.0 integration branch ↗</a></p>
      <p><a class="text-link" href="../assets/truck-v1-benchmarks.json">Recorded benchmark data (JSON) ↗</a></p>
    </section>
    </div></article>'''


def gimbal_case(p):
    return f'''<article class="detail gimbal-case">
    <a href="../work.html" class="text-link back">← All work</a>
    <h1>{p[1]}</h1>
    <div class="case-narrative">
    <p class="case-credit">Mechanical Design for Manufacturing · Technion · 2025</p>
    <section class="case-section"><h2>The problem</h2>
    <p>We wanted to design a professional smartphone gimbal for cinematic video in both portrait and landscape orientations. The challenge was fitting three motorised axes, an adjustable phone clamp, internal wiring and a battery into a two-handed device that could be assembled and serviced.</p>
    <figure class="ur-figure gimbal-views"><div><img src="../assets/gimbal-final-front.png" alt="Final SolidWorks assembly viewed from the front, with three-axis head and two handles" loading="eager"><span>Front view</span></div><div><img src="../assets/gimbal-final-side.png" alt="Side view of the assembled gimbal showing the motor arm offsets" loading="lazy"><span>Side view</span></div><figcaption>Original SolidWorks renders of the finished mechanical design.</figcaption></figure>
    </section>
    <section class="case-section"><h2>Defining the requirements</h2>
    <p>Before designing the assembly, we set measurable targets for phone compatibility, payload, rotational freedom and portability. These were design requirements, not verified prototype measurements.</p>
    <dl class="gimbal-specs"><div><dt>Payload target</dt><dd>400 g</dd></div><div><dt>Phone width</dt><dd>55–100 mm</dd></div><div><dt>Phone thickness</dt><dd>6–15 mm</dd></div><div><dt>Device weight target</dt><dd>≤ 1.2 kg</dd></div><div><dt>Maximum length</dt><dd>400 mm</dd></div><div><dt>Axis travel targets</dt><dd>Yaw ±360° · Roll ±90° · Pitch ±120°</dd></div></dl>
    </section>
    <section class="case-section"><h2>Designing the mechanical assembly</h2>
    <p>The adjustable grip uses a threaded screw, a bearing, a stopper and guide rails to move the two jaws while keeping the phone supported. The grip attaches to the first motor, and two aluminium arms connect the remaining motors to the base.</p>
    <figure class="ur-figure gimbal-views"><div><img src="../assets/gimbal-phone-grip.png" alt="Adjustable phone grip with threaded screw and parallel guide rails" loading="lazy"><span>Adjustable phone clamp</span></div><div><img src="../assets/gimbal-motor-assembly.png" alt="Three motor gimbal assembly before installation of protective shrouds" loading="lazy"><span>Motor and arm assembly</span></div><figcaption>Original CAD views from the assembly instructions.</figcaption></figure>
    <p>We provided openings in the motor arms for routing cables and designed protective shrouds to cover the connections. The mounting plate joins the lower motor to the two-handled enclosure, which houses the battery, battery retainers, joystick and button board.</p>
    <figure class="ur-figure gimbal-views"><div><img src="../assets/gimbal-shrouds.png" alt="Motor arms fitted with protective shrouds" loading="lazy"><span>Protective shrouds</span></div><div><img src="../assets/gimbal-electronics.png" alt="Gimbal body open, showing battery compartment, joystick and button board" loading="lazy"><span>Internal component layout</span></div></figure>
    </section>
    <section class="case-section"><h2>Design for manufacturing</h2>
    <p>The mechanical design was documented with dimensioned SolidWorks drawings for individual components and a bill of materials. The main arms specify 6061 aluminium, ISO 2768-M general tolerances, datum references, geometric tolerances and countersunk mounting holes. These details communicate how the parts should be made and inspected, rather than leaving the manufacturing process to interpretation of the 3D model.</p>
    <figure class="ur-figure gimbal-drawing"><a href="../assets/gimbal-primary-arm-drawing.pdf" target="_blank" rel="noopener"><img src="../assets/gimbal-primary-arm-drawing.png" alt="Primary arm engineering drawing with dimensions, hole callouts, datums and geometric tolerances" loading="lazy"></a><figcaption>Primary arm manufacturing drawing. Open the original PDF for full-size detail.</figcaption></figure>
    <p>The global bill of materials specifies three motors and standard fasteners, including 63 M3 flathead screws and four M2 screws. We also documented a step-by-step assembly sequence, starting with the grip, joining the motors and arms, then mounting the gimbal to the body and closing the enclosure.</p>
    </section>
    <section class="case-section"><h2>Where the project ended</h2>
    <p>The final deliverables were the complete SolidWorks assembly and component models, manufacturing drawings, bills of materials, a specification sheet and an illustrated assembly manual. The mechanical design was the scope of the course project. Electronics, firmware, closed-loop stabilisation and physical performance validation were outside the documented scope; specifications such as IP67, drop resistance and battery runtime remain targets rather than measured outcomes.</p>
    </section>
    <section class="case-section case-resources"><h2>Design documentation</h2>
    <p><a class="text-link" href="../assets/gimbal-assembly-manual.pdf">Assembly manual (PDF) ↗</a></p>
    <p><a class="text-link" href="../assets/gimbal-specification.pdf">Project specification (PDF) ↗</a></p>
    <p><a class="text-link" href="../assets/gimbal-bill-of-materials.pdf">Global bill of materials (PDF) ↗</a></p>
    <p><a class="text-link" href="../assets/gimbal-primary-arm-drawing.pdf">Primary arm drawing (PDF) ↗</a></p>
    <p><a class="text-link" href="../assets/gimbal-secondary-arm-drawing.pdf">Secondary arm drawing (PDF) ↗</a></p>
    </section>
    </div></article>'''


def p300_case(p):
    from json import loads
    data=loads((P/'assets'/'p300-aggregate.json').read_text())
    cells=''.join(f'<button type="button" class="p300-cell" data-cell="{i}" aria-pressed="{"true" if i==6 else "false"}">{ch}</button>' for i,ch in enumerate('ABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789'))
    channelopts=''.join(f'<option value="{i}" {"selected" if c=="PO8" else ""}>{c}</option>' for i,c in enumerate(data['channels']))
    bars=''.join(f'<div class="p300-bar-row"><span>{r["channel"]}</span><div class="p300-bar-track"><i style="width:{float(r["target_minus_non_target_uv"])*100:.2f}%"></i></div><strong>{float(r["target_minus_non_target_uv"]):.3f}</strong></div>' for r in data['metrics'])
    variance=data['pca']['individual_explained_variance']
    components=''.join(f'<div class="p300-bar-row"><span>PC{i+1}</span><div class="p300-bar-track"><i class="{"p300-retained" if i<2 else "p300-discarded"}" style="width:{v*100:.2f}%"></i></div><strong>{v*100:.1f}%</strong></div>' for i,v in enumerate(variance))
    comparisons=''.join(f'<div class="p300-pca-row"><span>{c}</span><div class="p300-twin-bars"><div><i style="width:{data["pca"]["q2_original_window_differences_uv"][c]*100:.2f}%"></i><b>{data["pca"]["q2_original_window_differences_uv"][c]:.3f}</b></div><div><i style="width:{data["pca"]["q2_reconstructed_window_differences_uv"][c]*100:.2f}%"></i><b>{data["pca"]["q2_reconstructed_window_differences_uv"][c]:.3f}</b></div></div></div>' for c in data['channels'])
    return f'''<article class="detail p300-case">
    <a href="../work.html" class="text-link back">← All work</a><h1>{p[1]}</h1>
    <div class="case-narrative">
    <p class="case-credit">Signal Processing final project with Daniel Engelberg · Technion · 2026</p>
    <section class="case-section"><h2>Can we detect which letter someone is paying attention to?</h2>
    <p>A brain-computer interface (BCI) uses signals from the brain to interact with a machine. In a P300 speller, a person concentrates on a character while rows and columns on a screen are highlighted. A highlight containing the desired character is more meaningful to the person and can evoke a small, delayed positive electrical response in the EEG, known as the P300.</p>
    <p>This project asks whether signal processing can reveal that response in a recorded experiment. We analysed real EEG data from one participant, comparing five ways to distinguish target from non-target flashes.</p>
    <figure class="p300-panel" data-speller>
    <figcaption><strong>Try the speller principle</strong><span>Select the letter you want to focus on, then choose a row or column to highlight. This is an explanatory model, not a live EEG recording.</span></figcaption>
    <div class="p300-speller-layout"><div class="p300-letter-grid" aria-label="Choose an attended character">{cells}</div>
    <div class="p300-speller-controls"><label for="p300-group">Highlighted group</label><select id="p300-group"><optgroup label="Rows">{''.join(f'<option value="r{i}" {"selected" if i==1 else ""}>Row {i+1}</option>' for i in range(6))}</optgroup><optgroup label="Columns">{''.join(f'<option value="c{i}">Column {i+1}</option>' for i in range(6))}</optgroup></select>
    <p class="p300-speller-result" aria-live="polite"><strong data-speller-status>Target</strong><span data-speller-description>The highlighted row contains G, your attended character.</span></p>
    <div class="p300-legend"><span><i class="p300-attention-key"></i>Attended character</span><span><i class="p300-highlight-key"></i>Highlighted group</span></div></div></div>
    <p class="p300-small">Each complete sequence contains 12 groups: six rows and six columns. Exactly two contain the target character. The actual experiment repeated all 12 groups ten times per character.</p>
    </figure></section>
    <section class="case-section"><h2>From continuous EEG to comparable responses</h2>
    <p>The dataset contains eight electrodes recording small voltage fluctuations from the scalp. We used Subject 01 of the P300 sampling dataset, a recording of 35 character trials lasting approximately 23.9 minutes.</p>
    <dl class="p300-stats"><div><dt>EEG channels</dt><dd>8</dd></div><div><dt>Sampling rate</dt><dd>250 Hz</dd></div><div><dt>Flash events</dt><dd>4,200</dd></div><div><dt>Target / non-target</dt><dd>700 / 3,500</dd></div></dl>
    <div class="p300-pipeline" aria-label="EEG processing pipeline"><div><strong>Continuous EEG</strong><span>Remove the mean of each channel</span></div><span aria-hidden="true">→</span><div><strong>Band-pass</strong><span>0.1–20 Hz, Butterworth, zero phase</span></div><span aria-hidden="true">→</span><div><strong>Segment</strong><span>Align one second of signal to each flash</span></div><span aria-hidden="true">→</span><div><strong>Baseline</strong><span>Subtract the pre-flash mean</span></div></div>
    <figure class="p300-panel"><figcaption><strong>How an epoch is defined</strong><span>Each flash becomes one aligned one-second window with 250 samples.</span></figcaption><div class="p300-timeline"><div class="p300-before">Before flash<br>50 samples</div><div class="p300-after"><span>After flash · 200 samples</span><div class="p300-window">P300 comparison<br>300–600 ms</div></div><div class="p300-flash-marker">Flash</div></div><div class="p300-time-labels"><span>−200 ms</span><span>0</span><span>800 ms</span></div><p class="p300-small">We filtered the continuous signal before cutting it into epochs, using forward–backward filtering to preserve response timing. All 4,200 epochs were retained; no artifact-based rejection was applied.</p></figure>
    </section>
    <section class="case-section"><h2>Finding the response through averaging</h2>
    <p>One EEG response is difficult to interpret because unrelated brain activity and measurement noise are much larger than the signal we want. If we align repeated flashes at time zero and average them, consistently timed responses remain while some unrelated fluctuations cancel out.</p>
    <figure class="p300-panel" data-erp><figcaption><strong>Explore the actual averaged EEG</strong><span>Choose an electrode and the number of epochs from each class. Partial averages use the first N epochs in recording order, not simulated signals.</span></figcaption>
    <div class="p300-controls"><label>Electrode<select data-erp-channel>{channelopts}</select></label><label>Epochs per class<select data-erp-count><option value="20">20 each</option><option value="100">100 each</option><option value="400">400 each</option><option value="all" selected>All epochs</option></select></label><label>View<select data-erp-mode><option value="classes">Class averages</option><option value="difference">Target − non-target</option></select></label></div>
    <div class="p300-legend" data-erp-legend><span><i class="p300-target-key"></i>Target</span><span><i class="p300-other-key"></i>Non-target</span></div>
    <svg class="p300-chart" data-erp-chart viewBox="0 0 680 320" role="img" aria-label="Measured EEG average versus time"></svg>
    <p class="p300-chart-note" data-erp-note aria-live="polite">700 target and 3,500 non-target epochs, PO8.</p><noscript><p>Enable JavaScript to explore the measured traces. The full report contains the original plots.</p></noscript>
    </figure>
    <p>The shaded interval is the predefined 300–600 ms comparison window. Responses to nearby flashes overlap: the median interval between distinct flash onsets was about 252 ms. That is why the curves oscillate rather than showing one perfectly isolated peak.</p>
    <figure class="p300-panel"><figcaption><strong>Where is the target response strongest?</strong><span>Average target-minus-non-target voltage in the 300–600 ms window, in µV. Each bar uses all epochs.</span></figcaption><div class="p300-bars">{bars}</div><div class="p300-bar-axis"><span>0 µV</span><span>1 µV</span></div></figure>
    <p>PO8 (0.857 µV) and Oz (0.832 µV) had the largest delayed mean differences. Pz showed a positive difference too, but it was not the strongest electrode for this participant. Time-domain averaging was the clearest way to show the response.</p></section>
    <section class="case-section"><h2>Looking at frequency instead of time</h2>
    <p>Power spectral density (PSD) describes how signal power is distributed over frequency. We used Welch's method: split each epoch into overlapping Hann-windowed segments, compute their spectra and average them. Shorter segments improve averaging but give coarser frequency resolution; longer segments give more detail with fewer segments.</p>
    <figure class="p300-panel" data-psd><figcaption><strong>Explore Welch PSD resolution</strong><span>These are the measured class-average spectra for the chosen electrode. Change segment length to see the trade-off.</span></figcaption><div class="p300-controls"><label>Electrode<select data-psd-channel>{channelopts}</select></label><label>Segment length<select data-psd-length><option value="62">62 samples</option><option value="125" selected>125 samples</option><option value="250">250 samples</option></select></label></div><div class="p300-legend"><span><i class="p300-target-key"></i>Target</span><span><i class="p300-other-key"></i>Non-target</span></div><svg class="p300-chart" data-psd-chart viewBox="0 0 680 320" role="img" aria-label="Measured power spectral density"></svg><p class="p300-chart-note" data-psd-note aria-live="polite">125 samples: 2 Hz frequency spacing; 2 segments per epoch.</p></figure>
    <p>Posterior channels PO7, PO8 and Oz showed greater target power around 2–8 Hz, supporting the time-domain finding. However, the spectra overlapped at many frequencies, so PSD was less direct than the averaged ERP.</p></section>
    <section class="case-section"><h2>Do different electrodes move together?</h2><p>We also tried cross-correlation (similarity as one signal is shifted in time) and coherence (similarity at individual frequencies). Both found some differences, but they were smaller or less consistent than the time-aligned class averages.</p>
    <div class="p300-pair-compare"><div><h3>PO7–PO8 cross-correlation</h3><p class="p300-small">Mean maximum correlation over ±80 ms lags (0–600 ms window)</p><div class="p300-bar-row"><span>Target</span><div class="p300-bar-track"><i style="width:71.045%"></i></div><strong>0.710</strong></div><div class="p300-bar-row"><span>Non-target</span><div class="p300-bar-track"><i class="p300-muted-bar" style="width:67.353%"></i></div><strong>0.674</strong></div></div><div><h3>Coherence</h3><p>Differences depended on the electrode pair and frequency. The largest target/non-target difference was −0.130 at 6.67 Hz for Pz–Oz; pre/post-flash differences were smaller (maximum absolute difference 0.028).</p></div></div>
    <p>Neither method clearly identified whether a current flash was present or absent, partly because the pre-flash interval often contains a response to an earlier flash.</p></section>
    <section class="case-section"><h2>Can we keep less data without losing the response?</h2>
    <p>Principal component analysis (PCA) finds new directions that capture the largest shared variations across the eight EEG channels. We retained enough components to preserve at least 90% of the total variance, reconstructed the continuous EEG and repeated the averaging and PSD analyses.</p>
    <figure class="p300-panel"><figcaption><strong>Two components retain 92.5% of the variance</strong><span>Share of total variance explained by each principal component. The first two were retained.</span></figcaption><div class="p300-bars">{components}</div><div class="p300-bar-axis"><span>0%</span><span>100%</span></div><p class="p300-small">Eight original channels → two retained components → reconstruction into eight channels.</p></figure>
    <figure class="p300-panel"><figcaption><strong>Compression does not necessarily preserve the useful signal</strong><span>Mean target-minus-non-target amplitude in the same 300–600 ms window (µV).</span></figcaption><div class="p300-legend"><span><i class="p300-target-key"></i>Original</span><span><i class="p300-other-key"></i>PCA reconstructed</span></div><div class="p300-pca-bars">{comparisons}</div><div class="p300-bar-axis"><span>0 µV</span><span>1 µV</span></div></figure>
    <p>After reconstruction, the strongest original differences dropped: PO8 from 0.857 to 0.472 µV, and Oz from 0.832 to 0.486 µV. PCA kept most total variance, but the information that best distinguished target status was not necessarily the highest-variance information.</p></section>
    <section class="case-section"><h2>What we learned</h2><p>For this participant, time-domain averaging was the most suitable method for understanding target-related differences. PSD supported the finding, while cross-correlation and coherence produced weaker or inconsistent evidence. PCA offered dimensionality reduction but reduced the strongest spatial differences.</p><p>This was an offline, single-participant analysis, not a trained speller or a validated classifier. We did not measure letter-decoding accuracy, generalisation to other participants, or real-time performance. The zero-phase filtering requires future samples. A practical BCI would need causal processing and an independently evaluated decoding algorithm.</p></section>
    <section class="case-section case-resources"><h2>Report and analysis data</h2><p><a class="text-link" href="../assets/p300-report.pdf">Final technical report (PDF) ↗</a></p><p><a class="text-link" href="../assets/p300-aggregate.json">Aggregate data used in the interactive charts (JSON) ↗</a></p><p><a class="text-link" href="https://www.kaggle.com/datasets/rramele/p300samplingdataset">Original P300 sampling dataset ↗</a></p><p class="p300-small">Data: P300-Dataset (RRID:SCR_015977), a publicly downloadable anonymous neuroscience dataset listed under CC0 (public domain) in the <a class="text-link" href="https://scicrunch.org/ASWG/data/record/nlx_144509-1/RRID%3ASCR_015977/resolver?i=rrid%3Ascr_015977&amp;q=%2A">SciCrunch Registry</a>. Website charts contain aggregate class averages, not individual raw epochs.</p></section>
    </div>
    <script type="application/json" id="p300-data">{(P/'assets'/'p300-aggregate.json').read_text()}</script><script src="../assets/p300-interactive.js" defer></script></article>'''


for p in projects:
    if p[0]=="p300":
        (P/'projects'/'p300.html').write_text(shell(p[1],"Work",p300_case(p),"../"))
        continue
    if p[0]=="gimbal":
        (P/'projects'/'gimbal.html').write_text(shell(p[1],"Work",gimbal_case(p),"../"))
        continue
    if p[0]=="truck-trailer":
        (P/'projects'/f'{p[0]}.html').write_text(shell(p[1],"Work",truck_case(p),"../"))
        continue
    if p[0]=="robotics":
        (P/'projects'/f'{p[0]}.html').write_text(shell(p[1],"Work",robotics_case(p),"../"))
        continue
    if p[0]=="electronics-cooling":
        (P/'projects'/f'{p[0]}.html').write_text(shell(p[1],"Work",pcb_case(p),"../"))
        continue
    if p[0]=="thermal-pinn":
        (P/'projects'/f'{p[0]}.html').write_text(shell(p[1],"Work",thermal_case(p),"../"))
        continue
    overview="".join(f"<p>{escape(paragraph)}</p>" for paragraph in p[5].split("\n\n"))
    body=f'<article class="detail"><a href="../work.html" class="text-link back">← All work</a><h1>{p[1]}</h1><p class="meta">{p[3]}</p><p class="lede">{p[4]}</p>{art(p,"../",True)}<div class="body-copy"><h2>Project overview</h2>{overview}'
    if p[7]:body+=f'<p><a class="text-link" href="{p[7]}">View repository ↗</a></p>'
    body+='</div></article>'
    (P/'projects'/f'{p[0]}.html').write_text(shell(p[1],"Work",body,"../"))
