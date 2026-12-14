---
name: pioreactor-plugin-jobs
description: Create or change a standalone Pioreactor plugin job, its Click command, MQTT settings, lifecycle, and packaging. Use for new pio run commands.
---

# Pioreactor plugin jobs

Start with the module named by `[project.entry-points."pioreactor.plugins"]` in `pyproject.toml`. The starter uses `src/pioreactor_example/__init__.py`. Follow the actual entry point after a rename. Keep imports cheap because discovery loads plugins even when listing commands.

## Choose the job and its command

- Use `BackgroundJobContrib` for experiment-scoped jobs. Pass the unit, experiment, and plugin name to the base constructor.
- Use `LongRunningBackgroundJobContrib` for a service spanning experiments, or `BackgroundJobWithDodgingContrib` for a job that must pause around OD readings. Inspect the installed constructor and transition hooks before switching bases.
- For a built-in automation family, use the automation registry described in [Pioreactor automations](../pioreactor-automations/SKILL.md).
- Expose a Click command named `click_<job_name>` on the entry-point module, even if its implementation lives elsewhere. Set the command name explicitly to the class's `job_name` so Click preserves underscores.
- Resolve the unit and assigned experiment when the command runs. Use the job as a context manager and call `block_until_disconnected()` inside it.

## Expose a setting

Declare its `datatype`, `settable`, and optional `unit` in `published_settings`. Assign the corresponding instance attribute after the base constructor runs. The base class publishes changes automatically. For a mutable setting with side effects, implement `set_<setting>` to validate the incoming value, apply it, and update the attribute. Reuse the same validation at startup.

Initialize optional resource handles before operations that can fail. Preserve parent cleanup and make `on_disconnected` safe after partial startup. Test that a stopped job cannot be restarted by a late callback.

## Verify

After changing package metadata, run `make install` to refresh the editable entry point. Adapt `tests/test_plugin.py` to check discovery, CLI arguments, and the context manager. Patch the object where the command looks it up. Exercise setting changes separately because mocking the entire class bypasses its setters.

Run `make check build`. If you add package data, inspect the wheel contents before recommending installation. Keep the Pioreactor development pin and the isolated mypy dependency in sync.
