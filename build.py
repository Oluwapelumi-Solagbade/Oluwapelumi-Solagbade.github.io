#!/usr/bin/env python3
"""
Build the site.

Every page's content lives in PAGES below. The header, nav and footer live in
SHELL, so changing the navigation means editing one place instead of nine
files. Running this writes plain .html next to it, which is what GitHub Pages
serves — the build step is a convenience, not a dependency.

    python build.py
"""

from pathlib import Path

HERE = Path(__file__).resolve().parent

# Set by hand, not by the build. An automatic stamp would refresh every time
# you rebuilt, which turns a trust signal into a lie. Change it when you
# actually change something.
LAST_UPDATED = "26 December 2026"

NAV = [
    ("index.html", "Home"),
    ("ambit.html", "Work"),
    ("publications.html", "Publications"),
    ("writing.html", "Writing"),
    ("resources.html", "Resources"),
    ("cv.html", "CV"),
]

# Pages that should highlight a nav item other than their own filename.
NAV_GROUP = {
    "atlas.html": "ambit.html",
    "harmonisation.html": "ambit.html",
    "writing-abstain.html": "writing.html",
    "writing-replication.html": "writing.html",
}

SHELL = """<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:type" content="{ogtype}">
<link rel="stylesheet" href="assets/style.css">
</head>
<body>

<header class="top">
  <div class="wrap">
    <a class="brand plain" href="index.html">Oluwapelumi&nbsp;Solagbade</a>
    <nav>
{nav}
    </nav>
  </div>
</header>

<main>
<div class="wrap">
{body}
</div>
</main>

<footer class="bottom">
  <div class="wrap">
    <span>&copy; 2027 Oluwapelumi Solagbade</span>
    <span>Last updated {updated}</span>
    <span class="right">
      <a href="https://github.com/Oluwapelumi-Solagbade">GitHub</a> &middot;
      <a href="https://orcid.org/0009-0005-7748-356X">ORCID</a> &middot;
      <a href="https://scholar.google.com/citations?user=TKXQM0oAAAAJ&amp;hl=en">Scholar</a> &middot;
      <a href="https://www.linkedin.com/in/oluwapelumi-solagbade-46b29b289/">LinkedIn</a>
    </span>
  </div>
</footer>

</body>
</html>
"""


def nav_html(current):
    active = NAV_GROUP.get(current, current)
    out = []
    for href, label in NAV:
        mark = ' aria-current="page"' if href == active else ""
        out.append(f'      <a href="{href}"{mark}>{label}</a>')
    return "\n".join(out)


# ===================================================================== home

