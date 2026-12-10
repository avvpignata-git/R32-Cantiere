from review_choice_probe import ReviewChoice, current_binding, explain, verify_choice
from review_dossier_demo import demo_inputs

if __name__ == "__main__":
    inputs = demo_inputs()
    binding = current_binding(inputs)
    r = "demo-revisore"
    registry = {(binding.scope.project, binding.scope.task, r): "human-reviewer"}
    for choice in ("return-for-edit", "continue-review"):
        record = verify_choice(inputs, r, registry, ReviewChoice(binding, choice))
        print(explain(record))
