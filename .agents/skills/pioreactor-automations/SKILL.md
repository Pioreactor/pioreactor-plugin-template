---
name: pioreactor-automations
description: Develop and test Pioreactor plugin automations that register with an existing LED, temperature, or dosing automation family.
---

# Pioreactor automations

Use the existing family runner when adding a choice to an automation family. Inspect the pinned package under `pioreactor.background_jobs` for its constructor, registry and trigger contract.

| Module | Base class | Registry |
| --- | --- | --- |
| `led_automation` | `LEDAutomationJobContrib` | `available_led_automations` |
| `temperature_automation` | `TemperatureAutomationJobContrib` | `available_temperature_automations` |
| `dosing_automation` | `DosingAutomationJobContrib` | `available_dosing_automations` |

Set a unique `automation_name`. Import the subclass from the installed plugin entry point so its definition registers it. The family owns the job name and Click command. Check for collisions before adopting a name.

## Design and verify the lifecycle

- Identify what triggers execution in the selected family. Check whether the base class already schedules work or handles incoming events before creating a timer. Ensure repeated setting changes cannot leave duplicate callbacks.
- Keep the config section `[<family>_automation.<automation_name>]` aligned with any config the class reads. If adding a UI descriptor, match its `automation_name` and field keys to the class and constructor. Runtime mutability comes from `published_settings`.
- Preserve the family’s shutdown behavior. Stop plugin-owned callbacks before releasing resources. Use simulated inputs and fake outputs to test startup, a trigger, sleeping, resuming, and disconnection.

For an LED plugin, import the plugin in a configured test and check that
`available_led_automations[MyAutomation.automation_name] is MyAutomation`.
This catches registration errors without starting a job. Keep discovery and execution tests separate.

The starter's test config is intentionally small. For a missing section such as `stirring.config`, inspect the traceback and the matching release's development config before extending the fixture. Avoid copying device credentials or live broker addresses into tests.