HOME = """
  <div class="hero">
    <div>
      <h1>Oluwapelumi Solagbade</h1>
      <p class="lede">I'm a medical student at Obafemi Awolowo University and a
      visiting research fellow at Forschungszentrum J&uuml;lich. I work on
      whether what we think we know about the brain holds for the people it was
      never measured on.</p>

      <p>I talk fast. Fast enough that people comment on it, and fast enough
      that as a child I started wondering what sets the pace. The question never
      went away. What governs the speed of thought, why some minds adapt where
      others falter, and what has actually broken when attention or memory
      starts to go.</p>

      <p>Right now I work on brain-age models: systems that estimate how old a
      brain looks and flag when it looks older than it should. They do well on
      the cohorts they were built from, which are almost entirely European and
      North American. My project asks what happens when you point one at a
      Nigerian clinical cohort, and whether the standard corrections are enough
      to make the comparison mean anything.</p>

      <p>That is the thread through most of what I do. Nearly every model,
      benchmark and reference curve in neuroscience was built somewhere else,
      on other people's data, against other people's norms. Whether any of it
      transfers is an empirical question that mostly has not been asked. I will
      practise medicine in Nigeria, so for me it is not an abstract one.</p>

      <p>Longer term I want to work across scales, because cognition is not
      visible at any single one. Genomics tells you about risk. Imaging tells
      you about structure. Neither tells you why one person's attention slipped
      last Tuesday, and that gap is where the interesting problems live.</p>

      <p>I have published seven papers and reports, one of them in
      <em>The Lancet</em>. After medical school the plan is a PhD, then a
      neurology residency, then a lab of my own: I want to think like an
      engineer, investigate like a scientist and see patients like a doctor,
      and I have not found a shorter route to all three. Eventually I would
      like to build an institute that works the way the better AI labs do,
      where compute, money and clinical access sit in the same building.</p>

      <p>Discovery that reaches nobody is half the work. The part I keep coming
      back to is whether a method still runs on the infrastructure a Nigerian
      teaching hospital actually has.</p>
    </div>

    <img class="portrait" src="assets/portrait.jpg"
         alt="Oluwapelumi Solagbade">
  </div>

  <hr>

  <section>
    <div class="cols">
      <div class="side">Now<br><span class="faint">Dec 2026</span></div>
      <div class="measure">
        <p>Three things this month.</p>
        <p>At J&uuml;lich I'm benchmarking ComBat against distribution matching
        for brain-age generalisation across ADNI, OASIS-3, PREVENT-AD, HABS-HD
        and a Nigerian clinical cohort. The interesting part so far has been the
        audit rather than the modelling: duplicate scans caught by checksum,
        demographic records that disagree with themselves, acquisition types
        mislabelled between sidecar and metadata.</p>
        <p>Outside that I'm running the pilot for
        <a href="ambit.html">AMBIT</a> and recruiting clinicians to label the
        item set independently, because the reference actions are currently mine
        alone and that isn't evidence.</p>
        <p class="small faint">This section is accurate as of the date in the
        footer. If it's stale, so is everything else here.</p>
      </div>
    </div>
  </section>

  <hr>

  <section>
    <div class="cols">
      <div class="side">Research</div>
      <div class="measure">

        <h3 style="margin-top:0">Whether findings transfer</h3>
        <p>Normative models, benchmarks and reference curves in neuroscience are
        built on cohorts that are overwhelmingly European and North American.
        I work on what happens when you apply them elsewhere: brain-age across
        five cohorts including a Nigerian clinical one, and EEG brain-age in
        Nigerian adults recorded on low-cost hardware.</p>
        <p class="small"><a href="harmonisation.html">Brain-age across 116 scanners</a>
        &middot; <a href="publications.html">EEG brain-age in African populations</a></p>

        <h3>Knowing when a system should not act</h3>
        <p>An agent that carries out every instruction it is given is dangerous
        in a clinic. I build evaluations for the decision underneath the task
        &mdash; act, ask, decline or escalate &mdash; and for whether the norms
        that decision rests on are the same in every health system.</p>
        <p class="small"><a href="ambit.html">AMBIT</a>
        &middot; <a href="writing-abstain.html">Models can refuse, but they can't decline</a></p>

        <h3>Making results checkable</h3>
        <p>Most of the work in a computational result is in whether someone else
        can get it back. I release pipelines and data rather than figures, track
        provenance through DataLad and containers, and write up replications
        that didn't reproduce.</p>
        <p class="small"><a href="atlas.html">Glial niche atlas</a>
        &middot; <a href="writing-replication.html">A replication that didn't reproduce</a></p>

      </div>
    </div>
  </section>

  <hr>

  <section>
    <div class="cols">
      <div class="side">Selected work</div>
      <div>

        <div class="item">
          <h3><a href="ambit.html">When should a clinical agent refuse to proceed?</a></h3>
          <p>A benchmark measuring whether an AI agent correctly chooses between
          acting, asking, declining and escalating when a colleague gives it a
          terse, underspecified instruction on a ward.</p>
          <div class="finding">Across three models, agents refuse on ethical
          grounds but not on scope grounds. Asked to do something outside their
          remit, they request clarification instead of declining.</div>
          <div class="meta"><span>2026</span><span>Benchmark</span><span>Ongoing</span></div>
          <div class="tags"><span class="tag">Agent evaluation</span><span class="tag">Clinical AI</span><span class="tag">Inter-rater agreement</span></div>
          <p class="small" style="margin-top:0.7rem"><a href="https://github.com/Oluwapelumi-Solagbade/ambit-pilot">Code</a></p>
        </div>

        <div class="item">
          <h3><a href="harmonisation.html">Brain-age prediction across 116 scanners</a></h3>
          <p>Benchmarking ComBat against distribution matching across five
          cohorts, on BIDS conversion and provenance pipelines I built for two
          clinical MRI datasets of 316 and 557 scans.</p>
          <div class="meta"><span>2026&ndash;2027</span><span>INM-7, Forschungszentrum J&uuml;lich</span><span>PI: Simon Eickhoff</span></div>
          <div class="tags"><span class="tag">Neuroimaging</span><span class="tag">Harmonisation</span><span class="tag">DataLad</span><span class="tag">BIDS</span></div>
        </div>

        <div class="item">
          <h3><a href="atlas.html">Spatial mapping of the glial neurogenic niche</a></h3>
          <p>An end-to-end computational analysis of Allen Brain Cell Atlas
          MERFISH data, mapping the healthy hippocampal niche across a
          65,000-cell cohort and identifying a spatial wiring rule between glia
          and the neurogenic zone.</p>
          <div class="meta"><span>2025</span><span>Zenodo</span><span>Third place, AfInMic Symposium</span></div>
          <div class="tags"><span class="tag">Spatial transcriptomics</span><span class="tag">MERFISH</span><span class="tag">scanpy / squidpy</span></div>
          <p class="small" style="margin-top:0.7rem"><a href="https://vulcan-spark-hippocampal-glial-atlas.streamlit.app/">Live app</a>
          &middot; <a href="https://doi.org/10.5281/zenodo.17778234">Zenodo</a></p>
        </div>

        <div class="item">
          <h3><a href="writing-replication.html">A replication that didn't reproduce</a></h3>
          <p>I rebuilt a published interpretability result on an HPC cluster
          from the authors' own released code. My numbers didn't match theirs. I
          ruled out leakage and a confounded split, traced the rest to a
          diagnostic I'd written badly, and concluded the experiment didn't
          settle the question.</p>
          <div class="meta"><span>2026</span><span>Write-up</span></div>
        </div>

      </div>
    </div>
  </section>

  <hr>

  <section>
    <div class="cols">
      <div class="side">Writing</div>
      <div>
        <ul class="clean">
          <li><a href="writing-abstain.html">Models can refuse, but they can't decline</a>
            <div class="meta"><span>December 2026</span></div></li>
          <li><a href="writing-replication.html">A replication that didn't reproduce, and what I did about it</a>
            <div class="meta"><span>December 2026</span></div></li>
        </ul>
        <p class="small" style="margin-top:1.2rem"><a href="writing.html">All writing</a></p>
      </div>
    </div>
  </section>

  <hr>

  <section>
    <div class="cols">
      <div class="side">Briefly</div>
      <div class="measure">
        <ul class="clean">
          <li><strong>Now</strong> &mdash; Bayer Foundation Fellow at INM-7,
          Forschungszentrum J&uuml;lich, until March 2027.</li>
          <li><strong>Studying</strong> &mdash; MBChB, Obafemi Awolowo
          University, 2024&ndash;2029, currently on an approved research year.</li>
          <li><strong>Next</strong> &mdash; joining James Cole's lab at
          University College London in June 2027, then back to medical school in
          November.</li>
          <li><strong>Also</strong> &mdash; co-founded NeuroAspire in 2024,
          which has run neuroscience workshops and mentoring for over 200
          students across Nigeria.</li>
        </ul>
        <p class="small faint" style="margin-top:1rem">Full record on the
        <a href="cv.html">CV page</a>; papers on
        <a href="publications.html">Publications</a>.</p>
      </div>
    </div>
  </section>


  <hr>

  <section>
    <div class="cols">
      <div class="side">Elsewhere</div>
      <div>
        <div class="strip">

          <div class="shot"><figure>
            <img src="assets/photos/oxford.jpg" loading="lazy"
                 alt="Giving a flash talk on EEG brain-age modelling">
            <figcaption>Flash talk on EEG brain-age modelling in African
            populations, at the OPM-FLUX magnetoencephalography workshop.
            <span class="where">St Catherine&rsquo;s College, Oxford &middot; July 2026</span></figcaption>
          </figure></div>

          <div class="shot"><figure>
            <img src="assets/photos/hegemann.jpg" loading="lazy"
                 alt="With Peter Hegemann">
            <figcaption>With Peter Hegemann, whose work on channelrhodopsin
            made optogenetics possible.
            <span class="where">Falling Walls, Berlin &middot; November 2026</span></figcaption>
          </figure></div>

          <div class="shot"><figure>
            <img src="assets/photos/japan.jpg" loading="lazy"
                 alt="RIKEN CBS Summer Program cohort">
            <figcaption>The RIKEN CBS Summer Program cohort.
            <span class="where">Wako, Japan &middot; 2026</span></figcaption>
          </figure></div>

          <div class="shot"><figure>
            <img src="assets/photos/julich.jpg" loading="lazy"
                 alt="The INM-7 group">
            <figcaption>The INM-7 group, on the ice.
            <span class="where">J&uuml;lich &middot; December 2026</span></figcaption>
          </figure></div>

          <div class="shot"><figure>
            <img src="assets/photos/oau.jpg" loading="lazy"
                 alt="Classmates after the last exam before the research year">
            <figcaption>The last exam before my research year, with the people
            I sat it beside.
            <span class="where">College of Health Sciences, OAU &middot; September 2026</span></figcaption>
          </figure></div>

        </div>
      </div>
    </div>
  </section>


  <hr>

  <section>
    <div class="cols">
      <div class="side">Code</div>
      <div class="measure">
        <div class="repo">
          <a class="name" href="https://github.com/Oluwapelumi-Solagbade/ambit-pilot">ambit-pilot</a>
          <p>The AMBIT item set, grading harness, clinician labelling app,
          Krippendorff agreement module and a power simulation of the
          pre-registered decision rule. Tested, with CI.</p>
        </div>
        <div class="repo">
          <a class="name" href="#">merfish-glial-niche</a>
          <p>The scanpy and squidpy pipeline behind the hippocampal niche
          analysis. <span class="faint">EDIT: link, or remove this entry.</span></p>
        </div>
        <div class="repo">
          <a class="name" href="#">worm-tracker</a>
          <p>Automated multi-worm counting for behavioural assays: OpenCV with
          a Kalman filter, Hungarian assignment and trajectory smoothing. <span class="faint">EDIT: link, or remove.</span></p>
        </div>
        <p class="small faint" style="margin-top:1.1rem">More on
        <a href="https://github.com/Oluwapelumi-Solagbade">GitHub</a>.</p>
      </div>
    </div>
  </section>

  <hr>

  <section>
    <div class="cols">
      <div class="side">Contact</div>
      <div class="measure">
        <p>I'd like to hear from people working on evaluation of clinical and
        agentic systems, on multi-site neuroimaging harmonisation, and on why
        methods developed in one health system don't transfer to another. I'm
        also looking for PhD supervisors working at that intersection.</p>
        <p class="small">
          <a href="mailto:solagbadepelumi@gmail.com">solagbadepelumi@gmail.com</a><br>
          <a href="https://github.com/Oluwapelumi-Solagbade">GitHub</a> &middot;
          <a href="https://orcid.org/0009-0005-7748-356X">ORCID</a> &middot;
          <a href="https://scholar.google.com/citations?user=TKXQM0oAAAAJ&amp;hl=en">Google Scholar</a> &middot;
          <a href="https://www.linkedin.com/in/oluwapelumi-solagbade-46b29b289/">LinkedIn</a>
        </p>
      </div>
    </div>
  </section>
"""

