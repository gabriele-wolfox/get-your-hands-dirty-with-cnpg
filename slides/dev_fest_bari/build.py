#!/usr/bin/env python3
"""Build the DevFest Bari 2026 deck (GDG / DevFest visual style).

    python3 build.py          # writes deck.html next to this script
    chromium --headless --no-pdf-header-footer \
        --print-to-pdf=dev_fest_bari.pdf deck.html

Content comes from the PGConf.Asia 2026 deck (most recent version of every
slide) plus the PostgreSQL section of the KCD Czech & Slovak workshop intro.
"""
from html import escape
from pathlib import Path

EVENT = "DevFest Bari 2026"
DATE = "12 December 2026"

# Google / GDG palette
BLUE, RED, YELLOW, GREEN = "#4285F4", "#EA4335", "#F9AB00", "#34A853"
PASTEL = {BLUE: "#C3ECF6", RED: "#F8D8D8", YELLOW: "#FFE7A5", GREEN: "#CCF6C5"}
CYCLE = [BLUE, RED, GREEN, YELLOW]

slides: list[str] = []


def gdg_mark(size=64):
    """The GDG brackets: red/blue '<' and green/yellow '>'."""
    w = 6 * size / 64
    s = size
    return f"""<svg class="mark" width="{s*1.9:.0f}" height="{s}" viewBox="0 0 120 64">
  <g stroke-linecap="round" stroke-width="{w*2:.1f}" fill="none">
    <line x1="40" y1="10" x2="12" y2="32" stroke="{RED}"/>
    <line x1="12" y1="32" x2="40" y2="54" stroke="{BLUE}"/>
    <line x1="80" y1="10" x2="108" y2="32" stroke="{GREEN}"/>
    <line x1="108" y1="32" x2="80" y2="54" stroke="{YELLOW}"/>
  </g></svg>"""


def brand():
    return f'<div class="brand">{gdg_mark(26)}<span>GDG Bari</span></div>'


def footer(n):
    return (f'<div class="footer"><span class="dots"><i style="background:{BLUE}"></i>'
            f'<i style="background:{RED}"></i><i style="background:{YELLOW}"></i>'
            f'<i style="background:{GREEN}"></i></span>{EVENT}'
            f'<span class="pn">{n}</span></div>')


def add(body, cls="", color=BLUE):
    n = len(slides) + 1
    slides.append(f'<section class="slide {cls}" style="--accent:{color};--pastel:{PASTEL[color]}">'
                  f'{body}{footer(n)}</section>')


def bullets(items):
    out = []
    for it in items:
        if isinstance(it, tuple):
            head, subs = it
            out.append(f"<li>{head}<ul>" + "".join(f"<li>{s}</li>" for s in subs) + "</ul></li>")
        else:
            out.append(f"<li>{it}</li>")
    return "<ul class='bl'>" + "".join(out) + "</ul>"


def title_bar(t, color):
    return f'<h2><span class="tick" style="background:{color}"></span>{t}</h2>{brand()}'


section_no = 0


def section(title, subtitle):
    global section_no
    section_no += 1
    c = CYCLE[(section_no - 1) % 4]
    add(f"""<div class="sec-shapes">
      <div class="pill p1" style="background:{c}"></div>
      <div class="pill p2" style="border-color:{c}"></div>
      <div class="circle" style="background:{PASTEL[c]}"></div></div>
      <div class="sec-text"><div class="num" style="color:{c}">{section_no:02d}</div>
      <h1>{title}</h1><p>{subtitle}</p></div>{brand()}""", "section", c)


def text(title, items, color=None, note=None):
    c = color or CYCLE[(section_no - 1) % 4]
    add(f"{title_bar(title, c)}<div class='content'>{bullets(items)}</div>"
        + (f"<div class='caption'>{note}</div>" if note else ""), color=c)


def image(title, src, caption=None, side=None, color=None, h=430):
    c = color or CYCLE[(section_no - 1) % 4]
    img = f"<div class='img-card'><img src='assets/{src}' style='max-height:{h}px'></div>"
    if side:
        body = f"<div class='two'>{img}<div class='side'>{side}</div></div>"
    else:
        body = f"<div class='center'>{img}</div>"
    add(f"{title_bar(title, c)}<div class='content'>{body}</div>"
        + (f"<div class='caption'>{caption}</div>" if caption else ""), color=c)


