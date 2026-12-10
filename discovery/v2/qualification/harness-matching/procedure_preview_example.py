from hashlib import sha256
from procedure_preview import Procedure, Proposal, preview

baseline = Procedure("studio-test", "controllo-allegati", "v2",
                     "Verifica l’elenco\nChiudi la checklist\n")
proposal = Proposal(baseline.scope, baseline.identifier, baseline.revision,
                    sha256(baseline.text.encode()).hexdigest(),
                    "Verifica l’elenco\nSegnala gli allegati mancanti\nChiudi la checklist\n")
print(preview(baseline, proposal), end="")
