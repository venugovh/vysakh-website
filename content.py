"""All site content lives here. Sources: PhD CV, dissertation defense decks, class lecture,
TFEC-2024-50751 paper, Google Scholar / ASME listings, and the Google Sites draft.
Edit, then run `python3 build.py`."""

NAME = "Vysakh Venugopal"
SITE = "https://vysakhvenugopal.com"
TITLE = "Lead Engineer, GE Aerospace Research"
SCHOLAR = "https://scholar.google.com/citations?user=OyPZyR4AAAAJ"
EMAIL = ""            # intentionally not shown
LINKEDIN = "https://www.linkedin.com/in/venugopalvysakh"
ORCID = ""            # PLACEHOLDER: orcid.org/...
RESEARCHGATE = ""     # PLACEHOLDER: researchgate.net/profile/...

# ------------------------------------------------------------------ publications
# k = theme keys used for filtering. Add "url" when there is no DOI.
PUBS = [
 dict(id="msec2024-depowder", year=2024, k="dfam",
      title="Entrapped powder removal using a graph-based orientation sequence optimization for powder bed fusion additive manufacturing processes",
      authors="V. Venugopal, P. Farahmand, G. Satoh, S. Anand",
      venue="Proc. ASME MSEC 2024 (held jointly with NAMRC 52), Vol. 1, MSEC2024-124367", doi="",
      url="https://asmedigitalcollection.asme.org/MSEC/proceedings-abstract/MSEC2024/88100/V001T01A022/1203179"),
 dict(id="msec2024-hx", year=2024, k="ml",
      title="Design for additive manufacturing constrained topology optimization of liquid-to-air heat exchangers with ML-based turbulent flow considerations",
      authors="B. Zhang, V. Venugopal, M. Tripathi, N. Chandran, N. Sanaei, L. Ware, P. Khare, S. Anand",
      venue="Proc. ASME MSEC 2024, MSEC2024-122417", doi=""),
 dict(id="tfec2024", year=2024, k="ml",
      title="Machine-learned turbulence model for topology optimization-based heat exchanger design framework",
      authors="M. Tripathi, B. Zhang, V. Venugopal, N. Chandran, L. Ware, N. Sanaei, S. Anand, P. Khare",
      venue="9th Thermal and Fluids Engineering Conference (TFEC 2024), TFEC-2024-50751", doi=""),
 dict(id="rl2023", year=2023, k="ml to",
      title="Structural and thermal generative design using reinforcement learning-based search strategy for additive manufacturing",
      authors="V. Venugopal, S. Anand", venue="Manufacturing Letters, vol. 35, pp. 564–575 (NAMRC 51)", doi="10.1016/j.mfglet.2023.08.030"),
 dict(id="acta2023", year=2023, k="med",
      title="Toward global availability of low-cost, patient-specific cranial implants: creation and validation of automated CranialRebuild freeware application",
      authors="A. Xu, V. Venugopal, M. R. Aryal, et al.", venue="Acta Neurochirurgica, vol. 165, pp. 2219–2224", doi="10.1007/s00701-023-05663-x"),
 dict(id="jmse2022", year=2022, k="to dfam",
      title="Integration of design for additive manufacturing constraints with multimaterial topology optimization of lattice structures for optimized thermal and mechanical properties",
      authors="V. Venugopal, M. McConaha, S. Anand", venue="Journal of Manufacturing Science and Engineering, vol. 144", doi="10.1115/1.4052193"),
 dict(id="mmto2021", year=2021, k="to",
      title="Multi-material topology optimization using variable density lattice structures for additive manufacturing",
      authors="V. Venugopal, N. Hertlein, S. Anand", venue="Procedia Manufacturing, vol. 53, pp. 327–337 (NAMRC 49)", doi="10.1016/j.promfg.2021.06.089"),
 dict(id="cranial2021", year=2021, k="med",
      title="Image processing-based method for automatic design of patient-specific cranial implant for additive manufacturing",
      authors="V. Venugopal, O. Ghalsasi, M. McConaha, A. Xu, J. Forbes, S. Anand", venue="Procedia Manufacturing, vol. 53, pp. 375–386 (NAMRC 49)", doi="10.1016/j.promfg.2021.06.090"),
 dict(id="selfsup2021", year=2021, k="to dfam",
      title="Design tool for topology optimization of self supporting variable density lattice structures for additive manufacturing",
      authors="M. McConaha, V. Venugopal, S. Anand", venue="Journal of Manufacturing Science and Engineering, vol. 143", doi="10.1115/1.4049507"),
 dict(id="access2020", year=2020, k="dfam to",
      title="Integration of machine tool accessibility of support structures with topology optimization for additive manufacturing",
      authors="M. McConaha, V. Venugopal, S. Anand", venue="Procedia Manufacturing, vol. 48, pp. 634–642 (NAMRC 48)", doi="10.1016/j.promfg.2020.05.092"),
 dict(id="hbn2020", year=2020, k="ml",
      title="Prediction of selective laser melting part quality using hybrid Bayesian network",
      authors="N. Hertlein, S. Deshpande, V. Venugopal, M. Kumar, S. Anand", venue="Additive Manufacturing, vol. 32, 101089", doi="10.1016/j.addma.2020.101089"),
 dict(id="msec2019", year=2019, k="to",
      title="Topology optimization for multi-material lattice structures with tailorable material properties for additive manufacturing",
      authors="V. Venugopal, M. McConaha, S. Anand", venue="Proc. ASME MSEC 2019, Vol. 1", doi="10.1115/MSEC2019-2989"),
]
THESES = [
 dict(year=2023, title="Design Optimization and Machine Learning Methods for Additive Manufacturing",
      kind="Ph.D. dissertation, University of Cincinnati · advisor Prof. Sam Anand"),
 dict(year=2019, title="Design of Multi-Material Lattice Structures with Tailorable Material Properties using Density-Based Topology Optimization",
      kind="M.S. thesis, University of Cincinnati · advisor Prof. Sam Anand",
      url="https://rave.ohiolink.edu/etdc/view?acc_num=ucin1553252070840125"),
]
PATENT = "Provisional patent application for automatic cranial implant design software, filed through the UC Digital Innovation Hub"