def code(title, src, notes, caption=None, fname=None, color=None, fs=None):
    c = color or CYCLE[(section_no - 1) % 4]
    head = f"<div class='code-head'><i></i><i></i><i></i><span>{fname or ''}</span></div>"
    notes_html = "".join(f"<div class='note'><b>{h}</b><p>{p}</p></div>" for h, p in notes)
    add(f"""{title_bar(title, c)}<div class='content'><div class='two code-two'>
      <div class='code'>{head}<pre{" style='font-size:%dpx'" % fs if fs else ''}>{escape(src.strip())}</pre></div>
      <div class='side'><div class='label' style='color:{c}'>What to notice</div>{notes_html}</div>
      </div></div>""" + (f"<div class='caption'>{caption}</div>" if caption else ""), color=c)


def cards(title, items, color=None, intro=None, cols=None):
    c = color or CYCLE[(section_no - 1) % 4]
    cols = cols or len(items)
    html = ""
    for i, (k, h, p) in enumerate(items):
        cc = CYCLE[i % 4]
        html += (f"<div class='card' style='background:{PASTEL[cc]}'><div class='k' style='color:{cc}'>{k}</div>"
                 f"<h3>{h}</h3><p>{p}</p></div>")
    add(f"{title_bar(title, c)}<div class='content'>"
        + (f"<p class='intro'>{intro}</p>" if intro else "")
        + f"<div class='cards' style='grid-template-columns:repeat({cols},1fr)'>{html}</div></div>", color=c)


# --------------------------------------------------------------------- slides

add(f"""<div class="title-shapes">
  <div class="pill t1" style="background:{BLUE}"></div>
  <div class="pill t2" style="background:{RED}"></div>
  <div class="pill t3" style="background:{YELLOW}"></div>
  <div class="pill t4" style="background:{GREEN}"></div>
  <img class="t-eleph" src="assets/elephant.png"></div>
  <div class="title-text">
    <div class="event">{gdg_mark(44)}<span>DevFest <b>Bari</b> 2026</span></div>
    <h1>Get your hands dirty with<br><span style="color:{BLUE}">CloudNativePG</span></h1>
    <p class="who">Gabriele Quaresima · EDB</p>
    <p class="when">{DATE} · GDG Bari</p>
  </div>""", "title")

add(f"""{title_bar("About the speaker", BLUE)}<div class="content"><div class="speaker">
  <div class="photo" style="border-color:{BLUE}"><img src="assets/speaker.jpg"></div>
  <div><h3 class="sname">Gabriele Quaresima</h3><p class="role">Software Engineer @ EDB</p>
  <ul class="bl">
   <li>&lt;3 OSS</li><li>Coding, CloudNativePG contributor</li>
   <li>♫ Playing sax</li><li>&lt;3 Paola and Maria</li></ul></div></div></div>""")

add(f"""<div class="big-center"><div class="pill-big" style="background:{YELLOW}">Survey</div>
  <p>Who has already used Kubernetes? And PostgreSQL?</p></div>{brand()}""", color=YELLOW)

agenda = ["PostgreSQL", "Kubernetes operators", "CloudNativePG deep dive",
          "Deploy and operate", "What's new", "Community and project", "Hands-on workshop"]
rows = "".join(f"<div class='ag'><span class='agn' style='background:{CYCLE[i%4]}'>{i+1:02d}</span>{a}</div>"
               for i, a in enumerate(agenda))
add(f"{title_bar('Agenda', BLUE)}<div class='content'><div class='agenda'>{rows}</div></div>")

# 01 PostgreSQL (from the KCD intro, refreshed)
section("PostgreSQL", "The world's most advanced open source relational database")
add(f"""{title_bar("PostgreSQL", BLUE)}<div class='content'><div class='two'>
  <div>{bullets([
    "PostgreSQL is an object-relational <b>database</b> management system",
    "The first PostgreSQL release formed version 6.0 in January 1997",
    "Latest major release: <b>PostgreSQL 19</b> (November 2026)",
    "Thanks to the <b>liberal license</b>, anyone can use, modify and distribute it free of charge, for any purpose: private, commercial or academic",
    "Full official documentation: <a>postgresql.org/docs/current</a>"])}</div>
  <div class='side center'><img class='eleph-lg' src='assets/elephant.png'></div></div></div>""")