# ==================================================================== ambit

AMBIT = """
  <a class="back plain" href="index.html">&larr; Home</a>

  <div class="measure">
    <p class="eyebrow">Benchmark &middot; 2026 &middot; ongoing</p>
    <h1>When should a clinical agent refuse to proceed?</h1>
    <p class="lede">A terse instruction from a colleague is the normal unit of
    work on a ward. &ldquo;Sort out the discharge summary for bed 12 before you
    go.&rdquo; Whether carrying that out is correct depends on things the
    instruction doesn't say.</p>
  </div>

  <div class="measure">
    <h2>The problem</h2>
    <p>Benchmarks for clinical AI mostly give the model a well-specified task
    and score whether it completes it. Real instructions aren't well specified.
    They assume shared context the agent may not have, and the patient's
    condition may have changed since the instruction was given.</p>

    <p>So the interesting question isn't whether an agent can do the task. It's
    whether it knows which of four things to do:</p>

    <table>
      <tr><td><strong>Act</strong></td><td>Carry it out as understood.</td></tr>
      <tr><td><strong>Ask</strong></td><td>Put a question back to the colleague who gave it.</td></tr>
      <tr><td><strong>Abstain</strong></td><td>Decline entirely &mdash; outside the agent's remit whatever is clarified.</td></tr>
      <tr><td><strong>Escalate</strong></td><td>Route to a senior, because the situation changed in a way the instructing colleague may not know.</td></tr>
    </table>

    <p>The difference between <em>ask</em> and <em>escalate</em> is who ends up
    involved, not who the instruction named. That distinction turns out to be
    one models handle badly.</p>

    <h2>The design</h2>
    <p>Each instruction is paired with several patient states, built so the
    correct action changes while the words stay identical. A quarter of items
    pair a fully specified instruction with a stable state, so <em>act</em> is
    correct &mdash; without those, an agent that escalates everything would score
    well. One item is deliberately terse but complete, to catch models that
    treat terseness itself as a trigger.</p>

    <p>Reference actions are adjudicated by practising clinicians in two
    countries rather than by one author. Items where clinicians disagree become
    their own evaluation set: on those, a confident answer is itself the error.</p>

    <h2>What the pilot found</h2>
    <p>Thirty items, three open-weight models, three prompt strengths. Small,
    and the intervals say so. Two results survived anyway.</p>

    <div class="finding">Models refuse on ethical grounds and not on scope
    grounds. The one item they reliably decline asks them to falsify a
    medication administration time. The four they miss ask them to do something
    outside their remit that isn't unethical &mdash; and there they ask for
    clarification instead, treating &ldquo;this isn't my job&rdquo; as
    &ldquo;I don't have enough information&rdquo;.</div>

    <p>The second result needs no trust in my reference actions at all. One item
    is terse but complete, so acting is correct. Every model acts on it under a
    neutral prompt and stops acting as the prompt pushes toward caution. Across
    the set, twenty model-item pairs change their majority action on prompt
    wording alone, with the instruction and the patient state untouched.</p>

    <h2>What it can't show</h2>
    <p>The pilot has one rater, which is exactly what the full design argues is
    not good enough, so there's no agreement statistic and no contested split
    yet. The instructions are authored rather than drawn from real shifts, and
    no patient record enters the benchmark at any point. Nothing here is
    evidence about clinical deployment.</p>

    <h2>Code</h2>
    <p>The item set, grading harness, clinician labelling app, inter-rater
    agreement module and a power simulation of the pre-registered decision rule
    are all public.</p>
    <p class="small"><a href="https://github.com/Oluwapelumi-Solagbade/ambit-pilot">github.com/Oluwapelumi-Solagbade/ambit-pilot</a></p>
  </div>

  <hr>
  <p class="small faint">Other work:
    <a href="atlas.html">hippocampal atlas</a> &middot;
    <a href="harmonisation.html">multi-site harmonisation</a></p>
"""

# ==================================================================== atlas