# ------------------------------------------------------------------ research themes
THEMES = [
 dict(slug="to", num="01", title="Topology optimization & lattice structures", short="Topology optimization",
   thumb="theme-to.jpg",
   blurb="Single- and multi-material topology optimization with variable-density lattices for combined structural and thermal performance.",
   intro=["Topology optimization decides where material should go inside a design space so a part meets its stiffness, weight and thermal targets. Additive manufacturing can build the organic shapes it produces, but only if the optimizer respects what the printer can make.",
          "My work uses lattices whose density maps to a real, printable unit cell, and extends the approach to two materials, so one design can balance stiffness against heat transfer and thermal expansion."],
   demo="to", demo_title="Try it: topology optimization in your browser", demo_hint="Change a slider to re-optimize",
   demo_controls='''<label>Volume fraction <input type="range" id="to-vol" min="0.2" max="0.6" step="0.05" value="0.4"><output for="to-vol"></output></label>
<label>Filter radius <input type="range" id="to-rmin" min="1.2" max="3.5" step="0.1" value="1.8"><output for="to-rmin"></output></label>
<label>Problem <select id="to-prob"><option value="mbb">Simply supported beam</option><option value="cant">Cantilever</option></select></label>
<label>Load height <input type="range" id="to-load" min="0" max="1" step="0.05" value="1"><output for="to-load"></output></label>
<button class="btn sm" id="to-run" type="button">Restart</button>''',
   demo_cap="A small single-material example of density-based topology optimization. Choose how much material to use, and the optimizer finds the stiffest layout for the load shown in orange. On the cantilever, click the canvas to move the load.",
   projects=["ms-lattice","mm-lattice-to"]),
 dict(slug="dfam", num="02", title="Design for AM & post-processing", short="Design for AM",
   thumb="theme-dfam.jpg",
   blurb="Bringing post-processing into the design model: tool-accessible supports, trapped-powder detection and automated depowdering.",
   intro=["Removing supports and trapped powder, machining and cleaning drive much of the cost and lead time of additively manufactured parts, yet they are usually considered only after a design is frozen.",
          "These projects bring those steps forward into the digital model, so designers can see and solve post-processing problems before anything is printed."],
   demo="lattice", demo_title="Try it: build orientation and overhangs", demo_hint="Hover a cell · rotate the build direction",
   demo_controls='''<label>Cells <input type="range" id="la-cells" min="6" max="20" step="1" value="12"><output for="la-cells"></output></label>
<label>Density grading <input type="range" id="la-grade" min="0" max="1" step="0.05" value="0.6"><output for="la-grade"></output></label>
<label>Max overhang (°) <input type="range" id="la-angle" min="30" max="70" step="1" value="45"><output for="la-angle"></output></label>
<label>Build direction (°) <input type="range" id="la-build" min="-90" max="90" step="5" value="0"><output for="la-build"></output></label>''',
   demo_cap="Why orientation matters: struts that lean too far from the build direction (orange) would need support material. Rotating the part changes how many supports are needed without changing the design.",
   projects=["support-access","powder-metric","depowdering"]),
 dict(slug="ml", num="03", title="Machine learning for design & manufacturing", short="ML for design",
   thumb="theme-ml.jpg",
   blurb="Reinforcement-learning generative design, machine-learned turbulence models for heat-exchanger optimization, and process–quality prediction.",
   intro=["I use machine learning where it removes a real bottleneck: exploring many good designs instead of one, replacing an expensive flow simulation inside an optimization loop, or linking process settings to part quality.",
          "In each case the model sits inside an engineering decision, so it has to be physically grounded and accurate enough to act on."],
   demo="hull", demo_title="Try it: is this part-quality target realistic? (3D)", demo_hint="Drag to rotate · move the target · change the weights",
   demo_controls='<label>UTS, build dir. (MPa) <input type="range" id="hu-uts" min="540" max="700" step="1" value="675"><output for="hu-uts"></output></label>\n<label>Hardness (HRB) <input type="range" id="hu-h" min="30" max="120" step="1" value="60"><output for="hu-h"></output></label>\n<label>Density (%) <input type="range" id="hu-d" min="75" max="102" step="0.5" value="80"><output for="hu-d"></output></label>\n<label>Weight: UTS <input type="range" id="hu-wu" min="1" max="10" step="1" value="5"><output for="hu-wu"></output></label>\n<label>Weight: hardness <input type="range" id="hu-wh" min="1" max="10" step="1" value="1"><output for="hu-wh"></output></label>\n<label>Weight: density <input type="range" id="hu-wd" min="1" max="10" step="1" value="1"><output for="hu-wd"></output></label>\n<span style="display:flex;gap:6px;flex-wrap:wrap">Paper examples: <button class="btn sm" type="button" data-preset="675,60,80,5,1,1">5 : 1 : 1</button><button class="btn sm" type="button" data-preset="675,60,80,2,6,3">2 : 6 : 3</button><button class="btn sm" type="button" data-preset="675,60,80,1,1,1">1 : 1 : 1</button><button class="btn sm" type="button" data-preset="600,95,99,1,1,1">A realistic target</button></span>\n<span style="display:flex;gap:6px;flex-wrap:wrap">View: <button class="btn sm" type="button" data-view="iso">3D</button><button class="btn sm" type="button" data-view="top">Top</button><button class="btn sm" type="button" data-view="front">Front</button><button class="btn sm" type="button" data-view="side">Side</button></span>',
   demo_cap="From Hertlein, Deshpande, Venugopal, Kumar and Anand, Additive Manufacturing (2020). Before the Bayesian network predicts anything, a requested combination of part-quality targets is checked against the convex hull of the training data built from published 316L SLM experiments. If the target lies outside, the tool recommends the closest realistic target, and the weights decide which properties should change least (higher weight means less change). The hull drawn here is reconstructed from the paper's published figure, because the training data are not public. It reproduces the paper's three worked examples to within 2 MPa, 1 HRB and 0.5% density. Drag to rotate.",
   projects=["rl-generative","hx-ml","bayes-slm"]),
 dict(slug="med", num="04", title="Medical devices & computational geometry", short="Medical devices",
   thumb="theme-med.jpg",
   blurb="Open-source software that designs patient-specific cranial implants and molds automatically from CT scans.",
   intro=["Patient-specific cranial implants restore the skull after surgery, but commercially designed implants are expensive and slow to obtain, particularly in low- and middle-income settings.",
          "With the University of Cincinnati College of Medicine, I developed software that creates the implant and a printable mold directly from patient CT data, without manual CAD work."],
   demo="cranial", demo_title="Try it: rebuilding a defect by mirroring", demo_hint="Move the defect · toggle implant and mold",
   demo_controls='''<label>Defect position (°) <input type="range" id="cr-ang" min="10" max="80" step="1" value="40"><output for="cr-ang"></output></label>
<label>Defect size (°) <input type="range" id="cr-size" min="15" max="90" step="1" value="45"><output for="cr-size"></output></label>
<label>Bone thickness <input type="range" id="cr-thick" min="8" max="22" step="1" value="14"><output for="cr-thick"></output></label>
<label>Show <select id="cr-show"><option value="implant">Implant</option><option value="mold">Negative mold</option><option value="defect">Defect only</option></select></label>''',
   demo_cap="A simple 2D picture of the idea: the missing bone is rebuilt from the mirror image of the healthy side of the skull.",
   projects=["cranial"]),
]

