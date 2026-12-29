---
title: Legal, licensing, and the regulatory posture nobody publishes for a home project
tldr_what: "The less flattering questions asked of a home-built platform: the EU Cyber Resilience Act, GDPR, app-store rules and licences, graded in public, including where it falls short. Not legal advice."
tldr_why: "Most platform write-ups skip this part. This one says what was seen working, where and when, and what is not there: no way to report a flaw in an app, no promised support period, no terms of service, no privacy policy in force, no OS patching on the cluster."
tldr_use: "A starting list of the regulatory questions any product platform will meet before it ships, and an example of grading yourself against them in public before anyone else asks."
reread: 2026-12-29
body_read: 2026-12-28
summary:
  - "**Where it stands (2026-12-28):** three phone apps with personal data run at home for one user, the owner. Nothing here is ready for anyone else, and no lawyer has read it."
  - "**Deleting an account:** seen working on the home site for Warn, sign-in included, once, with an account that had no data (2026-11-16). Loc8 and Talk delete their own data, but not the sign-in yet."
  - "**Keeping no longer than promised:** Loc8 and Talk delete positions after 7 days, Talk its messages after 30. That is built and tested, and an alert tells when the cleaning stops; there is no record yet of an old row seen gone at home. Loc8's chat has no limit."
  - "**The EU Cyber Resilience Act:** read clause by clause on 2026-12-29, by our own grades: most are met in part, a few not at all. Images are signed and scanned, and unsigned ones are refused. Nothing patches the cluster machines' operating systems by itself."
  - "**Licensing:** MIT for the code and CC BY 4.0 for the writing on this site. The licences of what runs now are listed as their makers state them, not read by us."
---

# CRA, GDPR, app-store rules, and what a licence actually obligates

{% include tldr.html %}

{% include in-short.html %}