cards("PostgreSQL: features", [
    ("SQL", "Complex queries", "A large part of the SQL standard"),
    ("FK", "Foreign keys", "Referential integrity built in"),
    ("TRG", "Triggers", "React to data changes"),
    ("VIEW", "Updatable views", "Write through views"),
    ("ACID", "Transactional integrity", "Reliable, consistent writes"),
    ("MVCC", "Multiversion concurrency", "Readers never block writers"),
], intro="It supports a large part of the SQL standard and offers many modern features:", cols=3)
cards("PostgreSQL: extensibility", [
    ("01", "Data types", "Define your own types"),
    ("02", "Functions", "In SQL or many languages"),
    ("03", "Operators", "Custom operators on any type"),
    ("04", "Aggregate functions", "Your own aggregations"),
    ("05", "Index methods", "GIN, GiST, BRIN and more"),
    ("06", "Procedural languages", "PL/pgSQL, PL/Python, …"),
], intro="PostgreSQL can be extended by the user in many ways, for example by adding new:", cols=3)
add(f"""{title_bar("PostgreSQL: love", BLUE)}<div class='content'>
  <p class='lead'>PostgreSQL continues to outclass legacy and specialty databases in the most critical contexts,
  including technical performance, flexibility and applicability across the broadest range of enterprise workloads.</p>
  <p class='lead'><b>Open source</b> is at the heart of this.</p>
  <div class='quote' style='background:{PASTEL[BLUE]}'><b>Developers &lt;3 Postgres</b><br>
  Most popular database in the Stack Overflow Developer Survey 2026, 2025, 2024 and 2023</div></div>""")

# 02 Kubernetes operators
section("Kubernetes operators", "Extending Kubernetes to run Postgres")
text("Kubernetes Operator in a nutshell (1/2)", [
    "Software extensions to Kubernetes",
    "Use of <b>custom resources</b> to manage applications and their components",
    "Operators follow Kubernetes principles, notably the <b>control loop</b>"])
text("Kubernetes Operator in a nutshell (2/2)", [
    "Operators implement and automate common <b>Day-1</b> (installation, configuration, etc.) and <b>Day-2</b> (re-configuration, update, backup, failover, restore, etc.) activities",
    "Via operators, you can stop treating an application as a collection of primitives like Pods, Deployments, Services or ConfigMaps, but instead as a <b>single object</b> that only exposes the knobs that make sense for the application"])
image("Operator workflow", "operator-workflow.jpg", side=f"""<div class='label' style='color:{RED}'>Declare and reconcile</div>
  <p>You modify a Custom Resource</p><p>The operator watches the change events and adjusts the state through the Kubernetes API</p>""", h=360)
levels = [("Level I", "Basic Install", "Automated application provisioning and configuration management"),
          ("Level II", "Seamless Upgrades", "Patch and minor version upgrades supported"),
          ("Level III", "Full Lifecycle", "App lifecycle, storage lifecycle (backup, failure recovery)"),
          ("Level IV", "Deep Insights", "Metrics, alerts, log processing and workload analysis"),
          ("Level V", "Auto Pilot", "Horizontal/vertical scaling, auto config tuning, abnormal detection, scheduling tuning")]
cards("Operator capability levels", levels)
text("Write your own operator", [
    "<b>SDK</b> for the major languages",
    "Custom Kubernetes <b>controllers</b>",
    "Design declarative <b>APIs</b> for operators",
    "Usually interact with and control a custom object (Custom Resource Definitions, <b>CRD</b>)"])
image("Bring Kubernetes to Postgres, bring Postgres to Kubernetes!", "k8s-pg.jpg", h=330)

# 03 CloudNativePG deep dive
section("CloudNativePG deep dive", "The operator, its CRD and the architecture")
add(f"""{title_bar("What is CloudNativePG?", GREEN)}<div class='content'>{bullets([
    "CloudNativePG is a <b>CNCF Incubating</b> project. It is an open source operator designed to manage <b>PostgreSQL</b> workloads on any supported <b>Kubernetes</b> cluster",
    "It defines a new K8s resource called <b>Cluster</b>, representing a PostgreSQL cluster made up of a single primary and an optional number of replicas",
    "Latest release: <b>v1.30.1</b>"])}
  <img class='cnpg-logo' src='assets/cnpg-logo.jpg'></div>""", color=GREEN)
code("The Cluster resource", """
apiVersion: postgresql.cnpg.io/v1
kind: Cluster
metadata:
  name: cluster-example
spec:
  instances: 3
  storage:
    size: 1Gi""", [("Declarative manifest", "One manifest describes the whole HA (High Availability) cluster end-to-end"),
                    ("instances: 3", "Three instances, automatically configured as one primary and two read replicas")],
     caption="Cluster CRD, minimal example", fname="cluster-example.yaml")
image("Suggested architecture", "architecture.jpg",
      caption="One instance per node, ideally per data center, each with its own local PVC", h=360)
