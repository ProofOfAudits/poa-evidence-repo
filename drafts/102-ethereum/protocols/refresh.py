"""Refresh the offline viewer's embedded tables or check them with --check."""
import csv
import json
from pathlib import Path
import sys

here = Path(__file__).resolve().parent
page = here / "Ethereum-review.html"
names = """
inventory versions build-contracts firms scope interfaces registries contracts
historical implementation-history report-scopes contest-sources contest-functions
beanstalk-reports beanstalk-files beanstalk-functions audit-leads
evidence/queue evidence/reviews evidence/observations evidence/interfaces
evidence/comparisons evidence/review-files evidence/contest-paths evidence/parity-interfaces
evidence/definitions evidence/source-rechecks evidence/compound-phases
evidence/follow-up evidence/follow-up-files evidence/follow-up-definitions
evidence/versions/scope-lists evidence/versions/usual-functions evidence/versions/usual-reports evidence/versions/progress evidence/versions/reports evidence/versions/paths evidence/versions/definitions evidence/versions/deployments evidence/versions/sources evidence/versions/rebuilds evidence/versions/registry evidence/versions/functions evidence/versions/implementations evidence/versions/changes evidence/versions/adapter-code
evidence/replay/builds evidence/replay/calls evidence/replay/definitions evidence/replay/files evidence/replay/leads evidence/replay/links evidence/replay/reports evidence/replay/roles evidence/replay/status evidence/replay/wise-definitions evidence/replay/wise
evidence/replay/bt evidence/replay/report-files evidence/replay/report-definitions
evidence/replay/hats evidence/replay/hats-definitions
evidence/history/builds evidence/history/calls evidence/history/changes evidence/history/definitions evidence/history/files evidence/history/identical evidence/history/incident-sources evidence/history/links evidence/history/references evidence/history/report-addresses evidence/history/reports evidence/history/revisions evidence/history/runtime evidence/history/slots evidence/history/status
evidence/associations/reports evidence/associations/scope evidence/associations/status evidence/associations/revision-matches evidence/associations/upgrade-bounds evidence/associations/contracts evidence/associations/functions
evidence/associations/organization-index evidence/associations/protocol-audits
evidence/coverage/verification evidence/coverage/reports evidence/coverage/new-scope evidence/coverage/contracts evidence/coverage/functions evidence/coverage/aco-transitions evidence/coverage/scope-file-matches evidence/coverage/report-date-code
evidence/published/verification evidence/published/reports evidence/published/review-scope evidence/published/deployments evidence/published/contracts evidence/published/functions evidence/published/report-excerpts evidence/published/excerpt-scope evidence/published/settler-registry
""".split()


def table(name):
    directory = here.parent if name == "report-scopes" else here
    with (directory / (name + ".csv")).open(encoding="utf-8", newline="") as source:
        records = csv.reader(source)
        next(records)
        return ",\n".join(json.dumps(row, separators=(",", ":")).replace("<", "\\u003c")
                          for row in records)


text = page.read_text(encoding="utf-8")
start = text.index("/* begin tables */") + len("/* begin tables */")
end = text.index("/* end tables */", start)
content = ",\n".join(json.dumps(name) + ":[\n" + table(name) + "\n]" for name in names)
updated = text[:start] + "\n{\n" + content + "\n}\n" + text[end:]
if "--check" in sys.argv:
    assert text == updated, "Run refresh.py after changing the review tables"
else:
    page.write_text(updated, encoding="utf-8")