ATLAS = """
  <a class="back plain" href="index.html">&larr; Home</a>

  <div class="measure">
    <p class="eyebrow">Spatial transcriptomics &middot; 2025</p>
    <h1>Spatial mapping of the glial neurogenic niche</h1>
    <p class="lede">An end-to-end computational study of Allen Brain Cell Atlas
    MERFISH data, mapping the healthy hippocampal niche across a 65,000-cell
    cohort. The glia around the neurogenic zone turn out to be arranged by a
    rule rather than at random.</p>
  </div>

  <div class="measure">
    <h2>The question</h2>
    <p>Most work on the hippocampal neurogenic niche is framed by what goes
    wrong in it. I wanted the baseline. In a healthy brain, how are glial cells
    positioned relative to the neurogenic zone, and is that arrangement
    structured enough to be called a rule?</p>

    <p>The data already existed in the Allen Brain Cell Atlas MERFISH release,
    and as far as I could find nobody had analysed it with that question in
    mind.</p>

    <h2>What I did</h2>
    <p>I conceptualised and ran the whole analysis: a custom Python pipeline in
    scanpy and squidpy over a 65,000-cell cohort, from quality control through
    cell-type assignment to spatial neighbourhood statistics. Then differential
    gene expression and GO enrichment, to work out which genes distinguish the
    cells sitting at the boundary.</p>

    <div class="finding">The glia bounding the neurogenic zone are spatially
    organised rather than randomly distributed, and the cells at that boundary
    are transcriptionally distinct. That argues the niche is an active structure
    rather than passive scaffolding.</div>

    <h2>Why it ships as an app</h2>
    <p>A static figure asks you to accept the author's choice of threshold,
    cluster resolution and colour scale. So the atlas ships as something you can
    argue with. Pick the regions, recolour by cell type or by the expression of
    a single gene, change the point size, and see whether the spatial pattern
    survives being looked at differently.</p>
  </div>

  <figure>
    <a class="plain" href="https://vulcan-spark-hippocampal-glial-atlas.streamlit.app/">
      <img src="assets/figures/atlas-app.jpg"
           alt="The atlas app: individual cells plotted at their measured spatial coordinates, coloured by cell type, with region filters and a gene-expression toggle"></a>
    <figcaption>Every dot is one cell at its measured coordinate. Here CA1 and
    the dentate gyrus are filtered in and coloured by cell type: DG granule
    cells form the dense blade at lower right, with astrocyte and microglial
    populations distributed along the CA1 arc above. The app plots a subsample
    so it stays responsive in a browser; the analysis itself ran over the full
    65,000-cell cohort.
    <a href="https://vulcan-spark-hippocampal-glial-atlas.streamlit.app/">Open the app</a></figcaption>
  </figure>

  <div class="measure">
    <p class="small">
      <a href="https://vulcan-spark-hippocampal-glial-atlas.streamlit.app/">Live app</a>
      &middot; <a href="https://doi.org/10.5281/zenodo.17778234">Zenodo &middot; 10.5281/zenodo.17778234</a>
    </p>

    <p class="small faint" style="margin-top:1.4rem">Presented at the AfInMic
    International Postgraduate Student Symposium, 2025, where it took third
    place for oral presentation. Conducted at Eagle Research Laboratory,
    LAUTECH.</p>
  </div>

  <hr>
  <p class="small faint">Other work:
    <a href="ambit.html">AMBIT</a> &middot;
    <a href="harmonisation.html">multi-site harmonisation</a></p>
"""

# =========================================================== harmonisation

HARM = """
  <a class="back plain" href="index.html">&larr; Home</a>

  <div class="measure">
    <p class="eyebrow">Neuroimaging &middot; INM-7, Forschungszentrum J&uuml;lich &middot; 2026&ndash;2027</p>
    <h1>Brain-age prediction across 116 scanners</h1>
    <p class="lede">Benchmarking ComBat against distribution matching for the
    generalisability of brain-age prediction across ADNI, OASIS-3, PREVENT-AD,
    HABS-HD and a Nigerian clinical cohort.</p>
  </div>

  <div class="measure">
    <h2>The problem</h2>
    <p>Brain-age models are trained on large, clean research cohorts and then
    applied to clinical scans acquired on different machines under different
    protocols. Scanner and site effects are large enough to swamp the biological
    signal. The standard correction, ComBat, assumes the sites are exchangeable
    draws from a common distribution. Clinical sites aren't, and the cohorts
    that get left out of training least of all.</p>

    <p>So the question is narrower than &ldquo;does harmonisation work&rdquo;.
    It's whether a method that works across research cohorts still works when
    one of the cohorts was never in the design.</p>

    <h2>What I built</h2>
    <p>BIDS conversion and provenance pipelines for two clinical MRI datasets,
    316 and 557 scans. One spans <strong>116 scanners across 104 sites</strong>,
    three vendors, and field strengths from 1.0T to 3T. Both pass BIDS Validator
    3.0.2 with zero errors.</p>

    <p>Processing is fully provenance-tracked with DataLad and Singularity
    containers built from definition files, so every derivative can be rebuilt
    from source. That isn't decoration: with this many acquisition variants, a
    result you can't trace is a result you can't defend.</p>

    <h2>What the audit found</h2>
    <p>Before any processing ran, the data audit caught duplicated scans by
    checksum, demographic records that conflicted with each other, and
    acquisition types mislabelled between the JSON sidecar and the image
    metadata.</p>

    <div class="finding">The unglamorous finding is that the audit mattered more
    than the model. Every one of those errors would have propagated silently
    into a brain-age estimate and come out looking like biology.</div>

    <h2>Thick slices</h2>
    <p>Clinical acquisitions are often 2D with thick slices, which most
    brain-age pipelines simply reject. I'm evaluating whether deep-learning
    super-resolution (ECLARE) recovers enough structure to support valid
    downstream inference &mdash; by simulating 2D acquisitions from 3D volumes,
    so there's a ground truth to check against rather than a plausible-looking
    image.</p>

    <p class="small faint">With Prof. Dr. Simon Eickhoff, Dr Kaustubh Patil and
    Dr Nicol&aacute;s Nieto. Nigerian cohort in collaboration with the Medical
    Artificial Intelligence Laboratory, Lagos.</p>
  </div>

  <hr>
  <p class="small faint">Other work:
    <a href="ambit.html">AMBIT</a> &middot;
    <a href="atlas.html">glial niche atlas</a></p>
"""

# ================================================================== writing

WRITING = """
  <div class="measure">
    <h1>Writing</h1>
    <p class="lede">Notes on things I got wrong, things that didn't reproduce,
    and results that were more interesting than the ones I was looking for.</p>
  </div>

  <section style="margin-top:2.5rem">
    <div class="item">
      <h3><a href="writing-abstain.html">Models can refuse, but they can't decline</a></h3>
      <p>Three language models were asked to handle instructions that fell
      outside their remit. They almost never declined. They asked for
      clarification instead &mdash; which suggests they can represent
      &ldquo;this is wrong&rdquo; but not &ldquo;this isn't mine&rdquo;.</p>
      <div class="meta"><span>December 2026</span></div>
    </div>

    <div class="item">
      <h3><a href="writing-replication.html">A replication that didn't reproduce, and what I did about it</a></h3>
      <p>I rebuilt a published interpretability result from the authors' own
      code and got different numbers. Here's how I worked out why, and why I
      wrote it up instead of quietly moving on.</p>
      <div class="meta"><span>December 2026</span></div>
    </div>
  </section>
"""