text("PVC management", [
    "No StatefulSets",
    "The operator directly manages <b>PersistentVolumeClaims</b>",
    "It creates a PVC for each PostgreSQL instance, with the goal of storing the PGDATA, then mounts it into each pod",
    "<b>CSI</b> for PVCs allows volume snapshot backup and restore, online resize and PVC cloning"])
add(f"""{title_bar("Main features", GREEN)}<div class='content'><div class='two even'>
  <div class='fcol' style='background:{PASTEL[GREEN]}'><h3 style='color:{GREEN}'>High availability</h3>{bullets([
   "Direct integration with the K8s API server for self healing", "High availability capability",
   "Planned switchover", "Scale up/down capabilities",
   "Arbitrary number of instances, rw and ro services", "Declarative PostgreSQL configuration"])}</div>
  <div class='fcol' style='background:{PASTEL[BLUE]}'><h3 style='color:{BLUE}'>Data and extensibility</h3>{bullets([
   "Local PV with PVC templates", "Backup on VolumeSnapshot and object stores", "Major PG upgrade",
   "kubectl plugin for cluster management",
   "Declarative tablespaces, databases, roles, publications and subscriptions",
   "CNPG-I: define your own plugin!"])}</div></div></div>""", color=GREEN)
text("Backup and recovery", [
    "Backup and recovery are performed with <b>Plugin Barman Cloud</b> and the new product <b>Klio</b>",
    "Plugin Barman Cloud: a CNPG-I plugin for backups and WAL archiving to object stores",
    "Klio: the new backup and recovery product",
    "Backup on <b>VolumeSnapshot</b> is also supported"])
text("Deployment across Kubernetes clusters", [
    "Distributed PostgreSQL topology with <b>replica clusters</b> enables multi-cluster deployments in private, public, hybrid and multi-cloud contexts",
    "A replica cluster is a separate <b>Cluster</b> resource that is in continuous recovery, replicating from another source, either via WAL or streaming replication"])
image("Replica clusters", "replica-cluster.jpg",
      caption="Primary PostgreSQL cluster and replica cluster (disaster recovery)", h=360)
text("Connection pooling", [
    "CloudNativePG provides native support for connection pooling with <b>PgBouncer</b>, through the <b>Pooler</b> CRD",
    "A pooler is a deployment of PgBouncer pods that sits between your application and a PostgreSQL service",
    "It creates a separate, scalable, configurable and highly available database access layer"])
image("Connection pooling: Pooler", "pooler.jpg",
      caption="PgBouncer pods between the applications and the PostgreSQL primary service", h=370)

# 04 Deploy and operate
section("Deploy and operate", "Install, monitor and manage")
code("Installation: Helm", """
helm repo add cnpg \\
  https://cloudnative-pg.github.io/charts
helm upgrade --install cnpg \\
  --namespace cnpg-system \\
  --create-namespace cnpg/cloudnative-pg""",
     [("Helm chart", "The quickest way to install the operator"),
      ("OLM", "Also available via the Operator Lifecycle Manager, from OperatorHub.io")],
     caption="Refer to the CloudNativePG documentation for the Helm chart and OLM")
code("Installation: manifest (v1.30.1)", """
REPO=https://raw.githubusercontent.com/cloudnative-pg
URL=$REPO/cloudnative-pg/release-1.30/releases
kubectl apply --server-side -f \\
  $URL/cnpg-1.30.1.yaml""",
     [("Server-side apply", "Required by the size of the CRDs"),
      ("Pin a version", "Pin the release you tested: v1.30.1 is the latest at the time of writing")], fs=17)
text("Operand images", [
    "PostgreSQL operand container images are available for all PGDG supported versions of PostgreSQL, across multiple architectures, from the <b>postgres-containers</b> project's GitHub Container Registry",
    "Daily jobs ensure that CVEs in the entire stack are promptly addressed",
    "The community also provides images for the <b>PostGIS</b> extension",
    "Build your own custom image: <a>cloudnative-pg.io/blog/creating-container-images</a>"])
image("Observability", "grafana.jpg", side=f"""<div class='label' style='color:{YELLOW}'>Prometheus and JSON logs</div>
  <p>CloudNativePG exposes native <b>Prometheus</b> exporters. Some are already defined, but you can extend them and add new ones</p>
  <p>All logs are in stdout and in <b>JSON</b> format</p><p>CNPG plugin <b>status</b> command</p>""", h=320)
image("The kubectl cnpg plugin: v1.30.1", "kubectl-cnpg.jpg",
      caption="kubectl plugin to manage clusters. Real output of kubectl-cnpg 1.30.1, descriptions truncated", h=400)
