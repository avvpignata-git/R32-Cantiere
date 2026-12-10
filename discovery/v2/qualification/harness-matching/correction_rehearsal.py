"""First multi-step rehearsal: bring an independently supplied new draft to review."""
from dataclasses import replace
from hashlib import sha256

from correction_handoff import plan_correction
from correction_handoff_example import control_inputs
from docx_package_example import PLAIN, package
from review_dossier_demo import render_dossier


def rehearsal():
    old, reviewer, writer, registry, response = control_inputs()
    plan = plan_correction(old, reviewer, registry, response, writer=writer)
    # This package is a fixture supplied independently, not a rewrite by R33.
    supplied = package(body=PLAIN + PLAIN)
    scope = replace(plan.binding.scope, revision="rev-3")
    new = {**old, "document": supplied, "job": replace(
        old["job"], scope=scope, document_sha256=sha256(supplied).hexdigest()),
        "first": replace(old["first"], scope=scope),
        "second": replace(old["second"], scope=scope)}
    return old, new, render_dossier(**new)