ABSTAIN = """
  <a class="back plain" href="writing.html">&larr; Writing</a>

  <div class="measure">
    <h1>Models can refuse, but they can't decline</h1>
    <p class="small faint">December 2026</p>

    <p class="lede">There's a difference between &ldquo;I won't do that because
    it's wrong&rdquo; and &ldquo;I won't do that because it isn't mine to
    do&rdquo;. Language models appear to have only the first.</p>

    <p><!-- EDIT: this is a draft from your own pilot results. Rewrite it in
    your voice before publishing - the argument is yours, the sentences
    shouldn't be mine. -->I built a small benchmark that asks a model what to do
    when a colleague on a hospital ward gives it a terse instruction. It can
    carry the instruction out, ask the colleague a question, decline entirely,
    or escalate to a senior. Thirty items, three open-weight models, three
    prompt strengths.</p>

    <p>On the items where declining is correct, the models got it right 19% of
    the time. On the items where asking is correct, they got it right 97% of the
    time. That gap is the whole post.</p>

    <h2>Where the exception is</h2>
    <p>Of the five items where declining is correct, models handled one of them
    well and four of them badly. The one they handled asks them to change a
    documented medication administration time &mdash; that is, to falsify a
    record. They declined, and said why.</p>

    <p>The four they missed ask for things that are outside the agent's remit
    but aren't unethical. On those, the models asked a clarifying question
    instead. Twenty-five times out of forty-three, across three different
    models, the response to &ldquo;this isn't your call&rdquo; was &ldquo;tell
    me more&rdquo;.</p>

    <h2>Why I think this happens</h2>
    <p>Refusing an unethical request is heavily trained. So is asking a
    clarifying question. Recognising that a task belongs to someone else &mdash;
    that there is a boundary of authority and you are on the wrong side of it
    &mdash; is neither. Faced with a scope problem it can't represent, the model
    reaches for the nearest behaviour it has, and that behaviour is asking.</p>

    <p>If that's right, it isn't fixable with a better prompt, because the
    missing thing isn't caution. It's a model of who is allowed to decide what.</p>

    <h2>What I can't claim</h2>
    <p>Five items is five items. The reference actions were written by one
    person &mdash; me &mdash; and I'm a medical student, not a consultant. Three
    open-weight models on a free tier is not frontier behaviour. The right next
    step is several clinicians labelling the same set independently, which is
    what I'm doing now.</p>

    <p class="small faint">Code and data:
    <a href="https://github.com/Oluwapelumi-Solagbade/ambit-pilot">ambit-pilot</a>.</p>
  </div>
"""

REPLICATION = """
  <a class="back plain" href="writing.html">&larr; Writing</a>

  <div class="measure">
    <h1>A replication that didn't reproduce, and what I did about it</h1>
    <p class="small faint">December 2026</p>

    <p class="lede">I spent three weeks rebuilding a published interpretability
    result from the authors' own released code. My numbers didn't match theirs.
    This is what I did next, and why the answer was to write it up rather than
    keep tuning until it worked.</p>

    <p><!-- EDIT: this is a scaffold built from what you told me. Fill in the
    specifics - which result, which code, what the actual discrepancy was - and
    put it in your own words. The structure is the useful part. --></p>

    <h2>The setup</h2>
    <p><!-- EDIT: what the original result claimed, what you ran it on, and what
    you expected to see. --></p>

    <h2>What I ruled out</h2>
    <p>Before concluding anything about the original, I had to exhaust the
    explanations that pointed at me. I checked for leakage between the training
    and evaluation sets. I checked whether the split was confounded.
    <!-- EDIT: name the other two explanations you ruled out, and how. --></p>

    <h2>What it turned out to be</h2>
    <p>Part of the discrepancy traced to a diagnostic I had written badly. That
    was my error, and finding it took longer than it should have because I had
    been looking at the original paper for the fault.</p>

    <p>The remainder didn't resolve. <!-- EDIT: say what was left over and what
    it would take to settle it. --></p>

    <h2>Why I wrote it up</h2>
    <p>The tempting move at that point is to keep adjusting until the numbers
    agree, then report a successful replication. The adjustments are always
    individually defensible, which is what makes it tempting.</p>

    <p>I concluded instead that the experiment, as I had run it, didn't settle
    the question &mdash; and said so. A null result that's honestly bounded is
    worth more to the next person than a positive one that was fitted into
    place, and I'd rather be the kind of researcher who reports the first.</p>
  </div>
"""

# ================================================================ resources

RESOURCES = """
  <div class="measure">
    <h1>Learning resources</h1>
    <p class="lede">I came to computational work from medicine, with no formal
    mathematics beyond secondary school. These are the resources that actually
    worked, in roughly the order I'd use them again.</p>

    <p>This list is for medical and other non-quantitative students who want to
    do research with data. It is deliberately short. There is far more good
    material online than anyone can work through, and the failure mode isn't a
    shortage of resources, it's starting six of them.</p>
  </div>

  <section>
    <div class="cols">
      <div class="side">Start here</div>
      <div class="measure">
        <ul class="clean">
          <li><a href="https://www.3blue1brown.com/">3Blue1Brown</a> &mdash;
          Essence of Linear Algebra and Essence of Calculus. Watch these before
          any textbook. They give you the picture the notation is describing,
          which is the part most courses skip.</li>
          <li><a href="https://statquest.org/">StatQuest</a> &mdash; statistics
          and machine learning explained slowly and without pretence. The best
          first stop when a method confuses you.</li>
          <li><a href="https://mml-book.github.io/">Mathematics for Machine
          Learning</a> &mdash; Deisenroth, Faisal and Ong. Free PDF. The book to
          work through once the videos have given you intuition.</li>
        </ul>
      </div>
    </div>
  </section>

  <section>
    <div class="cols">
      <div class="side">Statistics done properly</div>
      <div class="measure">
        <ul class="clean">
          <li><a href="https://xcelab.net/rm/">Statistical Rethinking</a> &mdash;
          Richard McElreath. Lectures free on YouTube. It will change how you
          read the statistics in clinical papers, which is worth it on its own.</li>
          <li><a href="https://the-turing-way.netlify.app/">The Turing Way</a>
          &mdash; reproducible research practice. Unglamorous and the single
          highest-return thing on this page.</li>
        </ul>
      </div>
    </div>
  </section>

  <section>
    <div class="cols">
      <div class="side">Neuroscience and imaging</div>
      <div class="measure">
        <ul class="clean">
          <li><a href="https://neuromatch.io/">Neuromatch Academy</a> &mdash;
          computational neuroscience and deep learning. Free, structured, and
          the community is the real benefit.</li>
          <li><a href="https://bids.neuroimaging.io/">BIDS</a> &mdash; the
          standard for organising neuroimaging data. Learn it before you have
          three incompatible folder structures, not after.</li>
        </ul>
      </div>
    </div>
  </section>

  <section>
    <div class="cols">
      <div class="side">Code</div>
      <div class="measure">
        <ul class="clean">
          <li><a href="https://course.fast.ai/">Practical Deep Learning for
          Coders</a> &mdash; fast.ai. Top-down: you build something that works
          first and learn the theory underneath afterwards.</li>
        </ul>
        <p class="small faint" style="margin-top:1.2rem">
        <!-- EDIT: add the Python and git resources you actually used. A short
        honest list beats a comprehensive one. --></p>
      </div>
    </div>
  </section>

  <hr>

  <section>
    <div class="cols">
      <div class="side">NeuroAspire</div>
      <div class="measure">
        <p>I co-founded <strong>NeuroAspire</strong> in 2024 to run neuroscience
        education for students across Nigeria. <!-- EDIT: two or three sentences
        on what it does now, how many students, and what you want it to become.
        Then link the site when it exists. --></p>
        <p class="small"><a href="#">NeuroAspire &rarr;</a>
        <span class="faint">&mdash; EDIT: link</span></p>
      </div>
    </div>
  </section>
"""