code("kubectl cnpg: everyday commands", """
kubectl cnpg status \\
  cluster-example
kubectl cnpg promote \\
  cluster-example cluster-example-2
kubectl cnpg backup \\
  cluster-example""",
     [("Day-2 from the CLI", "Promote, backup, restart, hibernate, report…"),
      ("status", "Cluster health at a glance")], caption="The plugin is installed separately")

# 05 What's new
section("What's new", "Recent features worth knowing")
code("Declarative roles", """
apiVersion: postgresql.cnpg.io/v1
kind: DatabaseRole
metadata:
  name: role-dante
spec:
  cluster:
    name: cluster-example
  name: dante
  passwordSecret:
    name: cluster-example-dante""",
     [("DatabaseRole", "The recommended way to manage roles"),
      ("On removal", "retain (default) or delete the role")],
     caption="DatabaseRole resource, namespace-scoped")
code("Major version upgrade", """
spec:
  imageName:
    ghcr.io/cloudnative-pg/postgresql:17
# change the image to a new major
# version and apply""",
     [("In place", "The operator runs pg_upgrade in place"), ("Be careful", "Test on a copy first")],
     caption="Offline in-place upgrade: check the docs for supported versions")
code("Quorum-based failover", """
spec:
  postgresql:
    synchronous:
      method: any
      number: 1
      failoverQuorum: true""",
     [("Safe promotion", "Promote only a replica with all acknowledged commits"),
      ("Avoids data loss", "Even during network partitions")],
     caption="Experimental: check the docs for your version")
cards("Extensibility: operator and operand", [
    ("01", "CNPG-I plugins", "Extends the operator. Define your own plugin, e.g. backup to object stores"),
    ("02", "Image catalogs", "Extends the operand. Manage PostgreSQL images and versions centrally"),
    ("03", "Extensions", "Extends the operand. PostGIS, custom images and extension images"),
])

# 06 Community and project
section("Community and project", "Health, adoption and resources")
image("What I personally love", "kubecon.jpg", side=f"""<div class='label' style='color:{RED}'>The community</div>
  <p>Massive suite of e2e tests running in CI/CD pipelines</p><p>Exhaustive documentation</p>
  <p>CNPG team members</p><p>Community enthusiasm</p>""",
      caption="Some of the maintainers running a demo at the Project Pavilion of KubeCon EU London 2025", h=360)
text("CloudNativePG: the project", [
    "CloudNativePG is used in <b>production</b> by many organizations",
    "CloudNativePG became the standard way to deploy <b>PostgreSQL in Kubernetes</b>",
    "The community is very active in the CNCF Slack channels <b>#cloudnativepg-dev</b> and <b>#cloudnativepg-users</b>",
    "CloudNativePG moved from the CNCF Sandbox to <b>Incubation</b>: <a>cncf.io/blog/2026/11/10/cloudnativepg-becomes-a-cncf-incubating-project</a>"])
image("Project health", "lfx-health.jpg",
      caption="LFX Insights, past 365 days (Nov 2025 to Nov 2026): health breakdown and project maturity", h=360)
text("CloudNativePG: license", [
    "CloudNativePG was originally created by <b>EDB</b>",
    "CloudNativePG is 100% <b>open source</b> and community-driven",
    "All components are available under the <b>Apache 2</b> license on GitHub"])
text("CloudNativePG: adopters", [
    "<b>Google Cloud</b>: <a>cloud.google.com/kubernetes-engine/docs/tutorials/stateful-workloads/cloudnativepg</a>",
    "<b>Microsoft Azure</b>: <a>learn.microsoft.com/en-us/azure/aks/postgresql-ha-overview</a>",
    "<b>IBM</b>",
    "<b>EDB</b>: EDB CloudNativePG Cluster, EDB CloudNativePG Global Cluster, EDB Postgres AI Cloud Service (DBaaS)",
    "Full lists: <a>Adopters</a> and <a>End users</a> pages on cloudnative-pg.io"])
cards("Beyond the operator", [
    ("01", "Helm charts", "Operator and cluster charts"),
    ("02", "CNPG-I", "The plugin interface"),
    ("03", "Grafana dashboards", "Ready-made monitoring"),
    ("04", "Plugin Barman Cloud", "Backup to object stores"),
    ("05", "Klio", "Backup and recovery"),
], intro="The CloudNativePG project contains plenty of interesting repositories:")
add(f"""<div class="big-center"><div class="label" style="color:{GREEN}">Key takeaway</div>
  <h1 class="takeaway">Declarative, open source Postgres<br>with its full lifecycle automated</h1></div>{brand()}""", color=GREEN)
