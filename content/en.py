# -*- coding: utf-8 -*-
"""English — the master copy. Translations are derived from this file."""

ESO_CLUSTER = "https://cdn.eso.org/images/screen/eso0719b.jpg"
ESO_LASERS  = "https://cdn.eso.org/images/screen/potw1618a.jpg"
ESO_PARANAL = "https://cdn.eso.org/images/screen/paranal-vlt-mar2009.jpg"

GITHUB = "https://github.com/alphaCassi"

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
  "cv": "CV", "publications": "Publications", "contact": "Contact",
},
"titles": {
  "about": "Oleksandra Rebrysh",
  "research": "Research — Oleksandra Rebrysh",
  "experience": "Experience — Oleksandra Rebrysh",
  "cv": "CV and skills — Oleksandra Rebrysh",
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
  <div class="hero" style="grid-template-columns:1fr; grid-template-areas:'title' 'text'">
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
              event distribution says about the structure of the Galaxy. My Master's thesis
              was a statistical analysis of the microlensing events observed during phase IV
              of the OGLE project; my Bachelor's thesis determined the parameters of a
              gravitationally lensed system from OGLE event observations. Both were
              supervised by Dr A. Sergeev.
            </p>
            <div class="tags"><span>Microlensing</span><span>OGLE-IV</span><span>Event statistics</span><span>Galactic structure</span></div>
          </div>

          <div class="item">
            <h3>Strong lensing by ring-like mass distributions</h3>
            <div class="meta">2021 · Institute of Astronomy, V. N. Karazin Kharkiv National University</div>
            <p class="plain">Lensing by an inhomogeneous ring with a central mass — a configuration that can produce as many as three Einstein rings.</p>
            <p class="detail">
              I studied how the inhomogeneity of the ring and the central mass shape the
              resulting image configuration, and the conditions under which up to three
              Einstein rings appear. The work was carried out with Dr E. Bannikova
              (Institute of Radio Astronomy, NASU) and Dr K. Sysoliatina (Astronomisches
              Rechen-Institut, Heidelberg), and presented at the International Conference
              for Young Professionals in Physics and Technology in Kharkiv.
            </p>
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
              This is where the instrument work meets the science directly: the results of
              my distortion analyses are used by the MAVIS astrometry team to simulate
              observations of a globular cluster and to explore the potential detection of
              an IMBH. Such measurements need positions good to a small fraction of a
              pixel, sustained across the field and across epochs — which is exactly what
              the astrometric error budget is for.
            </p>
            <div class="tags"><span>Astrometry</span><span>Globular clusters</span><span>Stellar dynamics</span><span>IMBH</span></div>
          </div>

          <div class="item">
            <h3>Predicting what a telescope will see</h3>
            <div class="meta">2022 · research fellowship, INAF–OAPd · supervisor Dr M. Gullieuszik</div>
            <p class="plain">Before a telescope exists you can simulate what it would record, and check whether the design delivers the science it promises.</p>
            <p class="detail">
              Numerical simulations of observations with MICADO at the ELT, carried out with
              SimCADO. I computed limiting magnitudes from modelled PSFs in the I, Y, J, H
              and K bands, and simulated galaxies with star-forming regions, analysing them
              with GALFIT to recover their physical parameters.
            </p>
            <div class="tags"><span>Simulation</span><span>MICADO</span><span>SimCADO</span><span>GALFIT</span><span>Python</span></div>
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
                My PhD was the design and development of its adaptive-optics module. I
                redesigned the NGS and LGS objectives against new requirements: the CaF2
                element of the NGS objective was replaced because its crystalline nature
                raised concerns for manufacturing and maintenance, keeping the focal ratio
                and exit pupil unchanged, while the LGS objective was reworked for the
                increase of the field of view from 17.5 to 25 arcseconds. I also
                investigated the ghost produced by the double reflection in the LGS
                dichroic and worked through the mitigation options; the accepted solution
                adds a shallow curvature to one dichroic surface to de-focus the ghost, at
                the price of some astigmatism in the NCPA budget.
              </p>
              <p class="detail">
                The larger part of my work is optical performance verification: the
                distortion caused by mid-spatial-frequency errors of the optical surfaces
                and its field-rotation and wavelength dependencies; the distortion between
                the NGS and science channels and the influence of the NGS asterism on the
                plate scale in the science focal plane; and the differential distortions,
                with their dependence on the K-mirror, the ADC and the movement of the
                field lens. Alongside this I ran the scattered-light and ghost analyses
                before the FDR, prepared the ISO drawings of the optical elements, handled
                the interaction with manufacturers for quotation and selection, and
                analysed the coating data received from suppliers with a script written for
                the purpose.
              </p>
              <div class="specs">
                <div class="spec"><div class="k">Resolution</div><div class="v">18 <span class="u">mas</span></div></div>
                <div class="spec"><div class="k">Field of view</div><div class="v">30″ × 30″</div></div>
                <div class="spec"><div class="k">Depth</div><div class="v">V &gt; 29 <span class="u">mag, 1 hr</span></div></div>
                <div class="spec"><div class="k">Laser guide stars</div><div class="v">8</div></div>
              </div>
              <div class="tags"><span>MCAO</span><span>Optical design</span><span>Astrometric error budget</span><span>Zemax ZOS-API</span><span>Coatings</span><span>ISO drawings</span></div>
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
            <h3>MATTO, MiniMATTO and the MAVIS verification test bench</h3>
            <div class="meta">2023 — present · INAF–OAPd</div>
            <p class="plain">A bench that reproduces the telescope and the turbulent atmosphere inside a laboratory, so an instrument and its control loop can be tested and calibrated long before they reach Paranal.</p>
            <p class="detail">
              I lead the optical design of the MAVIS verification test bench and produce
              the corresponding documentation. Earlier I designed a simple
              SCAO bench for testing the real-time computer for MATTO and the DNU tests of
              MAVIS, and took part in its assembly and alignment in the laboratory.
              MiniMATTO is the compact implementation of the same idea.
            </p>
            <div class="tags"><span>AIT</span><span>Zygo interferometry</span><span>Alignment</span><span>SCAO bench</span></div>
            <p class="papers">Papers: <a class="a-link" href="https://www.spiedigitallibrary.org/conference-proceedings-of-spie/13097/1309730/MAVIS-the-verification-test-bench/10.1117/12.3018479.short" target="_blank" rel="noopener">SPIE 2024</a> · SPIE 2026 (MiniMATTO) · SPIE 2024 (MATTO, 130973F)</p>
          </div>

          <div class="item">
            <h3>EKARUS</h3>
            <div class="meta">2025 — present · INAF–OAPd, with LAM and Durham University · Copernico 1.82 m, Asiago</div>
            <p class="plain">
              PAPYRUS, a SCAO bench built around a pyramid wavefront sensor, moved to the
              Coudé room of the Copernico telescope ahead of the upgrade of the 1.52 m
              telescope at OHP — and is being substantially upgraded so that it serves not
              only teaching but also the testing of AO technologies.
            </p>
            <p class="detail">
              The different F/# of the two telescopes made several steps necessary. I
              measured the transmission of the Copernico telescope and of the Coudé bench
              in the NIR: I prepared the observing plan for night measurements with standard
              stars and the pipeline to process the data, and when the weather made that
              impossible, carried out the measurements in daytime with a white-light source
              while the primary and tertiary mirrors were dismounted for re-coating,
              deriving the transmission from 500 to 1600 nm. The second part is the redesign
              of the bench against the new requirements; I set up the preliminary bench and
              currently work on one of the wavefront-sensor channels, advising the PhD
              student who continues the work.
            </p>
            <div class="tags"><span>Work package lead</span><span>SCAO</span><span>Pyramid WFS</span><span>Transmission measurement</span><span>Asiago</span></div>
          </div>

          <div class="item">
            <h3>MEZZOCIELO</h3>
            <div class="meta">2025 — present · INAF–OAPd</div>
            <p class="plain">
              An ultra-wide-field telescope with an unusual concept: a glass sphere filled
              with fluorine liquid captures and directs light towards roughly 900 correctors,
              mapping almost the whole sky at once for extensive surveys.
            </p>
            <p class="detail">
              The project is in its preliminary stages. I designed the first prototype in
              Zemax — two lenses and a tube with the liquid — and produced the corresponding
              drawings. I am also assisting another PhD student on the design of correctors
              intended to raise the telescope's filling factor to 40%.
            </p>
            <div class="tags"><span>Work package lead</span><span>Wide field</span><span>Optical analysis</span><span>Calibration</span><span>Prototype design</span></div>
          </div>

          <div class="item">
            <h3>INGOT</h3>
            <div class="meta">2025 — present · INAF–OAPd</div>
            <p class="plain">A next-generation wavefront sensor designed to address the elongation and finite distance of laser guide stars, currently under test in the laboratory in Padova.</p>
            <p class="detail">
              A new bench is being designed to apply aberrations with a deformable mirror
              rather than a deformable lens. My contribution is the manufacturing
              tolerancing of the optical elements and the ISO drawings of the components,
              so far for the optical relay.
            </p>
            <div class="tags"><span>Wavefront sensing</span><span>Tolerancing</span><span>ISO drawings</span></div>
          </div>

          <div class="item">
            <h3>PanCam</h3>
            <div class="meta">2024 · INAF–OAPd</div>
            <p class="plain">A panoramic camera for space applications, using a bifocal panoramic lens to reach a field of view of roughly 360° × 100°.</p>
            <p class="detail">
              I carried out the thermal analysis of the objective in Zemax, incorporating
              the material CTEs and assuming titanium mechanical spacers between the lenses.
            </p>
            <div class="tags"><span>Thermal analysis</span><span>Space optics</span></div>
            <p class="papers">Paper: Greggio et al., <em>SPIE Proc. 13092, 2414–2422</em> (2024)</p>
          </div>

          <div class="item">
            <h3>Fourier transform spectrograph — on-sky testing</h3>
            <div class="meta">Asiago Astrophysical Observatory · project led by Politecnico di Milano</div>
            <p class="plain">Bringing a laboratory spectrograph to a telescope and proving that it works on real starlight.</p>
            <p class="detail">
              I ran the preliminary observation simulations for the on-sky test at Asiago
              and developed a pipeline to obtain the PSFs, available on my
              <a class="a-link" href="{GITHUB}" target="_blank" rel="noopener">GitHub</a>.
              I then assisted in aligning the spectrograph on the Coudé bench of the
              telescope during the on-sky testing.
            </p>
            <div class="tags"><span>On-sky testing</span><span>Alignment</span><span>Pipelines</span></div>
          </div>

          <div class="item">
            <h3>OceanOptics HDX spectrometer in astronomy</h3>
            <div class="meta">Laboratory and Galileo telescope, Asiago</div>
            <p class="plain">A compact commercial spectrometer, built for transmission and fluorescence measurements — can it do astronomy?</p>
            <p class="detail">
              We first measured filter transmission with it in the laboratory, then took it
              to the Galileo telescope in Asiago for two observing campaigns to test whether
              it can capture stellar spectra. I developed the pipeline that processes the
              spectra and identifies spectral lines, with the code available on my
              <a class="a-link" href="{GITHUB}" target="_blank" rel="noopener">GitHub</a>;
              this work is described in a paper in preparation. Between the campaigns we
              also measured the reflectivity of the Galileo mirrors before and after
              re-coating. Since the documentation of a commercial instrument does not
              provide everything such a test requires, I set up an optical bench in the
              laboratory and measured the numerical aperture of the spectrometer.
            </p>
            <div class="tags"><span>Spectroscopy</span><span>Laboratory measurement</span><span>Pipelines</span></div>
          </div>

          <div class="item">
            <h3>HWO — optical design team</h3>
            <div class="meta">INAF–OAPd</div>
            <p class="plain">Recently joined the optical design team of the Habitable Worlds Observatory project, currently in its discussion phase.</p>
            <div class="tags"><span>Optical design</span></div>
          </div>
        </div>

      </div>
    </div>
  </section>
''',

# ---------------------------------------------------------------- EXPERIENCE
"experience": f'''
  <div class="hero" style="grid-template-columns:1fr; grid-template-areas:'title' 'text'">
    <div>
      <div class="eyebrow">Experience</div>
      <h1>Teaching, advising, reviewing, organising, programming</h1>
      <p class="lede">
        The strands outside the research itself — scientific and instrument work is on the
        <a class="a-link" href="research.html">Research</a> page.
      </p>
    </div>
  </div>

  <section class="section first">
    <div class="etabs">
      <input type="radio" name="exp" id="e1" checked>
      <input type="radio" name="exp" id="e2">
      <input type="radio" name="exp" id="e3">
      <input type="radio" name="exp" id="e4">
      <input type="radio" name="exp" id="e5">
      <div class="etab-bar">
        <label for="e1">Teaching</label>
        <label for="e2">Advising</label>
        <label for="e3">Reviewing</label>
        <label for="e4">Organising</label>
        <label for="e5">Programming</label>
      </div>
      <div class="epanels">

        <div class="epanel" data-e="1">
          <div class="sec-head"><h2>Teaching</h2><p class="sub">University teaching, tutoring and public lecturing.</p></div>
          <div class="tl"><div class="tl-when">2024 —</div><div>
            <div class="tl-title">Applied Optics — teaching assistant in astronomy</div>
            <div class="tl-org">University of Padova, Department of Physics and Astronomy · taught in Italian</div>
            <p class="tl-body">Lectures on optical design with ANSYS Zemax OpticStudio and support for the laboratory part of the course, within the departmental framework for integrative teaching activities (<i>attività didattica integrativa</i>). I continue to teach the course in the 2026–2027 academic year.</p></div></div>
          <div class="tl"><div class="tl-when">2021 — 2022</div><div>
            <div class="tl-title">Physics and mathematics tutor</div>
            <div class="tl-org">“Studiuj w Polsce” tutoring centre, Kharkiv</div>
            <p class="tl-body">Individual and group tutoring, preparing students for university admission programmes.</p></div></div>
          <div class="tl"><div class="tl-when">2020 — 2021</div><div>
            <div class="tl-title">Physics teacher</div>
            <div class="tl-org">Kharkiv Secondary School No. 157</div>
            <p class="tl-body">Lesson planning, physics lectures and laboratory work for secondary-school students.</p></div></div>
          <div class="tl"><div class="tl-when">2020</div><div>
            <div class="tl-title">Planetarium lecturer</div>
            <div class="tl-org">J. A. Gagarin Planetarium, Kharkiv</div>
            <p class="tl-body">Public lectures and live presentations on astronomy, space exploration and observational astrophysics.</p></div></div>
        </div>

        <div class="epanel" data-e="2">
          <div class="sec-head"><h2>Advising</h2><p class="sub">PhD candidates I advise on the instrument projects I lead, without formal supervision.</p></div>
          <div class="tl"><div class="tl-when">2025 —</div><div>
            <div class="tl-title">Mohamed Yahia Bournane — MEZZOCIELO</div>
            <div class="tl-org">INAF — Osservatorio Astronomico di Padova</div>
            <p class="tl-body">Design and tolerancing activities for the telescope, in particular the correctors.</p></div></div>
          <div class="tl"><div class="tl-when">2025 —</div><div>
            <div class="tl-title">Mamoon Ashgar — EKARUS</div>
            <div class="tl-org">INAF — Osservatorio Astronomico di Padova</div>
            <p class="tl-body">Activities related to the EKARUS bench, including the redesign against the new requirements and the wavefront-sensor channel.</p></div></div>
        </div>

        <div class="epanel" data-e="3">
          <div class="sec-head"><h2>Reviewing</h2><p class="sub">Peer review and thesis evaluation.</p></div>
          <div class="tl"><div class="tl-when">Ongoing</div><div>
            <div class="tl-title">Referee — JATIS and SPIE Optical Engineering</div>
            <div class="tl-org">Journal of Astronomical Telescopes, Instruments, and Systems · Optical Engineering</div>
            <p class="tl-body">Reviewing papers on adaptive optics, optical design and instrument performance.</p></div></div>
          <div class="tl"><div class="tl-when">2026</div><div>
            <div class="tl-title">External evaluator — PhD thesis</div>
            <div class="tl-org">Politecnico di Milano, Department of Mechanical Engineering</div>
            <p class="tl-body">External evaluator of the doctoral thesis of Hossein Mahmoodzadeh, enrolled in the PhD programme of the Department of Mechanical Engineering.</p></div></div>
        </div>

        <div class="epanel" data-e="4">
          <div class="sec-head"><h2>Organising and outreach</h2><p class="sub">Schools, workshops and public events.</p></div>
          <div class="tl"><div class="tl-when">2026</div><div>
            <div class="tl-title">Lead organiser — Observing with Adaptive Optics school</div>
            <div class="tl-org">Third edition · Asiago Astrophysical Observatory · 25–30 October 2026 · funded by ADONI, INAF's national adaptive optics laboratory</div>
            <p class="tl-body">
              An international school for PhD students and early-career researchers, held in
              Italy for the first time after two editions at the Observatoire de
              Haute-Provence. Around thirty participants from institutions in several
              countries followed morning lectures on image formation through the atmosphere,
              wavefront sensing and reconstruction, control theory, the design of adaptive
              systems and applications of machine learning, with tutorials in which they
              prepared observations, simulated AO systems and analysed the data. Teaching
              was given by lecturers from six countries, with tutorials run by researchers
              from INAF Padova and Arcetri, the University of Padova, ONERA and the
              Laboratoire d'Astrophysique de Marseille. Lectures took place at Pennar and
              the observations at Cima Ekar, on the EKARUS bench at the 1.82 m Copernico
              telescope, so that the students followed every stage of an AO-assisted
              observation from preparation to final analysis.
            </p></div></div>
          <div class="tl"><div class="tl-when">2025</div><div>
            <div class="tl-title">Scientific organising committee — Observing with Adaptive Optics school</div>
            <div class="tl-org">Second edition</div></div></div>
          <div class="tl"><div class="tl-when">2024 — 2025</div><div>
            <div class="tl-title">Scientific organising committee — NYRIA workshop</div>
            <div class="tl-org">Network of Young Researchers in Instrumentation for Astronomy</div></div></div>
          <div class="tl"><div class="tl-when">2025</div><div>
            <div class="tl-title">Internal MAVIS MAIT workshop — organisational assistance</div>
            <div class="tl-org">INAF — Osservatorio Astronomico di Padova · May 2025</div></div></div>
          <div class="tl"><div class="tl-when">2024</div><div>
            <div class="tl-title">Volunteer organiser — “Universo in tutti i sensi” astronomy festival</div>
            <div class="tl-org">Public astronomy festival</div></div></div>
        </div>

        <div class="epanel" data-e="5">
          <div class="sec-head"><h2>Programming</h2><p class="sub">Software I have written and maintained. Tool-by-tool proficiency is on the <a class="a-link" href="cv.html">CV</a> page.</p></div>
          <div class="tl"><div class="tl-when">In development</div><div>
            <div class="tl-title">Standalone tolerancing software</div>
            <div class="tl-org">Python · connects to the optical model in Zemax OpticStudio</div>
            <p class="tl-body">A tolerancing tool that drives the Zemax model from outside it, running faster than the built-in tolerancer and offering analyses it does not provide. It includes a manufacturing feasibility estimator built on tolerance and cost data from real optical manufacturers, so a design can be judged against what workshops will actually produce rather than against nominal limits alone.</p></div></div>
          <div class="tl"><div class="tl-when">PhD work</div><div>
            <div class="tl-title">Mid-spatial-frequency distortion analysis pipeline</div>
            <div class="tl-org">Python · Zemax ZOS-API</div>
            <p class="tl-body">The pipeline behind the astrometric error analysis of MAVIS: it propagates mid-spatial-frequency figure errors through the system and quantifies their contribution to the distortion and to the astrometric error budget, including the field-rotation and wavelength dependencies. The results are published in the refereed JATIS paper.</p></div></div>
          <div class="tl"><div class="tl-when">Ongoing</div><div>
            <div class="tl-title">Orthonormal “Zernike” polynomials for non-circular apertures</div>
            <div class="tl-org">Python · <a class="a-link" href="{GITHUB}/OpticalDesignAnalyses" target="_blank" rel="noopener">OpticalDesignAnalyses</a> · also in <a class="a-link" href="https://github.com/AOtools/aotools" target="_blank" rel="noopener">AOtools</a></div>
            <p class="tl-body">Zernike polynomials are orthonormal only over a circular pupil, yet real apertures rarely are. Following the recursive Gram–Schmidt construction of Mahajan and Dai, this implementation generates an orthonormal basis for elliptical and other non-circular pupils, builds wavefront maps with arbitrary combinations of aberrations, and fits elliptical pupils to recover aberration coefficients. I used it in the mid-spatial-frequency distortion analysis of MAVIS, generating surface figure maps for the K-mirror.</p></div></div>
          <div class="tl"><div class="tl-when">Ongoing</div><div>
            <div class="tl-title">Dichroic coating analysis pipeline</div>
            <div class="tl-org">Python · <a class="a-link" href="{GITHUB}/OpticalDesignAnalyses" target="_blank" rel="noopener">OpticalDesignAnalyses</a></div>
            <p class="tl-body">Written to verify that manufactured coatings meet specification — originally for the MAVIS LGS and NGS dichroics, but applicable to any coating. It reads supplier datasheets in several formats and plots transmission and reflection; computes the mean over a given wavelength range; measures the spectral ripple and how far it exceeds the threshold; fits the notch and returns its coefficient and FWHM, using a machine-learning fit since a notch is not always Gaussian; finds the transition region between reflection and transmission and its width; locates local minima; computes optical density; and selects the spectral resolution of the data.</p></div></div>
          <div class="tl"><div class="tl-when">Ongoing</div><div>
            <div class="tl-title">Plate scale variation analysis pipeline</div>
            <div class="tl-org">Python · <a class="a-link" href="{GITHUB}/OpticalDesignAnalyses" target="_blank" rel="noopener">PlateScale</a></div>
            <p class="tl-body">Written for MAVIS and since generalised to any MCAO system, following the subaperture study of Negro (1984). It simulates an arbitrary NGS asterism, converts the tip-tilt wavefront error into deformable-mirror commands through the interaction matrix, and estimates the resulting displacement of stars in the science field — a full simulation of the distortion and plate-scale effects, with the individual functions usable on their own.</p></div></div>
          <div class="tl"><div class="tl-when">Ongoing</div><div>
            <div class="tl-title">Spectral data pipelines — Asiago campaigns</div>
            <div class="tl-org">Python · <a class="a-link" href="{GITHUB}" target="_blank" rel="noopener">GitHub</a></div>
            <p class="tl-body">Processing of the spectra from the OceanOptics HDX campaigns at the Galileo telescope, with identification of spectral lines, and the PSF pipeline prepared for the on-sky testing of the Fourier transform spectrograph.</p></div></div>
          <div class="tl"><div class="tl-when">Ongoing</div><div>
            <div class="tl-title">Project websites — EKARUS wiki and the OAO school</div>
            <div class="tl-org">Web development</div>
            <p class="tl-body">I built the EKARUS wiki, including the observation scheduler used to plan time on the bench, and the website holding the tutorials of the Observing with Adaptive Optics school.</p></div></div>
          <div class="tl"><div class="tl-when">Ongoing</div><div>
            <div class="tl-title">Optical analysis automation — Zemax ZOS-API</div>
            <div class="tl-org">INAF — Osservatorio Astronomico di Padova</div>
            <p class="tl-body">Automation of the repetitive parts of optical analysis in OpticStudio from Python: batch tolerancing, distortion mapping and the generation of the analyses that feed the error budgets.</p></div></div>
          <div class="tl"><div class="tl-when">Collaboration</div><div>
            <div class="tl-title">AOtools</div>
            <div class="tl-org">Open-source library for adaptive optics research, with Matthew Townson</div>
            <p class="tl-body">Contributor — <a class="a-link" href="https://github.com/AOtools/aotools" target="_blank" rel="noopener">github.com/AOtools/aotools</a></p></div></div>
        </div>

      </div>
    </div>
  </section>
''',

# ---------------------------------------------------------------- CV
"cv": '''
  <div class="hero" style="grid-template-columns:1fr; grid-template-areas:'title' 'text'">
    <div>
      <div class="eyebrow">Curriculum vitae</div>
      <h1>CV and skills</h1>
      <p class="lede">Education, positions and what I can actually do. The full CV, with every publication, talk and certificate, is a PDF.</p>
    </div>
  </div>

  <section class="section first">
    <div class="cv-head">
      <div><h2>Full curriculum vitae</h2><p>PDF · updated September 2026</p></div>
      <a class="btn btn-solid" href="../assets/cv/cv.pdf" download>Download PDF</a>
    </div>

    <div class="cv-block">
      <h3>Current position</h3>
      <div class="cv-line"><div class="cv-when">2025 —</div><div class="cv-what"><b>Technologist (terzo livello professionale)</b><span>INAF — Osservatorio Astronomico di Padova. “Development and optical analyses for the instrumentation with a large field of view”, scientific responsible Dr D. Greggio. Optical design and analysis, AIT and instrument software for MAVIS, EKARUS, MATTO and MEZZOCIELO. Leader of the opto-mechanical work package of EKARUS, of the optical and calibration work packages of MEZZOCIELO, and of the optical design of the MAVIS verification test bench.</span></div></div>
    </div>

    <div class="cv-block">
      <h3>Leading roles</h3>
      <div class="cv-line"><div class="cv-when">EKARUS</div><div class="cv-what"><b>Leader of the opto-mechanical work package</b><span>SCAO bench at the 1.82 m Copernico telescope, Asiago — with LAM and Durham University</span></div></div>
      <div class="cv-line"><div class="cv-when">MEZZOCIELO</div><div class="cv-what"><b>Leader of the optical work package</b><span>Ultra-wide-field telescope, INAF–OAPd</span></div></div>
      <div class="cv-line"><div class="cv-when">MEZZOCIELO</div><div class="cv-what"><b>Leader of the calibration work package</b><span>Ultra-wide-field telescope, INAF–OAPd</span></div></div>
      <div class="cv-line"><div class="cv-when">MAVIS</div><div class="cv-what"><b>Lead of the optical design of the verification test bench</b><span>ESO VLT Adaptive Optics Facility, UT4</span></div></div>
    </div>

    <div class="cv-block">
      <h3>Education</h3>
      <div class="cv-line"><div class="cv-when">2022 — 2025</div><div class="cv-what"><b>PhD in Astronomy</b><span>University of Padova in association with INAF. Thesis: “Design and development of a MCAO system for the next generation of astronomical instruments: MAVIS case”, supervisors Dr D. Greggio and Dr V. Viotto. <span class="award">INAF PhD fellowship</span>: “Optical design and development of a high performance adaptive optics system for next generation instrumentation onboard 8–40 m class telescopes”.</span></div></div>
      <div class="cv-line"><div class="cv-when">2020 — 2022</div><div class="cv-what"><b>MSc Astronomy &amp; Physics, with honours, 100/100</b><span>V. N. Karazin Kharkiv National University. Thesis: “Statistical analysis of microlensing events observed during phase IV of the OGLE project”, supervisor Dr A. Sergeev. <span class="award">Best graduate of the faculty — <i>Ingenio et Moribus</i> award</span>.</span></div></div>
      <div class="cv-line"><div class="cv-when">2016 — 2020</div><div class="cv-what"><b>BSc Astronomy &amp; Physics, with honours, 97/100</b><span>V. N. Karazin Kharkiv National University. Thesis: “Determination of the parameters of a gravitationally lensed system using OGLE microlensing event observations”, supervisor Dr A. Sergeev.</span></div></div>
    </div>

    <div class="cv-block">
      <h3>Previous positions</h3>
      <div class="cv-line"><div class="cv-when">2022</div><div class="cv-what"><b>Research fellow (borsista)</b><span>INAF–OAPd — “Numerical simulations of observations with big telescopes”: MICADO performance verification for the ELT. Supervisor Dr M. Gullieuszik.</span></div></div>
      <div class="cv-line"><div class="cv-when">2021</div><div class="cv-what"><b>Research assistant</b><span>Institute of Astronomy, V. N. Karazin Kharkiv National University — gravitational lensing by an inhomogeneous ring-like system with a central mass. Supervisors Dr E. Bannikova and Dr K. Sysoliatina.</span></div></div>
    </div>

  </section>
<section class="section">
    <div class="sec-head"><h2>Skills</h2><p class="sub">A PhD spent between a ray-trace and an optical bench leaves an unusual combination: I can specify an instrument, build and align it, write the software that runs it, and analyse what comes out.</p></div>
    <div class="skill-grid">
      <div class="skill-card">
        <h3>Optical design and modelling</h3>
        <p class="note">Where most of my publication record sits.</p>
        <div class="skill-row"><span class="skill-name">ANSYS Zemax OpticStudio<small>Sequential and non-sequential; ZOS-API automation in Python</small></span><span class="lvl adv">Advanced</span></div>
        <div class="skill-row"><span class="skill-name">Tolerancing and error budgets<small>Manufacturing tolerances through to astrometric performance</small></span><span class="lvl adv">Advanced</span></div>
        <div class="skill-row"><span class="skill-name">Distortion, PSF, ghost and stray-light analysis<small>Field-variable distortion, mid-spatial-frequency errors, thermal analysis</small></span><span class="lvl adv">Advanced</span></div>
        <div class="skill-row"><span class="skill-name">Autodesk Inventor, AutoCAD<small>3D modelling, ISO technical drawings, supplier documentation</small></span><span class="lvl mid">Working</span></div>
        <div class="skill-row"><span class="skill-name">OpenFilters<small>Coating and filter design</small></span><span class="lvl base">Basics</span></div>
      </div>
      <div class="skill-card">
        <h3>Laboratory and integration</h3>
        <p class="note">Hands on the hardware, not only the model.</p>
        <div class="skill-row"><span class="skill-name">Optical alignment<small>Benches, relays, wavefront-sensor channels, Coudé bench</small></span><span class="lvl adv">Advanced</span></div>
        <div class="skill-row"><span class="skill-name">Zygo interferometry<small>Surface and wavefront measurement</small></span><span class="lvl adv">Advanced</span></div>
        <div class="skill-row"><span class="skill-name">AIT for AO systems<small>Assembly, integration and test of MCAO and SCAO hardware</small></span><span class="lvl adv">Advanced</span></div>
        <div class="skill-row"><span class="skill-name">Transmission and reflectivity measurement<small>Filters, telescope optics, spectrometer numerical aperture</small></span><span class="lvl adv">Advanced</span></div>
      </div>
      <div class="skill-card">
        <h3>Programming</h3>
        <p class="note">Instrument control, pipelines and analysis.</p>
        <div class="skill-row"><span class="skill-name">Python<small>Data science, machine learning, ZOS-API, analysis pipelines</small></span><span class="lvl adv">Senior</span></div>
        <div class="skill-row"><span class="skill-name">C / C++ and C#<small>Instrument control and real-time code</small></span><span class="lvl mid">Intermediate</span></div>
        <div class="skill-row"><span class="skill-name">Wolfram Mathematica, Mathcad<small>Analytical modelling</small></span><span class="lvl mid">Intermediate</span></div>
        <div class="skill-row"><span class="skill-name">Bash, JavaScript, HTML / CSS<small>Scripting and web</small></span><span class="lvl base">Junior</span></div>
        <div class="skill-row"><span class="skill-name">Docker, Git, GitHub, GitLab, Jupyter, LaTeX<small>Linux and Windows</small></span><span class="lvl mid">Working</span></div>
      </div>
      <div class="skill-card">
        <h3>Observation and data</h3>
        <p class="note">From the telescope through to the catalogue.</p>
        <div class="skill-row"><span class="skill-name">Telescope operation<small>Remote and on-site; observing plans, acquisition and post-processing</small></span><span class="lvl mid">Working</span></div>
        <div class="skill-row"><span class="skill-name">Virtual Observatory and archives<small>Astroquery, ADQL/SQL, cross-matching — Gaia, SIMBAD, VizieR, OGLE</small></span><span class="lvl adv">Advanced</span></div>
        <div class="skill-row"><span class="skill-name">Analysis tools<small>GALFIT, SAOImage DS9, TOPCAT, Aladin, SimCADO</small></span><span class="lvl mid">Working</span></div>
        <div class="skill-row"><span class="skill-name">Machine learning<small>Certificates: INAF–IASF Milano 2024; Macerata 2022</small></span><span class="lvl mid">Working</span></div>
      </div>
    </div>
  </section>

  <section class="section">
    <div class="band">
      <div class="sec-head"><h2>Languages</h2></div>
      <div class="lang-row">
        <div class="lang"><b>Ukrainian</b><span class="meter top"><i style="width:100%"></i></span><span class="cefr">Native</span></div>
        <div class="lang"><b>English</b><span class="meter top"><i style="width:78%"></i></span><span class="cefr">C1</span></div>
        <div class="lang"><b>Italian</b><span class="meter mid"><i style="width:62%"></i></span><span class="cefr">B2</span></div>
        <div class="lang"><b>Spanish</b><span class="meter mid"><i style="width:46%"></i></span><span class="cefr">B1</span></div>
        <div class="lang"><b>German</b><span class="meter low"><i style="width:30%"></i></span><span class="cefr">A2</span></div>
      </div>
    </div>
  </section>

  <section class="section">
    <div class="sec-head"><h2>Training</h2></div>
    <div class="tl"><div class="tl-when">Dec 2024</div><div><div class="tl-title">Optical Engineering</div><div class="tl-org">University of Colorado Boulder</div></div></div>
    <div class="tl"><div class="tl-when">Jan 2024</div><div><div class="tl-title">Machine and Deep Learning</div><div class="tl-org">INAF — IASF Milano</div></div></div>
    <div class="tl"><div class="tl-when">Jul 2022</div><div><div class="tl-title">Introduction to Machine Learning</div><div class="tl-org">University of Macerata</div></div></div>
  </section>
''',

# ---------------------------------------------------------------- PUBLICATIONS
"publications": '''
  <div class="hero" style="grid-template-columns:1fr; grid-template-areas:'title' 'text'">
    <div>
      <div class="eyebrow">Publications</div>
      <h1>Publications and talks</h1>
      <p class="lede">One refereed paper, eleven conference papers and proceedings, two papers in preparation. ADS and ORCID stay current.</p>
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
    <div class="sec-head"><h2>In preparation</h2></div>
    <div class="row"><div class="row-top"><span class="row-title">Application of the OceanOptics spectrometer in astronomy</span><span class="row-when">in prep.</span></div>
      <p class="row-sub"><b>Rebrysh, O.</b>, Gomes Machado, T. S., Cerpelloni, P., Radhakrishnan Santhakumari, K. K. et al.</p></div>
    <div class="row"><div class="row-top"><span class="row-title">Reflectivity of the Galileo telescope mirrors before and after re-coating</span><span class="row-when">in prep.</span></div>
      <p class="row-sub">Umbriaco, G. et al.</p></div>
  </section>

  <section class="section">
    <div class="sec-head"><h2>Conference proceedings — first author</h2></div>
    <div class="row"><div class="row-top"><span class="row-title">MiniMATTO: towards the practical implementation of the MATTO test bench</span><span class="row-when">2026</span></div>
      <p class="row-sub"><b>Rebrysh, O.</b>, Merli, L., Ballone, A. et al. — <em>SPIE Proc. 14150, 2754–2765</em></p></div>
    <div class="row"><div class="row-top"><span class="row-title"><a class="a-link" href="https://spie.org/optics-photonics/presentation/Analysis-of-the-differential-distortions-in-multi-conjugate-adaptive-optics/13623-43" target="_blank" rel="noopener">Analysis of the differential distortions in MCAO-assisted astronomical instruments: the MAVIS perspective</a></span><span class="row-when">2025</span></div>
      <p class="row-sub"><b>Rebrysh, O.</b>, Greggio, D., Viotto, V. et al. — <em>SPIE Proc. 13623, 270–283</em></p></div>
    <div class="row"><div class="row-top"><span class="row-title"><a class="a-link" href="https://www.spiedigitallibrary.org/conference-proceedings-of-spie/13097/1309730/MAVIS-the-verification-test-bench/10.1117/12.3018479.short" target="_blank" rel="noopener">MAVIS: the verification test bench</a></span><span class="row-when">2024</span></div>
      <p class="row-sub"><b>Rebrysh, O.</b>, Greggio, D., Stroebele, S., Benhizia, H. et al. — <em>SPIE Proc. 13097, 726–731</em></p></div>
    <div class="row"><div class="row-top"><span class="row-title"><a class="a-link" href="https://www.spiedigitallibrary.org/conference-proceedings-of-spie/13019/130190B/MAVIS--optical-distortions-of-the-NGS-WFS-channel-and/10.1117/12.3016306.short" target="_blank" rel="noopener">MAVIS: optical distortions of the NGS WFS channel and their impact on the plate scale variation during tracking</a></span><span class="row-when">2024</span></div>
      <p class="row-sub"><b>Rebrysh, O.</b>, Greggio, D., Carla, G., Agapito, G. et al. — <em>SPIE Proc. 13019, 46–53</em></p></div>
    <div class="row"><div class="row-top"><span class="row-title">Gravitational lensing effects on an inhomogeneous ring with a central mass</span><span class="row-when">2021</span></div>
      <p class="row-sub"><b>Rebrysh, A.</b>, Sysoliatina, K., Bannikova, E. — <em>International Conference for Young Professionals in Physics and Technology, Kharkiv</em></p></div>
    <div class="row"><div class="row-top"><span class="row-title">Manifestations of the effect of gravitational lensing in the Universe</span><span class="row-when">2019</span></div>
      <p class="row-sub"><b>Rebrysh, A.</b>, Sergeyev, A. — <em>XV All-Ukrainian student science conference “Physics and technological progress”, Kharkiv</em></p></div>
  </section>

  <section class="section">
    <div class="sec-head"><h2>Conference proceedings — co-author</h2></div>
    <div class="row"><div class="row-top"><span class="row-title">MATTO: updates from the MAD multi-conjugate adaptive techniques test optics design</span><span class="row-when">2024</span></div>
      <p class="row-sub">Di Filippo, S., Greggio, D., Viotto, V. et al., incl. <b>Rebrysh, O.</b> — <em>SPIE Proc. 13097, 130973F</em></p></div>
    <div class="row"><div class="row-top"><span class="row-title">MAVIS: progress toward the final design review</span><span class="row-when">2024</span></div>
      <p class="row-sub">Rigaut, F., Brodrick, D., McDermid, R. et al., incl. <b>Rebrysh, O.</b> — <em>SPIE Proc. 13097, 130970I</em></p></div>
    <div class="row"><div class="row-top"><span class="row-title">MAVIS: mechanical design and prototyping of the adaptive optics module toward the FDR</span><span class="row-when">2024</span></div>
      <p class="row-sub">Aliverti, M., Doniselli, S., Greggio, D., <b>Rebrysh, O.</b> et al. — <em>SPIE Proc. 13096, 130968X</em></p></div>
    <div class="row"><div class="row-top"><span class="row-title">Opto-mechanical design of a bifocal panoramic lens for space applications</span><span class="row-when">2024</span></div>
      <p class="row-sub">Greggio, D., Martini, P., Simioni, E., <b>Rebrysh, O.</b> et al. — <em>SPIE Proc. 13092, 2414–2422</em></p></div>
    <div class="row"><div class="row-top"><span class="row-title">Statistical basis functions for modelling mid-spatial frequency errors in asphere manufacturing</span><span class="row-when">2024</span></div>
      <p class="row-sub">Vaughn, I. J., Kruse, A. W., Taylor, B., Greggio, D., <b>Rebrysh, O.</b> — <em>SPIE Proc. 13100, 101–108</em></p></div>
    <div class="row"><div class="row-top"><span class="row-title">Modelling performance degradation of typical mid-spatial frequency errors in diamond-machined mirror arrays in the GMTIFS integral field unit</span><span class="row-when">2024</span></div>
      <p class="row-sub">Kruse, A. W., Vaughn, I. J., <b>Rebrysh, O.</b>, Greggio, D., Sharp, R. — <em>SPIE Proc. 13100, 1208–1215</em></p></div>
    <div class="row"><div class="row-top"><span class="row-title">MAVIS: astrometric and NCPA calibration plan</span><span class="row-when">2023</span></div>
      <p class="row-sub">Cranney, J., Chunga, J., Liua, X. et al., incl. <b>Rebrysh, O.</b> — <em>AO4ELT7 conference paper</em></p></div>
  </section>

  <section class="section">
    <div class="cols">
      <div class="col"><h3>Talks</h3><ul>
        <li><b>2025</b> — SPIE Optics + Photonics, San Diego: differential distortions in MCAO-assisted instruments</li>
        <li><b>2024</b> — SPIE Optical Systems Design, Strasbourg: NGS WFS distortions and plate scale variation during tracking</li>
        <li><b>2023</b> — NYRIA workshop: the impact of mid-spatial frequency optical figure errors on the astrometric performance of MAVIS</li>
        <li><b>2021</b> — ICYPPT, Kharkiv: lensing by an inhomogeneous ring with a central mass</li></ul></div>
      <div class="col"><h3>Posters</h3><ul>
        <li><b>2026</b> — SPIE Astronomical Telescopes + Instrumentation, Copenhagen: MiniMATTO</li>
        <li><b>2025</b> — AO4ELT8, Viña del Mar: final optical design of the MAVIS AO module</li>
        <li><b>2024</b> — SPIE Astronomical Telescopes + Instrumentation, Yokohama: MAVIS verification test bench</li></ul></div>
    </div>
  </section>

  <section class="section">
    <div class="sec-head"><h2>Technological products and reports</h2><p class="sub">Software and documentation produced alongside the papers. Details on the <a class="a-link" href="experience.html">Experience</a> page.</p></div>
    <div class="cols">
      <div class="col"><h3>Software</h3><ul>
        <li>Orthonormal “Zernike” polynomials for elliptical apertures</li>
        <li>Dichroic coating analysis pipeline</li>
        <li>Plate scale variation analysis pipeline</li>
        <li>Contributions to the AOtools library</li></ul></div>
      <div class="col"><h3>Internal MAVIS documentation</h3><ul>
        <li>AOM design description</li>
        <li>AOM optical analysis report</li>
        <li>Verification test bench — optical design and documentation</li>
        <li>Review of the imager design description</li></ul></div>
    </div>
  </section>
''',

# ---------------------------------------------------------------- CONTACT
"contact": f'''
  <div class="hero" style="grid-template-columns:1fr; grid-template-areas:'title' 'text'">
    <div>
      <div class="eyebrow">Contact</div>
      <h1>Get in touch</h1>
      <p class="lede">I am looking for postdoc and research positions, particularly ones where I can spend more time on the science. Questions about MAVIS or the test benches are welcome too.</p>
    </div>
  </div>

  <section class="section first">
    <a class="linkrow" href="mailto:oleksandra.rebrysh@inaf.it"><span><span class="lr-name">Email</span><span class="lr-sub">oleksandra.rebrysh@inaf.it</span></span><span class="arrow">→</span></a>
    <a class="linkrow" href="../assets/cv/cv.pdf"><span><span class="lr-name">Curriculum vitae</span><span class="lr-sub">PDF · updated September 2026</span></span><span class="arrow">→</span></a>
    <a class="linkrow" href="https://scholar.google.com/citations?hl=en&amp;user=6pmY998AAAAJ" target="_blank" rel="noopener"><span><span class="lr-name">Google Scholar</span><span class="lr-sub">Citations and co-authors</span></span><span class="arrow">→</span></a>
    <a class="linkrow" href="https://orcid.org/0009-0003-4546-8301" target="_blank" rel="noopener"><span><span class="lr-name">ORCID</span><span class="lr-sub">0009-0003-4546-8301</span></span><span class="arrow">→</span></a>
    <a class="linkrow" href="https://ui.adsabs.harvard.edu/search/q=author%3A%22Rebrysh%2C%20O.%22" target="_blank" rel="noopener"><span><span class="lr-name">NASA ADS</span><span class="lr-sub">Publication list, always current</span></span><span class="arrow">→</span></a>
    <a class="linkrow" href="{GITHUB}" target="_blank" rel="noopener"><span><span class="lr-name">GitHub</span><span class="lr-sub">Optical analysis tools and pipelines</span></span><span class="arrow">→</span></a>
    <a class="linkrow" href="https://www.linkedin.com/in/alexandra-rebrysh" target="_blank" rel="noopener"><span><span class="lr-name">LinkedIn</span><span class="lr-sub">alexandra-rebrysh</span></span><span class="arrow">→</span></a>
  </section>
''',
}}