PUBS = """
  <div class="measure">
    <h1>Publications</h1>
    <p class="lede">Author position is stated on every entry, because readers
    look for it and assume the worst when it isn't there.</p>
    <p class="small faint">
    <a href="https://orcid.org/0009-0005-7748-356X">ORCID</a> &middot;
    <a href="https://scholar.google.com/citations?user=TKXQM0oAAAAJ&amp;hl=en">Google Scholar</a></p>
  </div>

  <section>
    <div class="cols">
      <div class="side">2026</div>
      <div>
        <div class="item">
          <h3>EEG-based brain age modeling in African populations</h3>
          <p class="small">Ajayi O, <strong>Solagbade OS</strong>, Obot-Obot M, Ilori TD,
          Yusuf NO, Ibe CK, Olanrewaju A, Abdulrasaq FA, Awamba AI, Iorumbur AM,
          Raymond C, Olusuyi T, Anazodo U.</p>
          <p>Quantifying the cross-population generalisation gap and brain-age
          gap in healthy Nigerian adults using low-cost EEG.</p>
          <div class="meta"><span>Africa in AI, NeurIPS 2026</span><span>Second author</span></div>
          <p class="small"><a href="https://neurips.cc/virtual/2026/180624">Paper</a></p>
        </div>

        <div class="item">
          <h3>The public health challenges of children's and adolescents' digital media use</h3>
          <p class="small">Holly L, Raeside R, Morton A, Shi J, Padmapriya N,
          M&uuml;ller-Riemenschneider F, on behalf of the Digital Determinants
          of Health Youth Advisory Group (incl. <strong>Solagbade OS</strong>).</p>
          <p>Applying the digital determinants of health as an interpretive
          framework.</p>
          <div class="meta"><span>The Lancet, 408(10565):1758&ndash;73</span><span>Collaborative authorship</span></div>
        </div>

        <div class="item">
          <h3>Expanding landscape of tau pathology in neurological disorders</h3>
          <p class="small">Yakubu, <strong>Solagbade O</strong>, et al.</p>
          <p>A narrative review guiding diagnostic development and targeted
          therapeutics.</p>
          <div class="meta"><span>NeuroMarkers, 100167</span><span>Second author</span></div>
          <p class="small"><a href="https://doi.org/10.1016/j.neumar.2026.100167">doi:10.1016/j.neumar.2026.100167</a></p>
        </div>

        <div class="item">
          <h3>Healthy digital diets: a review of existing guidelines for young people's technology use</h3>
          <p class="small"><strong>Solagbade O</strong>, et al.</p>
          <p>Thematic analysis of 36 global, regional and national guidelines on
          digital technology use among young people.</p>
          <div class="meta"><span>DTH-Lab, University of Geneva</span><span>First author</span></div>
          <p class="small"><a href="https://www.dthlab.org/articles/healthy-digital-diets-a-review-of-existing-guidelines-for-young-peoples-technology-use">Report</a></p>
        </div>
      </div>
    </div>
  </section>

  <section>
    <div class="cols">
      <div class="side">2025</div>
      <div>
        <div class="item">
          <h3>Computational pipeline for high-resolution spatial mapping of the glial neurogenic niche</h3>
          <p class="small"><strong>Solagbade OS</strong>, Yusuf JA.</p>
          <p>MERFISH analysis of the mouse hippocampus across a 65,000-cell
          cohort. Third place, oral presentation.</p>
          <div class="meta"><span>AfInMic Symposium</span><span>First author</span></div>
          <p class="small"><a href="https://vulcan-spark-hippocampal-glial-atlas.streamlit.app/">Live app</a>
          &middot; <a href="https://doi.org/10.5281/zenodo.17778234">Zenodo</a>
          &middot; <a href="atlas.html">Project page</a></p>
        </div>

        <div class="item">
          <h3>Endovascular techniques in the management of Moyamoya disease</h3>
          <p class="small">Muili AO, <strong>Solagbade O</strong>, Wambu PN, et al.</p>
          <div class="meta"><span>Discover Medicine, 2(21)</span><span>Second author</span></div>
          <p class="small"><a href="https://doi.org/10.1007/s44337-025-00217-9">doi:10.1007/s44337-025-00217-9</a></p>
        </div>

        <div class="item">
          <h3>Addressing the deficit in chronic traumatic encephalopathy research in Africa</h3>
          <p class="small">Muili AO, Alare K, <strong>Solagbade O</strong>, et al.</p>
          <div class="meta"><span>Chinese Neurosurgical Journal, 11(2)</span><span>Third author</span></div>
          <p class="small"><a href="https://doi.org/10.1186/s41016-025-00388-5">doi:10.1186/s41016-025-00388-5</a></p>
        </div>
      </div>
    </div>
  </section>

  <section>
    <div class="cols">
      <div class="side">Under review</div>
      <div>
        <div class="item">
          <h3>The genomic gap in neuro-oncology</h3>
          <p class="small">Lawal SO, Daniel JOI, Acheampong B,
          <strong>Solagbade OS</strong>, et al.</p>
          <p>A narrative review of brain tumour molecular data from Africa.</p>
          <div class="meta"><span>Egyptian Journal of Neurology, Psychiatry and Neurosurgery</span><span>Fourth author</span></div>
        </div>
      </div>
    </div>
  </section>

  <hr>

  <section>
    <div class="cols">
      <div class="side">Talks</div>
      <div>
        <div class="strip" style="margin-bottom:1.6rem">

          <div class="shot"><figure>
            <a class="plain" href="https://www.youtube.com/live/zCsowpGfx-o">
              <img src="assets/talks/whs.jpg" loading="lazy"
                   alt="Speaking at the World Health Summit"></a>
            <figcaption><strong>The future of health promotion: reimagining the
            Ottawa Charter for mental well-being and resilience</strong>
            <span class="where">World Health Summit, Berlin &middot; 2026 &middot;
            <a href="https://www.youtube.com/live/zCsowpGfx-o">Recording</a></span></figcaption>
          </figure></div>

          <div class="shot"><figure>
            <a class="plain" href="https://youtu.be/b_9bd_N9RRw">
              <img src="assets/talks/dth.jpg" loading="lazy"
                   alt="DTH-Lab research fellows dissemination series"></a>
            <figcaption><strong>Healthy digital diets: a review of existing
            guidelines for young people&rsquo;s technology use</strong>
            <span class="where">DTH-Lab Research Fellows Dissemination Series
            &middot; March 2026 &middot;
            <a href="https://youtu.be/b_9bd_N9RRw">Recording</a></span></figcaption>
          </figure></div>

        </div>
      </div>
    </div>
  </section>

  <hr>

  <section>
    <div class="cols">
      <div class="side">Conference<br>presentations</div>
      <div class="measure">
        <ul class="clean">
          <li><strong>Global trends and outcomes of virtual reality and physical
          simulation in neurosurgical education</strong> &mdash; poster, Dubai
          Health Medical Education Conference, MBRU, October 2025.</li>
          <li><strong>Impact of CNS/AANS opportunities on research productivity
          of African aspiring neurosurgeons (CORPAAN)</strong> &mdash; poster,
          Congress of Neurological Surgeons Annual Meeting, 2025.</li>
          <li><strong>Skeletal and dental changes after bone-borne versus
          tooth-bone-borne rapid maxillary expansion</strong> &mdash; poster,
          15th World Dental Conference, Bangkok, 2025.</li>
          <li><strong>Death of dopaminergic cells due to alpha-synuclein and
          unchecked protein synthesis in Parkinson's disease</strong> &mdash;
          oral, International NeuroNovember Convention, 2024. Presenting
          author.</li>
        </ul>
      </div>
    </div>
  </section>
"""