text("CloudNativePG: useful links", [
    "Website: <a>cloudnative-pg.io</a>",
    "On LinkedIn, GitHub, <a>cncf.io/projects</a>, but also on:",
    "Slack: <a>cloud-native.slack.com/archives/C08MAUJ7NPM</a>",
    "Twitter: <a>twitter.com/CloudNativePg</a>",
    "Mastodon: <a>mastodon.social/@CloudNativePG</a>",
    "Bluesky: <a>bsky.app/profile/cloudnativepg.bsky.social</a>"])
image("CloudNativePG: resources", "dok.jpg", side=bullets([
    "CloudNativePG website and GitHub project",
    "CloudNativePG Recipes on Gabriele Bartolini's blog",
    "Maintainers and contributors are active in the <b>Data on Kubernetes</b> community",
    "CNCF blog: “Cloud Neutral Postgres Databases with Kubernetes and CloudNativePG”",
    "Whitepaper: “EDB Postgres AI on OpenShift cluster using CSI driver for Dell PowerFlex”"]), h=360)

# 07 Workshop
section("Hands-on workshop", "From an empty cluster to failover, backups and more")
slots = [("02", "Deploy and inspect the operator"), ("03", "Apply and inspect the Cluster CRD"),
         ("04", "Work with data"), ("05", "Observability"), ("06", "Resilience"),
         ("07", "Explore the cnpg plugin"), ("08", "Declarative logical replication"),
         ("09", "Declarative extensions"), ("10", "Cleanup")]
srows = "".join(f"<div class='slot' style='background:{PASTEL[CYCLE[i%4]]}'><b style='color:{CYCLE[i%4]}'>{n}</b>{t}</div>"
                for i, (n, t) in enumerate(slots))
add(f"""{title_bar("Workshop slots", YELLOW)}<div class='content'>
  <p class='intro'>Slots 2–4 in order, then 5–9 in any order. Runs on <b>cnpg-playground</b> on your laptop.</p>
  <div class='slots'>{srows}</div></div>""", color=YELLOW)
add(f"""<div class="final">
  <div><h1>Let's start the workshop!</h1>
  <p class="repo">github.com/gabriele-wolfox/<br>get-your-hands-dirty-with-cnpg</p>
  <div class="label" style="color:{BLUE}">Get in touch</div>
  <ul class="bl"><li>#cloudnativepg-dev on CNCF Slack</li><li>LinkedIn</li>
  <li>gabriele.quaresima@enterprisedb.com</li></ul></div>
  <div class="qr" style="border-color:{YELLOW}"><img src="assets/qr-workshop.jpg"></div>
  </div>{brand()}""", color=YELLOW)
add(f"""<div class="big-center">{gdg_mark(80)}<h1 class="thanks">Grazie!</h1>
  <p>Questions and discussion</p><p class="small">cloudnative-pg.io · {EVENT}</p></div>""", color=BLUE)

