# -*- coding: utf-8 -*-
"""English — the master copy. Translations are derived from this file."""

ESO_CLUSTER = "https://cdn.eso.org/images/screen/eso0719b.jpg"
ESO_LASERS  = "https://cdn.eso.org/images/screen/potw1618a.jpg"
ESO_PARANAL = "https://cdn.eso.org/images/screen/paranal-vlt-mar2009.jpg"

CONTENT = {
"role": "Astrophysicist",
"lang_label": "Language",
"theme_dark": "Dark",
"theme_light": "Light",
"meta_desc": "Oleksandra Rebrysh — astrophysicist at INAF Padova. Microlensing, high-angular-resolution astronomy, and the adaptive-optics instruments that make the measurements possible.",
"foot_left": "All rights protected",
"foot_right": "Contact me: " '<a class="ph" href="mailto:you@inaf.it">oleksandra.rebrysh@inaf.it</a>',
"notice_title": "",
"notice_body": "",

"nav": {
  "about": "About", "research": "Research", "experience": "Experience",
  "cv": "CV", "skills": "Skills", "publications": "Publications", "contact": "Contact",
},
"titles": {
  "about": "Oleksandra Rebrysh",
  "research": "Research — Oleksandra Rebrysh",
  "experience": "Experience — Oleksandra Rebrysh",
  "cv": "CV — Oleksandra Rebrysh",
  "skills": "Skills — Oleksandra Rebrysh",
  "publications": "Publications — Oleksandra Rebrysh",
  "contact": "Contact — Oleksandra Rebrysh",
},

"pages": {

# ---------------------------------------------------------------- ABOUT
"about": f'''
  <div class="hero">
      <h1 class="name">Astrophysics at the resolution limit&nbsp;— and the optics that get you there.</h1>
    <div>
      <section class="section first">
    <div class="sec-head"><h2>About me</h2></div>
    <div class="prose">
      <p>
        I studied Astronomy and Physics at V. N. Karazin Kharkiv National University, graduating with honours in both degrees. In 2022, at the end of my Master's studies, I received <i>the Best Graduate of Karazin University – Ingenio et Moribus</i> award. My research focused on gravitational lensing, including the analysis of microlensing events from the OGLE project and the study of strong lensing in ring-like systems.
      </p>
      <p>
        In 2022, I moved to Padova, initially working on simulations of what ELT would observe with MICADO, and subsequently pursuing a PhD focused on the adaptive optics module of
        <a class="a-link" href="https://mavis-ao.org/" target="_blank" rel="noopener">MAVIS</a>,
        an instrument designed to give the VLT exceptionally sharp vision in visible light. Since October 2025, I have been working as a technologist at INAF's Astronomical Observatory of Padova, contributing to several instrumentation projects and a broad range of activities spanning optical design, simulations, system verification and scientific performance analysis.
      </p>
      <p>
        Working on astronomical instrumentation has given me a valuable perspective on observational astronomy and its challenges. I am now looking to dedicate more of my time to astrophysical research, while remaining open to contributing to instrumentation projects where my experience can be useful.
      </p>
    </div>
  </section>
      <div class="actions">
        <a class="btn btn-solid" href="research.html">My research</a>
        <a class="btn btn-line" href="../assets/cv/cv.pdf">Download CV</a>
      </div>
      <div class="pills">
        <a href="https://scholar.google.com/citations?hl=en&amp;user=6pmY998AAAAJ" target="_blank" rel="noopener">Google Scholar</a>
        <a href="https://orcid.org/0009-0003-4546-8301" target="_blank" rel="noopener">ORCID</a>
        <a href="https://ui.adsabs.harvard.edu/search/q=author%3A%22Rebrysh%2C%20O.%22" target="_blank" rel="noopener">NASA ADS</a>
      </div>
    </div>
    <img class="portrait" src="../assets/img/portrait.jpg" alt="Oleksandra Rebrysh">
  </div>

  <figure class="figure banner-fig">
    <img src="{ESO_PARANAL}" alt="The Very Large Telescope at Paranal Observatory" loading="lazy">
    <figcaption>
      Paranal Observatory, home of the VLT Adaptive Optics Facility — where MAVIS, the
      instrument of my PhD, will be installed.
      <span class="credit">Credit: <a href="https://www.eso.org/public/images/paranal-vlt-mar2009/" target="_blank" rel="noopener">ESO</a> · CC BY 4.0</span>
    </figcaption>
  </figure>

  <section class="section">
    <div class="sec-head"><h2>Beyond research</h2></div>
    <div class="prose">
      <p><span class="ph"></span></p>
      <p></p>
    </div>
  </section>
''',

# ---------------------------------------------------------------- RESEARCH
"research": f'''
  <div class="hero" style="grid-template-columns:1fr">
    <div>
      <div class="eyebrow">Research</div>
      <h1>What becomes measurable when the atmosphere stops blurring the image.</h1>
      <p class="lede">
        The science and the instruments are one body of work: the questions set what the
        optics must achieve, and the optics set what can be measured.
      </p>
    </div>
  </div>

  <section class="section first">
    <div class="etabs">
      <input type="radio" name="res" id="r1" checked>
      <input type="radio" name="res" id="r2">
      <div class="etab-bar">
        <label for="r1">Scientific</label>
        <label for="r2">Technological &amp; instrument projects</label>
      </div>
      <div class="epanels">

        <div class="epanel" data-r="1">
          <figure class="figure banner-fig">
            <img src="{ESO_CLUSTER}" alt="The crowded core of the globular cluster Omega Centauri resolved into individual stars" loading="lazy">
            <figcaption>
              The core of Omega Centauri resolved into individual stars by MAD, ESO's
              multi-conjugate adaptive optics demonstrator on the VLT — the kind of field
              where resolution decides what can be measured at all.
              <span class="credit">Credit: <a href="https://www.eso.org/public/images/eso0719b/" target="_blank" rel="noopener">ESO</a> · CC BY 4.0</span>
            </figcaption>
          </figure>

          <div class="item" style="padding-top:0">
            <h3>Microlensing</h3>
            <div class="meta">Where I trained, and the direction I want to return to</div>
            <p class="plain">
              When a massive object passes in front of a star, its gravity bends the light
              and briefly brightens it. The shape of that brightening tells you about the
              mass doing the bending.
            </p>
            <p class="detail">
              My interest is the lensing population itself rather than planet detection:
              the statistics of events, stellar and compact-object lenses, and what the
              event distribution says about the structure of the Galaxy. For my MSc I
              analysed events observed during phase IV of OGLE; for my BSc I determined
              parameters of lensed systems from OGLE events.
              <span class="ph">Sharpen this to the exact problem, survey and collaboration you want next.</span>
            </p>
            <div class="tags"><span>Microlensing</span><span>OGLE-IV</span><span>Event statistics</span><span>Galactic structure</span></div>
          </div>

          <div class="item">
            <h3>Strong lensing by ring-like mass distributions</h3>
            <div class="meta">2021 · Institute of Radio Astronomy, Kharkiv · ARI Heidelberg</div>
            <p class="plain">Lensing by an inhomogeneous ring with a central mass — a configuration that can produce as many as three Einstein rings.</p>
            <p class="detail"><span class="ph">Add the result, and whether it led to a publication.</span></p>
            <div class="tags"><span>Strong lensing</span><span>Einstein rings</span></div>
          </div>

          <div class="item">
            <h3>Dynamics of dense stellar fields</h3>
            <div class="meta">The science the instruments are built for</div>
            <p class="plain">
              In the core of a globular cluster the stars are packed so tightly that from
              the ground they blur together. Resolve them, measure how they move over a few
              years, and the motions reveal what mass holds the cluster together —
              including whether an intermediate-mass black hole sits at its centre.
            </p>
            <p class="detail">
              A headline case for MCAO astrometry, alongside the Galactic bulge and
              extragalactic star clusters. It needs positions good to a small fraction of a
              pixel, sustained across the field and across epochs.
            </p>
            <div class="tags"><span>Astrometry</span><span>Globular clusters</span><span>Stellar dynamics</span></div>
          </div>

          <div class="item">
            <h3>Predicting what a telescope will see</h3>
            <div class="meta">2022 · research fellowship, INAF–OAPd</div>
            <p class="plain">Before a telescope exists you can simulate what it would record, and check whether the design delivers the science it promises.</p>
            <p class="detail">Numerical simulations of observations with ELT-class telescopes, supporting performance verification for MICADO. <span class="ph">Add what you simulated and what it showed.</span></p>
            <div class="tags"><span>Simulation</span><span>Performance verification</span><span>Python</span></div>
          </div>
        </div>

        <div class="epanel" data-r="2">
          <div class="split">
            <div>
              <h3 style="font-size:1.2rem">MAVIS — MCAO-Assisted Visible Imager and Spectrograph</h3>
              <div class="meta" style="font-size:0.85rem;color:var(--faint);margin-top:5px">2022 — present · PhD, then INAF–OAPd · ESO VLT Adaptive Optics Facility, UT4</div>
              <p class="plain">
                MAVIS corrects the atmosphere with eight laser guide stars and up to three
                natural guide stars, delivering visible-light images about fifty times
                sharper than seeing-limited observations — finer than Hubble over a
                thirty-arcsecond field.
              </p>
              <p class="detail">
                My PhD was the design and development of its adaptive-optics module.
                Alongside the optical design I worked out what limits the instrument's
                astrometric accuracy: mid-spatial-frequency figure errors left by
                polishing, static opto-mechanical distortion mapped through Zemax, and
                distortion in the natural-guide-star wavefront-sensor channel that shifts
                the plate scale while the telescope tracks.
                <span class="ph">Add which subsystems were yours and which review phase you carried.</span>
              </p>
              <div class="specs">
                <div class="spec"><div class="k">Resolution</div><div class="v">18 <span class="u">mas</span></div></div>
                <div class="spec"><div class="k">Field of view</div><div class="v">30″ × 30″</div></div>
                <div class="spec"><div class="k">Depth</div><div class="v">V &gt; 29 <span class="u">mag, 1 hr</span></div></div>
                <div class="spec"><div class="k">Laser guide stars</div><div class="v">8</div></div>
              </div>
              <div class="tags"><span>MCAO</span><span>Optical design</span><span>Astrometric error budget</span><span>Zemax ZOS-API</span></div>
              <p class="papers">
                Papers:
                <a class="a-link" href="https://www.spiedigitallibrary.org/journals/Journal-of-Astronomical-Telescopes-Instruments-and-Systems/volume-11/issue-1/018002/MAVIS--the-impact-of-the-mid-spatial-frequency-figure/10.1117/1.JATIS.11.1.018002.full" target="_blank" rel="noopener">JATIS 2025</a> ·
                <a class="a-link" href="https://spie.org/optics-photonics/presentation/Analysis-of-the-differential-distortions-in-multi-conjugate-adaptive-optics/13623-43" target="_blank" rel="noopener">SPIE 2025</a> ·
                <a class="a-link" href="https://mavis-ao.org/" target="_blank" rel="noopener">project site</a>
              </p>
            </div>
            <figure class="figure">
              <img src="{ESO_LASERS}" alt="Four laser beams projected from Unit Telescope 4 of the Very Large Telescope" loading="lazy">
              <figcaption>
                The Adaptive Optics Facility on UT4, where MAVIS will sit: four laser beams
                excite sodium atoms about 90 km up to create artificial guide stars.
                <span class="credit">Credit: <a href="https://www.eso.org/public/images/potw1618a/" target="_blank" rel="noopener">ESO/F. Kamphues</a> · CC BY 4.0</span>
              </figcaption>
            </figure>
          </div>

          <div class="item" style="margin-top:clamp(24px,3.5vw,40px)">
            <h3>MATTO and MiniMATTO — verification test benches</h3>
            <div class="meta">2023 — present · optical design and implementation · INAF–OAPd</div>
            <p class="plain">A bench that reproduces the telescope and the turbulent atmosphere inside a laboratory, so an instrument and its control loop can be tested and calibrated long before they reach Paranal.</p>
            <p class="detail">I work on the optical design and the practical build of these benches, including the compact MiniMATTO. <span class="ph">Add what you personally delivered on each.</span></p>
            <div class="tags"><span>AIT</span><span>Zygo interferometry</span><span>Alignment</span></div>
            <p class="papers">Papers: <a class="a-link" href="https://www.spiedigitallibrary.org/conference-proceedings-of-spie/13097/1309730/MAVIS-the-verification-test-bench/10.1117/12.3018479.short" target="_blank" rel="noopener">SPIE 2024</a> · SPIE 2026 (MiniMATTO)</p>
          </div>

          <div class="item">
            <h3>EKARUS</h3>
            <div class="meta">2025 — present · INAF–OAPd · <span class="ph">SCAO bench, Copernico 1.82 m, Asiago — correct if changed</span></div>
            <p class="plain"><span class="ph">One sentence on what EKARUS is for.</span></p>
            <p class="detail"><span class="ph">Your contribution: optical analysis, AIT, software.</span></p>
            <div class="tags"><span>SCAO</span></div>
          </div>

          <div class="item">
            <h3>MEZZOCIELO</h3>
            <div class="meta">2025 — present · INAF–OAPd</div>
            <p class="plain">An instrument built to cover a very large part of the sky at once, where the optical problems are the opposite of MAVIS: enormous field, modest correction, aberrations controlled across the whole focal plane. <span class="ph">Correct this if the concept differs.</span></p>
            <p class="detail"><span class="ph">Your contribution.</span></p>
            <div class="tags"><span>Wide field</span><span>Optical analysis</span></div>
          </div>
        </div>

      </div>
    </div>
  </section>
''',

# ---------------------------------------------------------------- EXPERIENCE
"experience": '''
  <div class="hero" style="grid-template-columns:1fr">
    <div>
      <div class="eyebrow">Experience</div>
      <h1>Teaching, supervising, reviewing, programming</h1>
      <p class="lede">
        The four strands outside the research itself — scientific and instrument work is on the
        <a class="a-link" href="research.html">Research</a> page.
        <span class="ph">Placeholder skeletons: fill in what you want to keep, delete the rest.</span>
      </p>
    </div>
  </div>

  <section class="section first">
    <div class="etabs">
      <input type="radio" name="exp" id="e1" checked>
      <input type="radio" name="exp" id="e2">
      <input type="radio" name="exp" id="e3">
      <input type="radio" name="exp" id="e4">
      <div class="etab-bar">
        <label for="e1">Teaching</label>
        <label for="e2">Supervising</label>
        <label for="e3">Reviewing</label>
        <label for="e4">Programming</label>
      </div>
      <div class="epanels">

        <div class="epanel" data-e="1">
          <div class="sec-head"><h2>Teaching</h2><p class="sub">University teaching, schools and public lecturing.</p></div>
          <div class="tl"><div class="tl-when">2024 —</div><div>
            <div class="tl-title">Ottica Applicata — Zemax / OpticStudio lectures</div>
            <div class="tl-org">University of Padova, Department of Physics and Astronomy · taught in Italian</div>
            <p class="tl-body">A lecture series on optical design in OpticStudio, with the laboratory part of the course. <span class="ph">Add level, student numbers, contact hours.</span></p></div></div>
          <div class="tl"><div class="tl-when">2026</div><div>
            <div class="tl-title">Observing with Adaptive Optics school — lead organiser</div>
            <div class="tl-org">International school · organising committee 2025</div>
            <p class="tl-body"><span class="ph">Programme, number of students, anything you taught yourself.</span></p></div></div>
          <div class="tl"><div class="tl-when">2024 — 2025</div><div>
            <div class="tl-title">NYRIA workshop — scientific organising committee</div>
            <div class="tl-org">Network of Young Researchers in Instrumentation for Astronomy</div></div></div>
          <div class="tl"><div class="tl-when">2020 — 2022</div><div>
            <div class="tl-title">Physics teaching and public lecturing</div>
            <div class="tl-org">Secondary School No. 157 · tutoring centre · Kharkiv Planetarium</div></div></div>
        </div>

        <div class="epanel" data-e="2">
          <div class="sec-head"><h2>Supervising</h2><p class="sub">Students and junior colleagues I have supervised or co-supervised.</p></div>
          <div class="tl"><div class="tl-when"><span class="ph">year</span></div><div>
            <div class="tl-title"><span class="ph">Student name — MSc / BSc / internship</span></div>
            <div class="tl-org"><span class="ph">Institution · co-supervised with …</span></div>
            <p class="tl-body"><span class="ph">Project title and what they achieved. Name the outcome — thesis defended, paper, conference contribution.</span></p></div></div>
          <div class="tl"><div class="tl-when"><span class="ph">year</span></div><div>
            <div class="tl-title"><span class="ph">Second student or trainee</span></div>
            <div class="tl-org"><span class="ph">Institution</span></div>
            <p class="tl-body"><span class="ph">Duplicate this block for each one.</span></p></div></div>
        </div>

        <div class="epanel" data-e="3">
          <div class="sec-head"><h2>Reviewing and refereeing</h2><p class="sub">Peer review, proposal review and panel work.</p></div>
          <div class="tl"><div class="tl-when"><span class="ph">years</span></div><div>
            <div class="tl-title"><span class="ph">Referee — journal name</span></div>
            <div class="tl-org"><span class="ph">e.g. JATIS, A&amp;A, MNRAS, Applied Optics</span></div>
            <p class="tl-body"><span class="ph">Number of reports, if you want to state it.</span></p></div></div>
          <div class="tl"><div class="tl-when"><span class="ph">year</span></div><div>
            <div class="tl-title"><span class="ph">Proposal or panel review</span></div>
            <div class="tl-org"><span class="ph">Observing time, grants, or conference abstracts</span></div></div></div>
        </div>

        <div class="epanel" data-e="4">
          <div class="sec-head"><h2>Programming</h2><p class="sub">Software I have written and maintained. Tool-by-tool proficiency is on the <a class="a-link" href="skills.html">Skills</a> page.</p></div>
          <div class="tl"><div class="tl-when">Ongoing</div><div>
            <div class="tl-title">Optical analysis automation — Python and the Zemax ZOS-API</div>
            <div class="tl-org">INAF–OAPd</div>
            <p class="tl-body"><span class="ph">What the code does: batch tolerancing, distortion mapping, Monte-Carlo runs. Say whether others use it.</span></p></div></div>
          <div class="tl"><div class="tl-when">Ongoing</div><div>
            <div class="tl-title">Instrument control and calibration pipelines</div>
            <div class="tl-org"><span class="ph">which instrument</span></div>
            <p class="tl-body"><span class="ph">Language, scope, and what it replaced or enabled.</span></p></div></div>
          <div class="tl"><div class="tl-when"><span class="ph">year</span></div><div>
            <div class="tl-title"><span class="ph">Data-analysis code for your microlensing work</span></div>
            <div class="tl-org"><span class="ph">institution</span></div>
            <p class="tl-body"><span class="ph">Worth listing separately — evidence that you do the science side too.</span></p></div></div>
          <p class="row-sub" style="margin-top:14px"><span class="ph">If any of this is public, link the repository.</span></p>
        </div>

      </div>
    </div>
  </section>
''',

# ---------------------------------------------------------------- CV
"cv": '''
  <div class="hero" style="grid-template-columns:1fr">
    <div>
      <div class="eyebrow">Curriculum vitae</div>
      <h1>Short CV</h1>
      <p class="lede">The one-page version. The full CV, with every publication, talk and certificate, is a PDF.</p>
    </div>
  </div>

  <section class="section first">
    <div class="cv-head">
      <div><h2>Full curriculum vitae</h2><p>PDF · <span class="ph">updated month year</span></p></div>
      <a class="btn btn-solid" href="../assets/cv/cv.pdf" download>Download PDF</a>
    </div>

    <div class="cv-block">
      <h3>Current position</h3>
      <div class="cv-line"><div class="cv-when">2025 —</div><div class="cv-what"><b>Technologist (III livello)</b><span>INAF — Osservatorio Astronomico di Padova. Optical design and analysis, AIT, instrument software.</span></div></div>
    </div>

    <div class="cv-block">
      <h3>Education</h3>
      <div class="cv-line"><div class="cv-when">2022 — 2025</div><div class="cv-what"><b>PhD in Astronomy</b><span>University of Padova with INAF — MCAO system design and development for MAVIS</span></div></div>
      <div class="cv-line"><div class="cv-when">2020 — 2022</div><div class="cv-what"><b>MSc Astronomy &amp; Physics, honours 100/100</b><span>V. N. Karazin Kharkiv National University — microlensing statistics from OGLE-IV. Best student of the faculty.</span></div></div>
      <div class="cv-line"><div class="cv-when">2016 — 2020</div><div class="cv-what"><b>BSc Astronomy &amp; Physics, honours 97/100</b><span>V. N. Karazin Kharkiv National University — parameters of gravitationally lensed systems</span></div></div>
    </div>

    <div class="cv-block">
      <h3>Previous positions</h3>
      <div class="cv-line"><div class="cv-when">2022</div><div class="cv-what"><b>Research fellow</b><span>INAF–OAPd — simulations for MICADO performance verification at the ELT</span></div></div>
      <div class="cv-line"><div class="cv-when">2021</div><div class="cv-what"><b>Research assistant</b><span>Institute of Astronomy, Kharkiv — lensing by an inhomogeneous ring with a central mass</span></div></div>
    </div>

    <div class="cv-block">
      <h3>In brief</h3>
      <div class="cv-line"><div class="cv-when">Output</div><div class="cv-what"><b>1 refereed paper, 4 proceedings, 6 conference contributions</b><span>All first-author. <a class="a-link" href="publications.html">Full list</a></span></div></div>
      <div class="cv-line"><div class="cv-when">Instruments</div><div class="cv-what"><b>MAVIS · MATTO / MiniMATTO · EKARUS · MEZZOCIELO · MICADO</b><span>Optical design, AIT, instrument software</span></div></div>
      <div class="cv-line"><div class="cv-when">Teaching</div><div class="cv-what"><b>Zemax / OpticStudio lectures, Ottica Applicata, University of Padova</b><span>Delivered in Italian</span></div></div>
      <div class="cv-line"><div class="cv-when">Organising</div><div class="cv-what"><b>Lead organiser, Observing with Adaptive Optics school 2026</b><span>Organising committee 2025; NYRIA workshop 2024–2025</span></div></div>
      <div class="cv-line"><div class="cv-when">Languages</div><div class="cv-what"><b>Ukrainian (native) · English C1 · Italian B2</b><span>Spanish and German A2</span></div></div>
    </div>
  </section>
''',

# ---------------------------------------------------------------- SKILLS
"skills": '''
  <div class="hero" style="grid-template-columns:1fr">
    <div>
      <div class="eyebrow">Skills</div>
      <h1>What I can do on day one.</h1>
      <p class="lede">A PhD spent between a ray-trace and an optical bench leaves an unusual combination: I can specify an instrument, build and align it, write the software that runs it, and analyse what comes out.</p>
    </div>
  </div>

  <section class="section first">
    <div class="skill-grid">
      <div class="skill-card">
        <h3>Optical design and modelling</h3>
        <p class="note">Where most of my publication record sits.</p>
        <div class="skill-row"><span class="skill-name">ANSYS Zemax OpticStudio<small>Sequential and non-sequential; ZOS-API automation in Python</small></span><span class="lvl adv">Advanced</span></div>
        <div class="skill-row"><span class="skill-name">Tolerancing and error budgets<small>Optical quality through to astrometric performance</small></span><span class="lvl adv">Advanced</span></div>
        <div class="skill-row"><span class="skill-name">Distortion and PSF analysis<small>Field-variable distortion, mid-spatial-frequency errors</small></span><span class="lvl adv">Advanced</span></div>
        <div class="skill-row"><span class="skill-name">Autodesk Inventor, AutoCAD<small>3D modelling, ISO technical drawings</small></span><span class="lvl mid">Working</span></div>
      </div>
      <div class="skill-card">
        <h3>Laboratory and integration</h3>
        <p class="note">Hands on the hardware, not only the model.</p>
        <div class="skill-row"><span class="skill-name">Optical alignment<small>Benches, relays, wavefront-sensor channels</small></span><span class="lvl adv">Advanced</span></div>
        <div class="skill-row"><span class="skill-name">Zygo interferometry<small>Surface and wavefront measurement</small></span><span class="lvl adv">Advanced</span></div>
        <div class="skill-row"><span class="skill-name">AIT for AO systems<small>Assembly, integration and test of MCAO hardware</small></span><span class="lvl adv">Advanced</span></div>
        <div class="skill-row"><span class="skill-name">Filter transmission characterisation<small>Laboratory measurement and analysis</small></span><span class="lvl mid">Working</span></div>
      </div>
      <div class="skill-card">
        <h3>Programming</h3>
        <p class="note">Instrument control, pipelines and analysis.</p>
        <div class="skill-row"><span class="skill-name">Python<small>Data science, machine learning, ZOS-API, pipelines</small></span><span class="lvl adv">Senior</span></div>
        <div class="skill-row"><span class="skill-name">C / C++ and C#<small>Instrument control and real-time code</small></span><span class="lvl mid">Intermediate</span></div>
        <div class="skill-row"><span class="skill-name">Wolfram Mathematica<small>Analytical modelling</small></span><span class="lvl mid">Intermediate</span></div>
        <div class="skill-row"><span class="skill-name">Docker, Git, GitLab, Jupyter<small>Linux and Windows</small></span><span class="lvl mid">Working</span></div>
      </div>
      <div class="skill-card">
        <h3>Observation and data</h3>
        <p class="note">From the telescope through to the catalogue.</p>
        <div class="skill-row"><span class="skill-name">Telescope operation<small>Remote and on-site; acquisition and post-processing</small></span><span class="lvl mid">Working</span></div>
        <div class="skill-row"><span class="skill-name">Virtual Observatory and archives<small>Astroquery, ADQL/SQL — Gaia, SIMBAD, VizieR, OGLE</small></span><span class="lvl adv">Advanced</span></div>
        <div class="skill-row"><span class="skill-name">Analysis tools<small>GALFIT, SAOImage DS9, TOPCAT, Aladin</small></span><span class="lvl mid">Working</span></div>
        <div class="skill-row"><span class="skill-name">Machine learning<small>Certificates: INAF–IASF Milano 2024; Macerata 2022</small></span><span class="lvl mid">Working</span></div>
      </div>
    </div>
  </section>

  <section class="section">
    <div class="band">
      <div class="sec-head"><h2>Languages</h2><p class="sub">I have worked and taught in three of them.</p></div>
      <div class="lang-row">
        <div class="lang"><b>Ukrainian</b><span>Native</span></div>
        <div class="lang"><b>English</b><span>C1</span></div>
        <div class="lang"><b>Italian</b><span>B2</span></div>
        <div class="lang"><b>Spanish</b><span>A2</span></div>
        <div class="lang"><b>German</b><span>A2</span></div>
      </div>
    </div>
  </section>

  <section class="section">
    <div class="sec-head"><h2>Training</h2></div>
    <div class="tl"><div class="tl-when">2024</div><div><div class="tl-title">Optical Engineering</div><div class="tl-org">University of Colorado Boulder</div></div></div>
    <div class="tl"><div class="tl-when">2024</div><div><div class="tl-title">Machine and Deep Learning</div><div class="tl-org">INAF — IASF Milano</div></div></div>
    <div class="tl"><div class="tl-when">2022</div><div><div class="tl-title">Introduction to Machine Learning</div><div class="tl-org">University of Macerata</div></div></div>
  </section>
''',

# ---------------------------------------------------------------- PUBLICATIONS
"publications": '''
  <div class="hero" style="grid-template-columns:1fr">
    <div>
      <div class="eyebrow">Publications</div>
      <h1>Publications and talks</h1>
      <p class="lede">One refereed paper, four conference proceedings, six conference contributions. Complete as of <span class="ph">month year</span>; ADS stays current.</p>
      <div class="pills">
        <a href="https://scholar.google.com/citations?hl=en&amp;user=6pmY998AAAAJ" target="_blank" rel="noopener">Google Scholar</a>
        <a href="https://orcid.org/0009-0003-4546-8301" target="_blank" rel="noopener">ORCID</a>
        <a href="https://ui.adsabs.harvard.edu/search/q=author%3A%22Rebrysh%2C%20O.%22" target="_blank" rel="noopener">NASA ADS</a>
      </div>
    </div>
  </div>

  <section class="section first">
    <div class="sec-head"><h2>Refereed papers</h2></div>
    <div class="row">
      <div class="row-top"><span class="row-title"><a class="a-link" href="https://www.spiedigitallibrary.org/journals/Journal-of-Astronomical-Telescopes-Instruments-and-Systems/volume-11/issue-1/018002/MAVIS--the-impact-of-the-mid-spatial-frequency-figure/10.1117/1.JATIS.11.1.018002.full" target="_blank" rel="noopener">MAVIS: the impact of the mid-spatial frequency figure errors of optics on the astrometric error</a></span><span class="row-when">2025</span></div>
      <p class="row-sub"><b>Rebrysh, O.</b>, Greggio, D., Cranney, J., Viotto, V. et al. — <em>J. Astron. Telesc. Instrum. Syst. 11(1), 018002</em></p>
      <p class="row-sub">How much of the astrometric error comes from small-scale roughness left on optical surfaces by polishing, and what that means for how the optics must be specified.</p>
    </div>
  </section>

  <section class="section">
    <div class="sec-head"><h2>Conference proceedings</h2></div>
    <div class="row"><div class="row-top"><span class="row-title">MiniMATTO: towards the practical implementation of the MATTO test bench</span><span class="row-when">2026</span></div>
      <p class="row-sub"><b>Rebrysh, O.</b>, Merli, L., Ballone, A. et al. — <em>SPIE Proc. 14150, 2754–2765</em></p></div>
    <div class="row"><div class="row-top"><span class="row-title"><a class="a-link" href="https://spie.org/optics-photonics/presentation/Analysis-of-the-differential-distortions-in-multi-conjugate-adaptive-optics/13623-43" target="_blank" rel="noopener">Analysis of the differential distortions in MCAO-assisted astronomical instruments: the MAVIS perspective</a></span><span class="row-when">2025</span></div>
      <p class="row-sub"><b>Rebrysh, O.</b>, Greggio, D., Viotto, V. et al. — <em>SPIE Proc. 13623, 270–283</em></p></div>
    <div class="row"><div class="row-top"><span class="row-title"><a class="a-link" href="https://www.spiedigitallibrary.org/conference-proceedings-of-spie/13097/1309730/MAVIS-the-verification-test-bench/10.1117/12.3018479.short" target="_blank" rel="noopener">MAVIS: the verification test bench</a></span><span class="row-when">2024</span></div>
      <p class="row-sub"><b>Rebrysh, O.</b>, Greggio, D., Stroebele, S., Benhizia, H. et al. — <em>SPIE Proc. 13097, 726–731</em></p></div>
    <div class="row"><div class="row-top"><span class="row-title"><a class="a-link" href="https://www.spiedigitallibrary.org/conference-proceedings-of-spie/13019/130190B/MAVIS--optical-distortions-of-the-NGS-WFS-channel-and/10.1117/12.3016306.short" target="_blank" rel="noopener">MAVIS: optical distortions of the NGS WFS channel and their impact on the plate scale variation during tracking</a></span><span class="row-when">2024</span></div>
      <p class="row-sub"><b>Rebrysh, O.</b>, Greggio, D., Carla, G., Agapito, G. et al. — <em>SPIE Proc. 13019, 46–53</em></p></div>
  </section>

  <section class="section">
    <div class="cols">
      <div class="col"><h3>Talks</h3><ul>
        <li><b>2025</b> — SPIE Optics + Photonics, San Diego: differential distortions in MCAO-assisted instruments</li>
        <li><b>2024</b> — SPIE Optical Systems Design, Strasbourg: NGS WFS distortions and plate scale</li>
        <li><b>2021</b> — YCYPPT, Kharkiv: lensing by an inhomogeneous ring with a central mass</li></ul></div>
      <div class="col"><h3>Posters</h3><ul>
        <li><b>2026</b> — SPIE Astronomical Telescopes + Instrumentation, Copenhagen: MiniMATTO</li>
        <li><b>2025</b> — AO4ELT8, Viña del Mar: final optical design of the MAVIS AO module</li>
        <li><b>2024</b> — SPIE Astronomical Telescopes + Instrumentation, Yokohama: MAVIS verification bench</li></ul></div>
    </div>
  </section>
''',

# ---------------------------------------------------------------- CONTACT
"contact": '''
  <div class="hero" style="grid-template-columns:1fr">
    <div>
      <div class="eyebrow">Contact</div>
      <h1>Get in touch</h1>
      <p class="lede">I am looking for postdoc and research positions, particularly ones where I can spend more time on the science. Questions about MAVIS or the test benches are welcome too.</p>
    </div>
  </div>

  <section class="section first">
    <a class="linkrow" href="mailto:you@inaf.it"><span><span class="lr-name">Email</span><span class="lr-sub ph">your institutional address</span></span><span class="arrow">→</span></a>
    <a class="linkrow" href="../assets/cv/cv.pdf"><span><span class="lr-name">Curriculum vitae</span><span class="lr-sub">PDF · <span class="ph">updated month year</span></span></span><span class="arrow">→</span></a>
    <a class="linkrow" href="https://scholar.google.com/citations?hl=en&amp;user=6pmY998AAAAJ" target="_blank" rel="noopener"><span><span class="lr-name">Google Scholar</span><span class="lr-sub">Citations and co-authors</span></span><span class="arrow">→</span></a>
    <a class="linkrow" href="https://orcid.org/0009-0003-4546-8301" target="_blank" rel="noopener"><span><span class="lr-name">ORCID</span><span class="lr-sub">0009-0003-4546-8301</span></span><span class="arrow">→</span></a>
    <a class="linkrow" href="https://ui.adsabs.harvard.edu/search/q=author%3A%22Rebrysh%2C%20O.%22" target="_blank" rel="noopener"><span><span class="lr-name">NASA ADS</span><span class="lr-sub">Publication list, always current</span></span><span class="arrow">→</span></a>
    <a class="linkrow" href="#"><span><span class="lr-name">LinkedIn</span><span class="lr-sub ph">linkedin.com/in/…</span></span><span class="arrow">→</span></a>
  </section>
''',
}}