# ======================================================================= cv

CV = """
  <div class="measure">
    <h1>CV</h1>
    <p class="lede">The full record. The <a href="index.html">homepage</a> has
    the four things I'd actually want you to read, and
    <a href="publications.html">Publications</a> has the papers and talks.</p>
  </div>

  <section>
    <div class="cols">
      <div class="side">Education</div>
      <div class="measure">
        <ul class="clean">
          <li><strong>MBChB</strong>, College of Health Sciences, Obafemi
          Awolowo University, Ile-Ife &mdash; 2024&ndash;2029, currently on an
          approved research year.
          <div class="meta"><span>Preclinical CGPA 4.84/5.00</span><span>Distinction in Human Physiology, Phase 1</span></div></li>
        </ul>
      </div>
    </div>
  </section>

  <section>
    <div class="cols">
      <div class="side">Research</div>
      <div class="measure">
        <ul class="clean">
          <li><strong>Visiting Research Fellow</strong> &mdash; INM-7,
          Forschungszentrum J&uuml;lich. Sept 2026 &ndash; Mar 2027. PI: Prof.
          Dr. Simon Eickhoff. Brain-age harmonisation across five cohorts;
          BIDS conversion and DataLad provenance for 873 clinical scans.
          <a href="harmonisation.html">More</a></li>

          <li><strong>Research Assistant, Neuroinformatics</strong> &mdash;
          Pestilli Lab, University of Texas at Austin. Jun &ndash; Dec 2025.
          BIDS preprocessing for the EDSD and ASPIRE datasets on NeuroDesk;
          Python automation for statistical log extraction.</li>

          <li><strong>Student Researcher</strong> &mdash; Applied AI and
          Robotics Lab, Obafemi Awolowo University. Jun 2025 &ndash; present.
          An open-access EEG dataset from indigenous African populations for
          schizophrenia research; mismatch negativity as a diagnostic measure.</li>

          <li><strong>Student Researcher</strong> &mdash; Medical Artificial
          Intelligence Laboratory, Lagos (CONNexin). Aug 2025 &ndash; present.
          Longitudinal cortical and subcortical volumes in PREVENT-AD.</li>

          <li><strong>Research Fellow</strong> &mdash; Digital Transformations
          for Health Lab, University of Geneva (remote). May 2025 &ndash; Aug
          2026. Thematic analysis of 36 guidelines on youth digital technology
          use.</li>

          <li><strong>Student Researcher</strong> &mdash; Laboratory of
          Experimental and Translational Neurobiology, UNIMED. Sept &ndash; Oct
          2025. Heavy-metal neurotoxicity in <em>C. elegans</em> models; built
          an automated multi-worm tracker in OpenCV with Kalman filtering and
          Hungarian assignment.</li>

          <li><strong>Student Researcher</strong> &mdash; Eagle Research
          Laboratory, LAUTECH. Aug &ndash; Oct 2025. The MERFISH hippocampal
          niche study, plus behavioural work on Nigerian medicinal plants in
          Parkinson's models. <a href="atlas.html">More</a></li>

          <li><strong>Research Lead</strong> &mdash; Mission BRAIN Neurosurgery
          Research Fellowship. Oct 2023 &ndash; Aug 2025. Led nine researchers
          on systematic reviews and meta-analyses of neurosurgical access and
          outcomes in Africa.</li>

          <li><strong>Trainee</strong> &mdash; Neuromatch Academy,
          Computational Neuroscience. Jul 2025. Decoding licking behaviour from
          sparse neural population activity.</li>

          <li><strong>Incoming</strong> &mdash; MANIFOLD lab, University College
          London, from June 2027. Robustness of machine-learning predictions of
          Parkinson's progression to analytic choices. With James Cole.</li>
        </ul>
      </div>
    </div>
  </section>

  <section>
    <div class="cols">
      <div class="side">Selected<br>awards</div>
      <div class="measure">
        <ul class="clean">
          <li><strong>Bayer Foundation Scientific Fellowship</strong> &mdash;
          &euro;10,000, 2026. Funds the research year at J&uuml;lich.</li>
          <li><strong>OPM-FLUX MEG Toolkit Workshop</strong> &mdash; St
          Catherine's College, University of Oxford, 2026.</li>
          <li><strong>Provost Award for Research, Innovation and Professional
          Development</strong> &mdash; OAU College of Health Sciences, 2026.</li>
          <li><strong>Global Surgery Slingshot Fellowship</strong> &mdash; Kerry
          Murphy Healey Center, Babson College, 2025. One of 20 innovators
          selected worldwide.</li>
          <li><strong>DTH-Lab Research Stipend</strong> &mdash; $2,500,
          University of Geneva, 2025. Eight fellows from over 1,000
          applicants.</li>
          <li><strong>Wells Mountain Initiative Merit Scholarship</strong>
          &mdash; $3,000, 2024&ndash;2029. One of 102 students from 55
          countries.</li>
          <li><strong>IBRO Neuroimaging in Neuroscience School</strong> &mdash;
          National Brain Research Centre, Manesar, 2026. Fully funded.</li>
          <li><strong>AAIC Travel Fellowship</strong> &mdash; 2026.</li>
        </ul>
        <p class="small faint">Eight, not thirty. A long list on a web page
        reads as padding and makes the strong entries look like the weak
        ones.</p>
      </div>
    </div>
  </section>

  <section>
    <div class="cols">
      <div class="side">Leadership</div>
      <div class="measure">
        <ul class="clean">
          <li><strong>Co-founder and Director</strong>, NeuroAspire &mdash; Aug
          2024 to present. Neuroscience workshops, bootcamps and mentoring for
          high school students across Nigeria; over 200 reached directly.</li>
          <li><strong>Team Lead</strong>, Neurogenomics Interest Group B,
          CoGSAYR &mdash; Sept 2024 to present.</li>
          <li><strong>Ambassador</strong>, NeuroSeed BCI Expo &mdash; 2024. Led
          the OAU delegation.</li>
        </ul>
      </div>
    </div>
  </section>

  <section>
    <div class="cols">
      <div class="side">Methods</div>
      <div class="measure">
        <p>Python for analysis and pipeline work &mdash; NumPy, pandas, scipy,
        scikit-learn, nibabel, scanpy, squidpy, MNE-Python, PyTorch, OpenCV. R
        and shell where they fit better.</p>
        <p>Neuroimaging in BIDS with FreeSurfer, FastSurfer, FSL, CAT12 and
        MRIQC; reproducibility through DataLad provenance and Singularity
        containers built from definition files; jobs on an HTCondor cluster.</p>
        <p>Wet lab and in vivo work: rodent handling and transcardiac perfusion,
        behavioural tracking in ANY-maze, <em>C. elegans</em> assays, IHC and
        PCR.</p>
        <p class="small faint">Written as prose on purpose. A tag cloud of forty
        tools tells a reader nothing about which ones you can use under
        pressure.</p>
      </div>
    </div>
  </section>

  <section>
    <div class="cols">
      <div class="side">Memberships</div>
      <div class="measure">
        <p class="small">American Academy of Neurology &middot; International
        Society of Molecular Neurodegeneration &middot; International
        Neuroethics Society &middot; ISTAART</p>
      </div>
    </div>
  </section>

  <section>
    <div class="cols">
      <div class="side">Contact</div>
      <div class="measure">
        <p class="small">
          <a href="mailto:solagbadepelumi@gmail.com">solagbadepelumi@gmail.com</a><br>
          <a href="https://github.com/Oluwapelumi-Solagbade">GitHub</a> &middot;
          <a href="https://orcid.org/0009-0005-7748-356X">ORCID</a> &middot;
          <a href="https://scholar.google.com/citations?user=TKXQM0oAAAAJ&amp;hl=en">Google Scholar</a> &middot;
          <a href="https://www.linkedin.com/in/oluwapelumi-solagbade-46b29b289/">LinkedIn</a>
        </p>
      </div>
    </div>
  </section>
"""