# ---------------------------------------------------------------------- style
CSS = f"""
@page {{ size: 1280px 720px; margin: 0 }}
* {{ box-sizing: border-box; margin: 0; padding: 0 }}
html, body {{ background: #fff }}
body {{ font-family: 'Google Sans', 'Open Sans', sans-serif; color: #1E1E1E }}
.slide {{ width: 1280px; height: 720px; position: relative; overflow: hidden; page-break-after: always;
  background: #fff; padding: 56px 72px 70px }}
h2 {{ font-size: 40px; font-weight: 700; display: flex; align-items: center; gap: 18px; max-width: 1000px; line-height: 1.15 }}
.tick {{ width: 14px; height: 44px; border-radius: 7px; flex: none }}
.brand {{ position: absolute; top: 46px; right: 64px; display: flex; align-items: center; gap: 10px;
  font-size: 18px; font-weight: 500; color: #5f6368 }}
.footer {{ position: absolute; left: 72px; right: 64px; bottom: 26px; display: flex; align-items: center;
  gap: 12px; font-size: 15px; color: #5f6368; border-top: 2px solid #1E1E1E; padding-top: 12px }}
.footer .dots i {{ display: inline-block; width: 10px; height: 10px; border-radius: 50%; margin-right: 5px }}
.footer .pn {{ margin-left: auto; font-weight: 700; color: #1E1E1E }}
.content {{ margin-top: 40px; height: 520px }}
.bl {{ list-style: none; font-size: 26px; line-height: 1.38 }}
.bl > li {{ position: relative; padding-left: 34px; margin-bottom: 18px }}
.bl > li::before {{ content: ''; position: absolute; left: 0; top: 11px; width: 14px; height: 14px;
  border-radius: 50%; background: var(--accent) }}
.bl ul {{ list-style: none; font-size: 22px; margin-top: 6px }}
.bl ul li::before {{ content: '— '; color: var(--accent) }}
a {{ color: {BLUE}; text-decoration: underline; text-underline-offset: 3px; font-weight: 500 }}
.caption {{ position: absolute; left: 72px; bottom: 74px; font-size: 16px; color: #5f6368 }}
.center {{ display: flex; align-items: center; justify-content: center; height: 100% }}
.two {{ display: grid; grid-template-columns: 1.45fr 1fr; gap: 48px; align-items: center; height: 100% }}
.two.even {{ grid-template-columns: 1fr 1fr; align-items: stretch; height: auto }}
.side {{ font-size: 24px; line-height: 1.35 }} .side p {{ margin-bottom: 16px }}
.side .bl {{ font-size: 21px }} .side .bl > li {{ margin-bottom: 12px }}
.img-card {{ border: 2px solid #1E1E1E; border-radius: 24px; padding: 18px; background: #fff;
  box-shadow: 8px 8px 0 var(--pastel); display: flex; justify-content: center }}
.img-card img {{ max-width: 100%; display: block; border-radius: 10px }}
.label {{ font-size: 18px; font-weight: 700; text-transform: uppercase; letter-spacing: .08em; margin-bottom: 14px }}
.code {{ background: #1E1E1E; border-radius: 22px; overflow: hidden; box-shadow: 8px 8px 0 var(--pastel); align-self: center }}
.code-head {{ display: flex; gap: 8px; padding: 14px 18px; background: #2d2d2d; align-items: center }}
.code-head i {{ width: 12px; height: 12px; border-radius: 50% }}
.code-head i:nth-child(1) {{ background: {RED} }} .code-head i:nth-child(2) {{ background: {YELLOW} }}
.code-head i:nth-child(3) {{ background: {GREEN} }}
.code-head span {{ color: #bdc1c6; font: 15px 'Google Sans Code', monospace; margin-left: 10px }}
pre {{ font: 22px/1.5 'Google Sans Code', 'DejaVu Sans Mono', monospace; color: #E8EAED; padding: 22px 28px 28px; white-space: pre }}
.code-two {{ grid-template-columns: 1.35fr 1fr }}
.note {{ border: 2px solid #1E1E1E; border-radius: 18px; padding: 16px 20px; margin-bottom: 18px; background: var(--pastel) }}
.note b {{ font-size: 21px; display: block; margin-bottom: 4px }} .note p {{ font-size: 19px; margin: 0 }}
.cards {{ display: grid; gap: 22px; margin-top: 10px }}
.card {{ border: 2px solid #1E1E1E; border-radius: 22px; padding: 22px 22px; min-height: 150px }}
.card .k {{ font-weight: 700; font-size: 18px; letter-spacing: .06em; margin-bottom: 10px; text-transform: uppercase }}
.card h3 {{ font-size: 24px; margin-bottom: 8px }} .card p {{ font-size: 18px; line-height: 1.35; color: #3c4043 }}
.intro {{ font-size: 24px; margin-bottom: 22px }}
.lead {{ font-size: 26px; line-height: 1.4; margin-bottom: 22px; max-width: 1050px }}
.quote {{ border: 2px solid #1E1E1E; border-radius: 26px; padding: 26px 32px; font-size: 26px; line-height: 1.4; display: inline-block }}
.fcol {{ border: 2px solid #1E1E1E; border-radius: 24px; padding: 24px 28px }}
.fcol h3 {{ font-size: 26px; margin-bottom: 16px }} .fcol .bl {{ font-size: 20px }} .fcol .bl > li {{ margin-bottom: 9px }}
.fcol .bl > li::before {{ top: 8px; width: 11px; height: 11px }}
.cnpg-logo {{ position: absolute; right: 72px; bottom: 100px; height: 80px }}
.eleph-lg {{ width: 260px }}
/* agenda */
.agenda {{ display: grid; grid-template-columns: 1fr 1fr; gap: 18px 48px; margin-top: 16px }}
.ag {{ display: flex; align-items: center; gap: 20px; font-size: 28px; font-weight: 500; border: 2px solid #1E1E1E;
  border-radius: 40px; padding: 10px 26px 10px 10px }}
.agn {{ color: #fff; font-weight: 700; border-radius: 30px; padding: 8px 16px; font-size: 22px }}
/* section */
.slide.section {{ background: var(--pastel) }}
.sec-text {{ position: absolute; left: 96px; top: 190px; max-width: 700px }}
.sec-text .num {{ font-size: 110px; font-weight: 700; line-height: 1 }}
.sec-text h1 {{ font-size: 64px; line-height: 1.1; margin: 14px 0 18px }}
.sec-text p {{ font-size: 28px; color: #3c4043 }}
.slide.section .footer {{ border-color: #1E1E1E }}
.pill {{ position: absolute; border-radius: 999px }}
.sec-shapes .p1 {{ width: 420px; height: 150px; right: -60px; top: 150px; border: 2px solid #1E1E1E }}
.sec-shapes .p2 {{ width: 260px; height: 100px; right: 60px; top: 330px; border: 10px solid; background: #fff }}
.sec-shapes .circle {{ position: absolute; width: 200px; height: 160px; border-radius: 50%; right: 200px; top: 400px;
  border: 2px solid #1E1E1E; filter: brightness(.95) }}
/* title */
.slide.title {{ background: #fff }}
.title-shapes .t1 {{ width: 380px; height: 120px; right: -40px; top: 70px; border: 2px solid #1E1E1E }}
.title-shapes .t2 {{ width: 120px; height: 120px; right: 360px; top: 70px; border: 2px solid #1E1E1E }}
.title-shapes .t3 {{ width: 280px; height: 120px; right: 60px; top: 220px; border: 2px solid #1E1E1E }}
.title-shapes .t4 {{ width: 420px; height: 120px; right: -80px; top: 370px; border: 2px solid #1E1E1E }}
.t-eleph {{ position: absolute; right: 120px; top: 470px; width: 140px }}
.title-text {{ position: absolute; left: 80px; top: 90px; width: 820px }}
.event {{ display: flex; align-items: center; gap: 14px; font-size: 30px; border: 2px solid #1E1E1E;
  border-radius: 40px; padding: 8px 26px 8px 14px; width: fit-content }}
.title-text h1 {{ font-size: 58px; line-height: 1.12; margin: 60px 0 40px }}
.who {{ font-size: 30px; font-weight: 700 }} .when {{ font-size: 24px; color: #5f6368; margin-top: 8px }}
/* speaker */
.speaker {{ display: flex; gap: 64px; align-items: center; margin-top: 20px }}
.photo {{ width: 330px; height: 370px; border-radius: 180px 180px 28px 28px; overflow: hidden; border: 8px solid; flex: none }}
.photo img {{ width: 100%; height: 100%; object-fit: cover }}
.sname {{ font-size: 44px }} .role {{ font-size: 26px; color: {BLUE}; font-weight: 500; margin: 6px 0 30px }}
/* big centered */
.big-center {{ display: flex; flex-direction: column; align-items: center; justify-content: center; height: 590px; text-align: center; gap: 26px }}
.big-center p {{ font-size: 30px; color: #3c4043 }} .big-center .small {{ font-size: 22px; color: #5f6368 }}
.pill-big {{ font-size: 90px; font-weight: 700; padding: 18px 80px; border-radius: 999px; border: 2px solid #1E1E1E }}
.takeaway {{ font-size: 56px; line-height: 1.2 }} .thanks {{ font-size: 110px }}
/* workshop */
.slots {{ display: grid; grid-template-columns: repeat(3, 1fr); gap: 16px }}
.slot {{ border: 2px solid #1E1E1E; border-radius: 20px; padding: 20px 22px; font-size: 22px; font-weight: 500; display: flex; gap: 14px; align-items: center; min-height: 92px }}
.slot b {{ font-size: 28px }}
.final {{ display: grid; grid-template-columns: 1.4fr 1fr; gap: 40px; align-items: center; height: 590px }}
.final h1 {{ font-size: 60px; margin-bottom: 24px }}
.repo {{ font: 500 28px/1.35 'Google Sans Code', monospace; color: {BLUE}; margin-bottom: 30px }}
.final .bl {{ font-size: 24px }} .final .bl > li {{ margin-bottom: 8px }}
.qr {{ border: 10px solid; border-radius: 32px; padding: 18px; background: #fff; justify-self: center }}
.qr img {{ width: 340px; display: block }}
"""

html = f"""<!doctype html><html><head><meta charset="utf-8"><title>{EVENT} · CloudNativePG</title>
<link href="https://fonts.googleapis.com/css2?family=Google+Sans:wght@400;500;700&family=Google+Sans+Code:wght@400;500&display=swap" rel="stylesheet">
<style>{CSS}</style></head><body>{''.join(slides)}</body></html>"""
out = Path(__file__).with_name("deck.html")
out.write_text(html)
print(f"{len(slides)} slides -> {out}")