# ------------------------------------------------------------------ projects (overview level)
# fig: (file, caption, credit)
PROJECTS = {
 "ms-lattice": dict(theme="to", title="Multi-material lattice unit cells with tailorable properties", period="M.S. research",
   thumb="ms-unitcell.jpg", tag="MSEC 2019 · JMSE",
   summary="Lattice unit cells made of two materials, designed for high stiffness, low thermal expansion and low thermal conductivity, and printable without supports.",
   body=["Aerospace parts need to carry load, stay dimensionally stable as temperatures change and weigh as little as possible. This work used the design freedom of additive manufacturing to tailor those properties inside a single lattice cell made from two materials.",
         "A topology-optimization framework distributes the two materials within the cell to reach the target properties. Manufacturing rules keep the cells self-supporting for directed energy deposition. Simulations confirmed that the optimized cells behave as intended."],
   figs=[("ms-unitcell.jpg","An optimized two-material lattice unit cell.","Venugopal et al.")],
   kpis=[("2 materials","combined in one lattice cell"),("3 properties","stiffness, thermal expansion and conductivity"),("No supports","self-supporting for directed energy deposition")],
   papers=["msec2019","jmse2022"], thesis=True,
   aside=[("Sponsor","Ohio Federal Research Network & University of Dayton Research Institute")]),
 "mm-lattice-to": dict(theme="to", title="Multi-material topology optimization with variable-density lattices", period="Dissertation research",
   thumb="mm-lattice-to.jpg", tag="Procedia Manufacturing 2021",
   summary="Distributes lattice density and two materials across a part to balance stiffness against heat transfer.",
   body=["Some parts, such as thermoelectric generators, must be stiff and also move heat well, and these goals pull material in different directions.",
         "This work builds a model of how real, printable lattices behave across a range of densities, then lets the optimizer decide where the part should be dense or open and which of two metals to use. Lattice densities stay within a printable range throughout."],
   figs=[("ch1-results.jpg","Stiffness-focused (A, D), heat-focused (B, E) and balanced (C, F) designs.","Venugopal et al.")],
   kpis=[("36–44%","lower thermal resistance than stiffness-only designs"),("< 10%","stiffness given up for the balanced design")],
   papers=["mmto2021","jmse2022","selfsup2021"],
   aside=[("Materials","Invar and structural steel")]),
 "support-access": dict(theme="dfam", title="Machine-tool-accessible support structures", period="Dissertation research",
   thumb="support-access.jpg", tag="Procedia Manufacturing 2020",
   summary="Topology optimization that keeps every support structure reachable by a machine tool, so supports can be removed in one setup.",
   body=["Optimized parts often hide support structures where no tool can reach, which makes removing them slow, costly or impossible.",
         "This work adds a manufacturing check to the optimization: as the design evolves, it makes sure a machining tool can reach every support. The optimizer opens access paths while keeping the part stiff."],
   figs=[("ch2-res40.jpg","A conventional design next to a fully tool-accessible design, with 3D-printed prototypes (supports in green).","Venugopal et al.")],
   kpis=[("100%","of supports reachable by the tool"),("< 5%","increase in compliance in the cases studied")],
   papers=["access2020"],
   aside=[]),
 "powder-metric": dict(theme="dfam", title="Trapped-powder detection and complexity scoring", period="Dissertation research",
   thumb="powder-metric.jpg", tag="Raytheon Technologies Research Center",
   summary="Finds powder that will be trapped inside a powder-bed fusion part directly from its CAD file, and scores how hard it will be to remove.",
   body=["Unfused powder trapped inside powder-bed fusion parts is a safety and quality risk, and it is usually found only after printing.",
         "This method reads the part's geometry, finds the enclosed regions where powder will collect, and combines the geometric features that make depowdering difficult into one complexity score. On industrial cold-plate parts, the high-scoring regions matched where CT scans showed trapped powder."],
   figs=[("ch4-metric.jpg","Complexity score on a cold-plate part: warmer colors mark regions that are harder to clean.","Venugopal et al.")],
   kpis=[("1 score","to compare and rank design options"),("CT-validated","on industrial cold-plate parts")],
   papers=[],
   aside=[("Sponsor","Raytheon Technologies Research Center")]),
 "depowdering": dict(theme="dfam", title="Automated depowdering by part rotation", period="Dissertation research",
   thumb="depowdering.jpg", tag="ASME MSEC 2024",
   summary="Automatically plans the sequence of part rotations that drains all trapped powder.",
   body=["Depowdering is usually manual trial-and-error tumbling. It is slow, adds lead time, and leftover powder can cause problems during heat treatment.",
         "Building on the trapped-powder detection, this method traces the paths powder can take to each exit and plans a short sequence of rotations that lets gravity drain it all, with no manual trial and error."],
   figs=[("ch5-manifold.jpg","Exhaust manifold with trapped-powder regions and the paths powder takes to the exit.","Venugopal et al."),
         ("ch5-sequence.jpg","The planned sequence of orientations empties the manifold.","Venugopal et al.")],
   kpis=[("100%","of trapped powder removed in the test part"),("6","rotations for the exhaust manifold"),("1–2 min","to plan, fully automatic")],
   papers=["msec2024-depowder"],
   aside=[("Sponsor","Raytheon Technologies Research Center")]),
 "rl-generative": dict(theme="ml", title="Reinforcement-learning generative design", period="Dissertation research",
   thumb="rl-generative.jpg", tag="Manufacturing Letters 2023",
   summary="One optimization run produces many diverse, printable, high-performing designs, without any training data.",
   body=["Conventional topology optimization returns a single design. Neural-network alternatives need large training sets of optimized designs, which are expensive to produce.",
         "This work lets the optimizer learn as it runs, using a reinforcement-learning search strategy that steers each new design away from earlier ones while manufacturing rules keep every design printable. Engineers get a menu of good options to choose from by manufacturability, cost or appearance."],
   figs=[("ch3-cantilever.jpg","Diverse cantilever designs from a single run.","Venugopal & Anand"),
         ("ch3-heatsinks.jpg","Diverse heat-sink designs with similar thermal performance.","Venugopal & Anand")],
   kpis=[("15%","lower compliance than the benchmark design (best 2D cantilever)"),("Up to 51%","less support material (3D cantilever)"),("~5 min","for 30 design variations"),("No training data","needed")],
   papers=["rl2023"],
   aside=[]),
 "hx-ml": dict(theme="ml", title="Heat-exchanger topology optimization with a machine-learned turbulence model", period="University of Cincinnati – Eaton project",
   thumb="hx-to.jpg", tag="TFEC 2024 · ASME MSEC 2024",
   summary="Topology-optimized, additively manufactured liquid-to-air heat exchangers, with a machine-learned turbulence model that makes turbulent airflow practical to include in the optimization.",
   body=["Additive manufacturing makes it possible to build “organic” heat exchangers whose shapes are not fixed in advance, instead of conventional tube-and-fin designs. In this University of Cincinnati–Eaton project, a design-for-AM-constrained topology optimization framework generates liquid-to-air heat exchangers. The hot side is an ethylene glycol–water coolant, and the cold side is turbulent airflow.",
         "Fully resolving turbulence inside every optimization step is too expensive, so the team trained a Gaussian-process model on high-fidelity simulations of preliminary designs. Its predictions of turbulent behavior then feed a much cheaper flow model inside the optimization loop. Tested against the high-fidelity simulations, it predicted outlet temperatures within 2%.",
         "My contributions centered on the design-for-AM-constrained, multi-physics topology optimization, implemented in C++ with PETSc on high-performance computing, and on a fast generative-design framework for heat exchangers."],
   figs=[("hx-designs.jpg","Four types of topology-optimized “organic” heat-exchanger designs used to build the turbulence model.","Tripathi et al., TFEC 2024")],
   kpis=[("within 2%","outlet temperatures with the ML turbulence model vs. high-fidelity simulation"),("2.82 kW/lb","energy density of the best optimized design, vs. 0.7 kW/lb for a conventional design"),("10 designs","simulated to build the model (8 to train, 2 to test)")],
   papers=["msec2024-hx","tfec2024"],
   aside=[("Sponsor","Eaton Corporation, via the US Army Engineer Research and Development Center"),("Team","Mechanical and Aerospace Engineering, University of Cincinnati, with Eaton Research Laboratory")]),
 "bayes-slm": dict(theme="ml", title="Predicting SLM part quality with a hybrid Bayesian network", period="University of Cincinnati",
   thumb="bayes.jpg", tag="Additive Manufacturing 2020",
   summary="A probabilistic model that links four selective laser melting process parameters to five part-quality measures for 316L stainless steel, checks whether a request is realistic, and keeps learning from a new machine's builds.",
   body=["There is no accepted deterministic model linking selective laser melting (SLM) settings to part quality. Developing parameters for a new machine still takes trial and error.",
         "This work built a Bayesian network relating laser power, scan speed, hatch spacing and layer thickness to relative density, hardness, top-surface roughness, and tensile strength both along and across the build direction. It was trained on 349 data points mined from 13 published 316L studies covering ten different machines. Because the network is probabilistic, a user can enter any known values and get a probability distribution for every unknown one. That works in both directions, from settings to quality or from target quality to settings.",
         "Two practical features make it usable on the shop floor. First, a convex-hull check flags requests that no published build has achieved and suggests the nearest realistic alternative, which you can try in 3D below. Second, the network is retrained as a new machine's parts are measured. In the validation study, predictions moved from about 2.5 standard deviations off the measured values to about 0.4 after just a few builds were added."],
   figs=[("bayes-network.jpg","Network structure: four process parameters (top) linked to five part-quality measures (bottom); hidden discrete nodes let each variable follow a mixture of Gaussians.","Hertlein et al., Additive Manufacturing 2020")],
   kpis=[("349","data points from 13 published 316L studies"),("4 → 5","process parameters to part-quality measures"),("2.48σ → 0.41σ","average prediction error as new-machine builds were added")],
   papers=["hbn2020"], demos=["hull","learn"],
   aside=[("Material and process","316L stainless steel, selective laser melting"),("Team","Center for Global Design and Manufacturing, University of Cincinnati")]),
 "cranial": dict(theme="med", title="CranialRebuild: automatic patient-specific cranial implants", period="With UC College of Medicine",
   thumb="cranial.jpg", tag="Procedia Manufacturing 2021 · Acta Neurochirurgica 2023",
   summary="Open-source software that turns a patient's CT scan into a printable cranial implant and mold, automatically.",
   body=["Working with the University of Cincinnati College of Medicine, I developed open-source software that designs a patient-specific cranial implant and a matching mold directly from CT scan data, using image processing and ray tracing in Python and C++.",
         "The approach was published at NAMRC 49. The CranialRebuild application was then validated with the neurosurgery team and published in Acta Neurochirurgica, with a focus on making low-cost implants available worldwide. A provisional patent application was completed through the UC Digital Innovation Hub, and the software has been featured in several articles and media stories."],
   figs=[("cranial-mirroring.png","The core idea, simplified to 2D: the missing bone is rebuilt from the healthy side (illustration made for this site).","Illustration")],
   kpis=[("CT → print","implant and mold generated automatically"),("Open source","Python and C++")],
   papers=["cranial2021","acta2023"],
   aside=[("Collaborators","UC College of Medicine, neurosurgery")]),
}