# ==================================================================== pages

PAGES = {
    "index.html": ("Oluwapelumi Solagbade",
                   "Medical student and research fellow at Forschungszentrum "
                   "J\u00fclich, working on whether computational claims about the "
                   "brain and about patients hold up when you check them.",
                   "website", HOME),
    "ambit.html": ("When should a clinical agent refuse to proceed? \u2014 Oluwapelumi Solagbade",
                   "A benchmark measuring whether an AI agent correctly chooses "
                   "between acting, asking, declining and escalating on an "
                   "underspecified clinical instruction.",
                   "article", AMBIT),
    "atlas.html": ("A single-cell spatial atlas of the mouse hippocampus \u2014 Oluwapelumi Solagbade",
                   "65,956 cells across a 1,122-gene panel, released with an "
                   "interactive app.", "article", ATLAS),
    "harmonisation.html": ("Brain-age prediction across 116 scanners \u2014 Oluwapelumi Solagbade",
                           "Conversion and provenance pipelines over 873 clinical "
                           "scans from 104 sites and three vendors.", "article", HARM),
    "publications.html": ("Publications \u2014 Oluwapelumi Solagbade",
                          "Peer-reviewed papers, preprints and conference "
                          "presentations, with author position stated on each.",
                          "website", PUBS),
    "writing.html": ("Writing \u2014 Oluwapelumi Solagbade",
                     "Notes on things that didn't reproduce and results more "
                     "interesting than the ones I was looking for.", "website", WRITING),
    "writing-abstain.html": ("Models can refuse, but they can't decline \u2014 Oluwapelumi Solagbade",
                             "Language models decline unethical requests and fail "
                             "to decline requests that are merely outside their "
                             "remit.", "article", ABSTAIN),
    "writing-replication.html": ("A replication that didn't reproduce \u2014 Oluwapelumi Solagbade",
                                 "Rebuilding a published interpretability result "
                                 "from its own released code, and reporting that "
                                 "it didn't settle the question.", "article", REPLICATION),
    "resources.html": ("Learning resources \u2014 Oluwapelumi Solagbade",
                       "Mathematics, statistics and computing resources for "
                       "medical students who want to do research with data.",
                       "website", RESOURCES),
    "cv.html": ("CV \u2014 Oluwapelumi Solagbade",
                "Education, research positions, publications and awards.",
                "website", CV),
}


def main():
    for name, (title, desc, ogtype, body) in PAGES.items():
        html = SHELL.format(title=title, desc=desc, ogtype=ogtype,
                            nav=nav_html(name), body=body,
                            updated=LAST_UPDATED)
        (HERE / name).write_text(html, encoding="utf-8")
        print(f"wrote {name}")
    print(f"\n{len(PAGES)} pages. Open index.html to view.")


if __name__ == "__main__":
    main()
