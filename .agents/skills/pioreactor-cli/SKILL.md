---
name: pioreactor-cli
description: Diagnose Pioreactor plugin discovery, missing pio run commands, mismatched Python installations, and MQTT setting updates on a development machine or device.
---

# Trace plugin discovery

Start at the first failing layer. Use the project's virtualenv locally and the Python environment that owns `pio` on a device. A different interpreter can see a different plugin list.

1. **Distribution.** Run `make install` for a fresh clone or after editing entry points. List installed plugins without importing their code.

   ```sh
   .venv/bin/python -c 'from importlib.metadata import entry_points; print([(e.name, e.value) for e in entry_points(group="pioreactor.plugins")])'
   ```

2. **Module.** Run `make test` from the root. The starter sets test paths before importing Pioreactor. Check the first import exception, whether `SKIP_PLUGINS` is set, and whether the entry point resolves to the renamed package. `PLUGINS_DEV` is for loose Python files in testing mode. Installed wheels use entry points.
3. **Command.** On a configured development unit, run `pio plugins list`, then `pio run --help`. If the plugin loads but its command is absent, check that the entry-point module exposes the `click_` attribute. Verify the starter with `pio run example_message --help`, substituting the actual job name after a rename.
4. **Messages.** For an already running starter job, inspect `pio mqtt -t 'pioreactor/+/+/example_message/message'`. Check the actual unit and experiment. The value topic ends in the setting name. The write topic appends `/set` and requires a settable field. A retained value alone does not prove the job is running.

Use `pio` for one unit. `pios` dispatches from the leader and can affect multiple workers. Keep discovery checks read-only unless the user requested a runtime test or deployment.

## Configuration-sensitive imports

The starter's `tests/config.ini` covers its example job. Some commands load additional modules before showing help. Check `GLOBAL_CONFIG`, `DOT_PIOREACTOR`, and `RUN_PIOREACTOR` before diagnosing missing sections. For test fixtures, consult `config.dev.ini` at the Git tag matching the installed Pioreactor version. Keep test storage and MQTT isolated from live units.