# ------------------------------------------------------------------ experience (from CV + Google Sites draft)
EXPERIENCE = [
 dict(when="2023 — present", role="Lead Engineer", org="GE Aerospace Research · Niskayuna, NY",
   text="Develops advanced manufacturing and inspection technologies for GE Aerospace applications, applying computer-aided methods to plan, analyze and optimize the manufacturing and inspection of complex 3D geometries.",
   bullets=["CAD algorithms using the Siemens NX Open API (C++ and .NET)","Geometric algorithms for inspection services","Design and simulation for additive manufacturing, and performance characterization of as-manufactured and in-service parts","Leads cross-functional technical initiatives that take research concepts into production-ready technologies deployed in commercial aerospace products and services"]),
 dict(when="May 2023 — Aug 2023", role="Fellow Intern", org="GE Research · Niskayuna, NY",
   text="Mathematical and algorithmic models in computational geometry, CAD and CAM.",
   bullets=["Developed inspection and simulation software modules","Prototype software for optimized part design for AM in Siemens NX using NX Open (C# and C++)","Additive manufacturing constraints implemented through the NX Open API"]),
 dict(when="2022 — 2023", role="Research Assistant · Eaton Corporation project", org="Center for Global Design and Manufacturing, University of Cincinnati",
   text="", bullets=["DfAM-integrated multi-physics topology optimization for lightweight heat exchangers using PETSc, finite elements and HPC in C++","Fast DfAM-constrained generative design framework for heat exchangers using generative adversarial networks and other ML methods"]),
 dict(when="2021 — 2022", role="Research Assistant · Raytheon Technologies project", org="Center for Global Design and Manufacturing, University of Cincinnati",
   text="", bullets=["Algorithms and a new open-source tool for 3D geometric feature detection in triangular mesh files for powder entrapment in AM (Python, VTK, open-source ray tracing)"]),
 dict(when="2019 — 2021", role="Teaching Assistant", org="Department of Mechanical Engineering, University of Cincinnati",
   text="MECH 5124/6024 Computational Methods in Additive Manufacturing; MECH 2060 Manufacturing Processes.",
   bullets=["Delivered lectures on topology optimization and AM design parameters using Siemens NX modules for additive and subtractive manufacturing"]),
 dict(when="2018 — 2019", role="Research Assistant · UC Siemens Simulation Technology Center", org="Center for Global Design and Manufacturing, University of Cincinnati",
   text="", bullets=["Created course modules and white papers integrating Siemens NX and AM software into undergraduate and graduate curricula"]),
 dict(when="2017 — 2018", role="Research Assistant · OFRN & UDRI project", org="Center for Global Design and Manufacturing, University of Cincinnati",
   text="", bullets=["Lightweight multi-material lattice composite structures with tailored mechanical and thermal properties and DfAM constraints for directed energy deposition (MATLAB, in-house TO code)"]),
]
EDUCATION = [
 dict(when="2019 — 2023", deg="Ph.D., Mechanical Engineering", org="University of Cincinnati · Cincinnati, OH", gpa="GPA 4.0/4.0",
   note="Dissertation: <em>Design Optimization and Machine Learning Methods for Additive Manufacturing</em> · Advisor: Prof. Sam Anand"),
 dict(when="2016 — 2019", deg="M.S., Mechanical Engineering", org="University of Cincinnati · Cincinnati, OH", gpa="GPA 3.99/4.0",
   note="Thesis: <em>Design of Multi-Material Lattice Structures with Tailorable Material Properties using Density-Based Topology Optimization</em> · Advisor: Prof. Sam Anand"),
 dict(when="2010 — 2014", deg="Bachelor's degree, Mechanical Engineering", org="Visvesvaraya National Institute of Technology (VNIT) · Nagpur, India", gpa="", note=""),
]
GRANTS = [
 ("Eaton Corporation", "Machine Learning-Based Intelligent Design and Additive Manufacturing of Lightweight Heat Exchangers", "Proposal for $380K (Phase I, 15 months) and $200K (Phase II, 15 months), May 2022"),
 ("Raytheon Technologies", "Entrapped Powder Detection and Removal Tool for PBFAM Processes", "Industry contract of $311K, June 2021"),
 ("NIST (with University of Louisville and Hexagon)", "Increasing Metal Additive Manufacturing Reliability in MF3", "Proposal, June 2022"),
]
# names intentionally omitted
MENTORING = [
 ("Ph.D. research topic", "Topology optimization of a 3D-printed CNC gantry for big-area AM machines", "2022"),
 ("M.S. thesis", "Topology optimization with build orientation optimization using a support accessibility filter", "2022"),
 ("M.S. thesis", "An image processing-based approach for AM of cranial implants", "2021"),
]
SKILLS = [
 ("Programming languages","Python, MATLAB, C/C++, C#"),
 ("APIs","Siemens NX Open (C++ and .NET)"),
 ("CAD / FEA","Siemens NX, SolidWorks, ANSYS Mechanical and Workbench, Autodesk Netfabb"),
 ("Open-source libraries","VTK, OpenCV, Trimesh, PETSc, Keras, TensorFlow"),
 ("Developer tools","PyCharm, Visual Studio Code, Jupyter Notebook, Slurm (HPC)"),
 ("Methods","Density-based & multi-material topology optimization, lattice homogenization, multi-objective nonlinear optimization, computational geometry, GD&T and DfAM, Bayesian networks, reinforcement learning, GANs"),
]
INTERESTS = [
 "Single- and multi-material topology optimization using parametrized variable-density lattice structures",
 "Image processing and CAD algorithms for AM using OpenCV and VTK",
 "Multi-objective nonlinear optimization and computational geometry for geometric modeling in AM",
 "AM with GD&T considerations and DfAM principles",
 "DfAM-constrained topology optimization using GANs and reinforcement learning",
 "AM process-parameter and part-quality prediction with Bayesian networks",
]