{% assign a = site.data.stats.admission %}
![cra](https://img.shields.io/badge/EU%20CRA-mostly%20in%20part%2C%20own%20reading-orange)
![erasure](https://img.shields.io/badge/GDPR%20erasure-Warn%20seen%20live%2C%20Loc8%20and%20Talk%20in%20part-orange)
![privacy](https://img.shields.io/badge/privacy%20policy-draft%20for%20Talk%2C%20none%20in%20force-orange)
![licence](https://img.shields.io/badge/licence-MIT%20code%20%C2%B7%20CC%20BY%204.0%20prose%20(this%20site)-blue)
![signing](https://img.shields.io/badge/unsigned%20image-refused%20at%20home%202026--11--20-2EA44F)

If this had to face a regulator, an app store or a licence audit tomorrow, what would hold up, and what is missing? This page
answers with dates. **It is an engineer's account, not legal advice, and no lawyer has read it.** V1.0 means the old platform,
retired on 2026-11-10.

---

## The EU Cyber Resilience Act: partly there, by accident

The [Cyber Resilience Act](https://digital-strategy.ec.europa.eu/en/policies/cyber-resilience-act) (Regulation (EU) 2024/2847)
sets basic security rules for products with digital elements. Whether it applies to these apps is not decided; the question
waits until one of them goes public. By our own reading it does not today, because nothing here is supplied to anyone. Reporting duties have applied since 2026-09-11 and
the rest applies from 2027-12-11. Nobody built the platform to satisfy it. Some of it is there anyway. The grades are my own.

| Expectation | Grade | What exists, 2026-12-28, first row 2026-12-29 |
|---|---|---|
| **A clause-by-clause reading** | Partial | Written on 2026-12-29 and kept private. Of the 14 product clauses in Annex I we give ourselves one yes and 13 in part; of the 8 on handling flaws, one yes, five in part and two no. The maker's own duties are all still open. Read in a law firm's copy of the text, not at the official source; nobody from outside has checked it |
| **A way to report a weakness** | Partial | A [security policy](https://github.com/schultzzznet/schultzzznet/blob/main/SECURITY.md) with a private route, since 2026-10-09. It covers this site and its scripts, not the private platform. No promised response time |
| **Telling users** | Partial | Numbered notices and known issues in the [Customers' corner](customers.html), since 2026-12-07 |
| **Integrity** | Partial | Our images are signed, and an unsigned one was refused on the home site (2026-11-20, in dry runs). An image signed with a wrong key was refused on a test cluster only. The bundle that Flux applies is signed too, and checked at home since 2026-12-13. Other makers' images come from a closed list, each fixed to one exact build; the signatures of the few that sign are checked, but a bad one is only reported |
| **Secure defaults** | Partial | On {{ site.data.stats.generated_at | date: "%Y-%m-%d" }}: {{ a.tenants_default_deny }} of {{ a.tenant_namespaces }} tenants deny network traffic by default, and {{ a.namespaces_podsecurity_restricted }} namespaces enforce the strictest pod level. Privileged pods are refused outside the system namespaces since 2026-11-21. **Known gap:** a new pod is outside the network rules for its first 1 to 3 seconds (failed test of 2026-11-10, not run again) |
| **A list of what is inside** | Partial | Our images get one (an SBOM) when they are built. It feeds the scan and is attached to the image, signed. Nothing collects the lists or checks the old ones again |
| **Handling vulnerabilities** | Partial | Our images are scanned before they are signed; every running image is scanned daily since 2026-12-15. Patches and rebuilt images merge themselves once all checks are green; the rest waits for a person ([the whole chain](devsecops.html#the-supply-chain-end-to-end-read-2026-12-13)). No tracker, by choice; [decisions in an open format](devsecops.html#a-decision-about-a-flaw-written-once) are planned. The cluster machines' own packages are not scanned |
| **Security updates of the machines** | **Open** | Nothing installs updates or restarts the cluster machines by itself. V1.0 had this; it went with it |
| **An incident practice** | Partial | [One incident](incident.html) and [one near miss](near-miss.html) are written up in full. A severity scale, a register and a drill for reporting a breach in time are not there |

### Ready to sell, without selling

Nothing here is for sale. Since 2026-12-29 the aim is that it could be, at any time. The gaps fall in three groups:

- **We can close them, in small steps:** a way to report a flaw in an app and a policy for what follows, a practised report within 24 and 72 hours, a promise of how long each
  product gets fixes, a licence policy with the notices, taking your data with you, and the drafts of terms and privacy. None is done yet.
- **Only worth it when a sale is real:** a lawyer's read, a company with insurance, a test by an outside party, and a cloud to run in ([SaaS](saas.html)).
- **Another league:** selling a robot that drives and cuts. That needs a machine-safety assessment first, and it is not part of this.

---

## GDPR: three apps with personal data, one user

Warn, Loc8 and Talk run at home for one user, the owner, on two phones. All three hold a sign-in name.
Loc8 and Talk also hold positions and messages, and Warn the places of reports. **None of them is end-to-end encrypted.** For Talk it is planned, and until then the server can read
messages and positions, and so can the person who runs it ([what Talk does today](talk-privacy.html#what-the-first-version-does-today-2026-12-28)).

### Deleting an account

"Seen" means on the home site, with a date. Each app has the button.

| App | What goes | Seen working | Missing |
|---|---|---|---|
| **Warn** | The sign-in, and the name on the reports. The reports stay without it: 24 hours on the map, and in the database with no end yet. The server's log keeps the name for up to 7 days | 2026-11-16: the owner deleted a test account from the app, and it was gone from the sign-in service. Its data was not tested: it had no reports | If the sign-in service is down at that moment, the sign-in stays and the app does not say so. A repeat with real data |
| **Loc8** | Positions, messages, memberships, and the groups the person owns, for everyone in them. An empty row stays, so that an old sign-in is refused | 2026-12-15: a test account's data, after the go-live test. That the messages and the group are gone is checked on every change, on a test database | **The sign-in is not deleted.** A record with real data |
| **Talk** | The same, with its events' positions and answers. Events started in other people's groups stay | 2026-12-22: the test accounts of that day (three emptied rows were left, no group, no message). Positions and answers at events came later; their deletion has not been seen at home | The same two |

On V1.0 one deletion went through all three apps and the sign-in on 2026-07-02, with real data across users. It found three
bugs, since fixed. Those databases are gone, so it says nothing about today.

### Deleting by age

| What | Kept | State |
|---|---|---|
| Positions in Loc8, and alerts of a place entered or left | 7 days | Cleaned every 10 minutes |
| Positions in Talk | 7 days | The same; events began on 2026-12-26, so none is old enough yet |
| Messages in Talk | 30 days | The same; Talk went live on 2026-12-22, so none is old enough yet |
| Messages in Loc8 | **no limit** | Kept until the author's account or the group is deleted |
| Events in Talk | **no limit** | Kept until the group is deleted |
| Reports in Warn | shown for 24 hours | Then marked as expired. The row stays, with the reporter's name until the account is deleted. **No end yet** |

The cleaning in Loc8 and Talk is tested on every change, and an alert is set for when it stops. For Talk's
positions the alert sees a job that has stopped, not a position that is older than 7 days; that is owed. What is also missing is a dated look at
the live databases that shows an old row gone. *Correction, 2026-12-28:* until today this page said that no job enforced any limit.
For Loc8 and Talk that was out of date.

**Backups keep deleted data longer.**

| Backups of | First copy | Second copy, in the same house | Third copy, outside the house |
|---|---|---|---|
| Loc8 and Talk | 7 days | 7 days since 2026-12-28, at most about 8. Before that nothing was deleted | As the second, then about 30 days in the provider's bin |
| Warn and the sign-in service | 30 days | **No end.** A deleted sign-in stays in there | **No end** |

**The third copy** lies at a cloud storage provider since 2026-11-17 and is refreshed every hour from the second. What the second copy deletes goes from the
third within minutes, and then lies in the provider's bin, which empties itself after about 30 days. **We do not encrypt the files before they go
there, so the provider could read them.** That is accepted for now, while the owner is the only user. No restore from this copy has been tried. *Correction, 2026-12-28:* until
today this site said that no copy outside the house existed. That was wrong since 2026-11-17.

So deleted data of Loc8 and Talk is out of the apps at once or by the limits above, out of the first two copies about a week later, and out of the bin about
30 days after that.

A weekly test restores the databases of Warn, Loc8 and the sign-in service. Talk's joined on 2026-12-28 and passed its first run, started by hand.

### Who can look

An admin page for the three apps cannot be opened yet. It will never show messages or places ([its limits](apps.html#one-admin-page-and-what-it-cannot-see)). Until the
apps are encrypted, the owner can still read the databases themselves.

### The rest

| Right or duty | State |
|---|---|
| **Taking your data with you** | **Open.** No app has "download my data". Talk can share your own route as a file, since 2026-12-27 |
| **A privacy notice** | **Open.** [A draft for Talk](talk-privacy.html), not in force and not read by a lawyer. None for Loc8 or Warn |
| **Terms of service** | **Open.** None |
| **Noticing a leak** | **Open.** Checks that notice misuse of an account are planned, before anyone else gets one |
| **Risk assessment, record of processing, a breach drill** | **Open.** Listed as gates; none is done |

**Terms and a privacy policy are a legal condition, not a nicety.** No stranger gets an account before they are there.

### What the app stores check

No app has been submitted to a store. The stores ask what data an app collects, and the answer has to match the code. A V1.0
draft said that one app collected crash and performance data. A look at every library in it found nothing that does, so the claim was
taken out of the draft before anything was sent. Drafts for the new apps are not checked this way yet.

---

## Licensing: running something versus selling it

**What is ours.** This site: [MIT](https://github.com/schultzzznet/schultzzznet/blob/main/LICENSE) for the code and
[CC BY 4.0](https://github.com/schultzzznet/schultzzznet/blob/main/LICENSE-docs) for the writing and the pictures; quotations stay
with their authors. The old platform's repository and the layer for the robots' own system are MIT too, both private. The new platform's repository and the
other hardware repositories have no licence file. That decision is open.

**What we run.** Some licences ask more of you when you offer the software to others as a service. The classes below are as each
project states them, read from the platform's tool list on 2026-12-28. A weekly check compares that list with the projects.
**I have not read the licence files themselves.**

| Licence family | Examples in use | Running it for yourself | Offering it as a paid service |
|---|---|---|---|
| **Permissive** (Apache, MIT, BSD) | Flux, the sign-in service, the metrics store, the log agent | Keep the notices | Keep the notices |
| **AGPL** | Dashboards, the log store, the trace store, the backup store, the update bot | Nothing more | Applies when others use *that component* over a network. The apps beside it do not inherit it |

**Not there:** a licence policy, a check of the licences inside our images (the lists exist, nothing reads them), a file of
third-party notices, and a review of names and trademarks.

**Two findings from checking instead of trusting the label.** V1.0's object store was archived by its makers in April 2026: a
licence can be fine while the project stops. And a document of ours gave the sign-in service a stricter licence than it has.

---

## What this page got wrong

- **2026-10-09:** "roughly seventy percent" of the CRA was said to be true already. Nobody had counted it.
- **2026-10-09:** it said that every image was signed, that a security policy was published, that nothing ran with loose defaults, and
  that this site was MIT-licensed. None of that was true then.
- **2026-10-09, V1.0 counted:** 29 of 228 containers were privileged, 116 had no limits, 15 pods sat on the host's network, and there were no
  network policies at all.
- **2026-12-28:** it said that people's rights were "built and verified on the live system". One deletion was.

The cure each time was the same: check the thing, not its label.

## Read next

- **[DevSecOps](devsecops.html)**: the controls behind the CRA table.
- **[Quality](quality.html)**: what stops a merge, graded the same way.
- **[Talk: privacy](talk-privacy.html)**: the draft notice, and what the first version really does.
- **[Status](status.html)**: the measured figures, with the method beside each.

---

<sub>Written for publication. Machines, addresses, hostnames and credential locations are
absent by construction and enforced by a guard that fails the build. Nothing on this page is legal advice.</sub>
