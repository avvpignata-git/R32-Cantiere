from correction_handoff import explain_handoff, plan_correction
from review_choice_probe import ReviewChoice, current_binding
from review_dossier_demo import demo_inputs


def control_inputs():
    inputs = demo_inputs()
    binding = current_binding(inputs)
    s = binding.scope
    reviewer, writer = "demo-revisore", "demo-redattore"
    register = {(s.project, s.task, reviewer): "human-reviewer",
                (s.project, s.task, writer): "writer"}
    return inputs, reviewer, writer, register, ReviewChoice(binding, "return-for-edit")


if __name__ == "__main__":
    inputs, reviewer, writer, registry, response = control_inputs()
    print(explain_handoff(plan_correction(inputs, reviewer, registry, response, writer=writer)),
          end="")
