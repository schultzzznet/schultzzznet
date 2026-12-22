# schultzzznet - the profile README and the public Pages site (docs/).
#
#   make check      leak + nav + stats-freshness guard, and proof the guard can fail (what CI runs)
#   make customers-online  compare each Customers' corner item with its tracking issue (needs gh logged in; never in CI)
#   make customers-drafts  write a tracking-issue draft per Customers' corner item to DRAFTS (default: _drafts/customers)
#   make stats      measure the live estate into docs/_data/stats.yml (needs the cluster and the
#                   private repos; reads only), then run make check over the result
#   make stats-dry  the same measuring, checking and leak guard, printing the result and writing nothing
#   make site       build the site locally with GitHub's own gem, then assert on it
#   make progress   after editing docs/_data/progress.yml: write the picture's data, redraw progress.png, then make check
#   make now        after editing docs/_data/now.yml: write the README's now block from it, then make check
#   make history    measure V1.0's frozen history into docs/_data/history.yml (needs V1_REPO and
#                   V2_REPO, checkouts of the two private platform repositories, and gh logged in)
#   make history-check  measure again and fail if docs/_data/history.yml no longer matches its sources
#
# make stats needs three things that no public file should hard-code:
#   KUBECONFIG      the cluster's kubeconfig. REQUIRED, no default, so a run can never measure the
#                   wrong cluster:  make stats KUBECONFIG=...
#   PLATFORM_REPO   a checkout of the private platform repository. REQUIRED, no default:
#                                             make stats PLATFORM_REPO=...
#   HARDWARE_REPOS  the directory holding the hardware repositories
#                                             (default: $(HOME)/VisualStudioProjects)
# Override any of them on the command line or in the environment (make stats PLATFORM_REPO=...);
# scripts/gather-stats.py itself has no default and says so if it is run without them.
# The platform repository is measured from a fresh bare clone of its remote main branch (offline:
# PLATFORM_REF=origin/main, fetched within 24 hours), the hardware repositories from their default
# branch. The cluster is only ever read: the generator allows get, get --raw on the metrics API,
# version and top, and refuses everything else before it starts a process.
# make stats writes nothing if any measurement fails, and refreshes the table between the stats
# markers in README.md if that file has them.

PLATFORM_REPO  ?=
HARDWARE_REPOS ?= $(HOME)/VisualStudioProjects
export PLATFORM_REPO HARDWARE_REPOS

.PHONY: help check customers-online customers-drafts stats stats-dry site progress now need-kubeconfig history history-check need-history-repos

help:
	@sed -n 's/^#   //p' $(MAKEFILE_LIST)

# CUSTOMERS_AGAINST: the Customers' corner items are also compared with origin/main's copy, when there is one, so a
# number is never removed or reused (CI compares with the pull request's base or the previous push instead).
check:
	CUSTOMERS_AGAINST="$$(git rev-parse -q --verify origin/main >/dev/null 2>&1 && echo origin/main)" ./scripts/check-public-docs.sh
	./scripts/test-guard.sh
	node scripts/test-draw.js

# docs/_data/customers.yml against the live issues; reads only.
customers-online:
	python3 scripts/check-customers.py --online

DRAFTS ?= _drafts/customers
customers-drafts:
	python3 scripts/check-customers.py --drafts "$(DRAFTS)"

need-kubeconfig:
	@test -n "$(KUBECONFIG)" || { echo "KUBECONFIG is required: make stats KUBECONFIG=..." >&2; exit 2; }
	@test -n "$(PLATFORM_REPO)" || { echo "PLATFORM_REPO is required: make stats PLATFORM_REPO=..." >&2; exit 2; }

stats: need-kubeconfig
	KUBECONFIG="$(KUBECONFIG)" ./scripts/gather-stats.py
	$(MAKE) check

stats-dry: need-kubeconfig
	KUBECONFIG="$(KUBECONFIG)" ./scripts/gather-stats.py --dry-run

site: check
	./scripts/build-site.sh

# The Progress page's counts are copied by hand into docs/_data/progress.yml; this redraws its picture from them.
progress:
	python3 scripts/build-progress.py
	$(MAKE) -C docs/assets/diagrams progress.png
	$(MAKE) check

# The Now board is kept by hand on every change of state; the README's block is written from the same file.
now:
	python3 scripts/build-now.py --write
	$(MAKE) check

# V1.0 is dormant, so its history is frozen: make history writes it once, make history-check proves it unchanged.
need-history-repos:
	@test -n "$(V1_REPO)" || { echo "V1_REPO is required: make history V1_REPO=... V2_REPO=..." >&2; exit 2; }
	@test -n "$(V2_REPO)" || { echo "V2_REPO is required: make history V1_REPO=... V2_REPO=..." >&2; exit 2; }

history: need-history-repos
	V1_REPO="$(V1_REPO)" V2_REPO="$(V2_REPO)" ./scripts/gather-history.py
	$(MAKE) check

history-check: need-history-repos
	V1_REPO="$(V1_REPO)" V2_REPO="$(V2_REPO)" ./scripts/gather-history.py --check
