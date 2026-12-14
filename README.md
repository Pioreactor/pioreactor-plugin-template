# Pioreactor plugin template

Build a Python plugin that adds a command to `pio run`. The example publishes a message over MQTT, accepts updates while running, and stops when you press Ctrl+C. It does not operate any hardware.

## Start a plugin

Select **Use this template → Create a new repository** on GitHub. Clone your new repository and run the following commands with Python 3.13, Git and Make available.

```sh
make install
make hooks
make check
make build
```

The first check downloads isolated pre-commit environments. Tests use the installed entry point and Pioreactor's command registry, with a simulated job in place of a live MQTT connection. You can run just the tests with `make test`. The wheel appears in `dist/`.

## Agent skills

The repository includes four optional [Agent Skills](.agents/skills). Tools that support repository skills can discover them in your new checkout. You can also read the guides directly.

| Skill | Example request |
| --- | --- |
| [Plugin jobs](.agents/skills/pioreactor-plugin-jobs/SKILL.md) | Add an editable MQTT setting and test its setter. |
| [CLI](.agents/skills/pioreactor-cli/SKILL.md) | Find out why my installed plugin is missing from `pio run --help`. |
| [Automations](.agents/skills/pioreactor-automations/SKILL.md) | Test that my LED automation registers without starting hardware. |
| [Calibrations](.agents/skills/pioreactor-calibration-dev/SKILL.md) | Migrate my calibration curve and test both prediction directions. |

## Make it yours

Start in [the example module](src/pioreactor_example/__init__.py). Change the message default and run the tests. Then rename the following together.

| Example | Where to change it |
| --- | --- |
| `pioreactor-example` | Distribution name in `pyproject.toml` and `__plugin_name__` |
| `pioreactor_example` | Directory in `src/`, entry point key and value, and test import |
| `example_message` | Job name, `click_` function suffix and test command |
| `ExampleMessage` | Job class and test double |

The `pioreactor.plugins` entry point tells Pioreactor which module to load. Pioreactor discovers Click commands with the `click_` prefix. The job inherits from `BackgroundJobContrib`, and its `published_settings` declares the editable string named `message`. Keep imports free of hardware access. If you add timers or devices, release them in `on_disconnected`, including when startup fails.

## Try it on a Pioreactor

Use a development unit running Pioreactor 26.13.0 with an assigned experiment. Copy the wheel to the unit and install it in the same Python environment as `pio`. The runtime already supplies Pioreactor. The development dependency is pinned separately so installing this plugin does not upgrade the unit's software.

```sh
pio plugins list
pio run example_message --help
pio run example_message --message "Hello from my plugin"
```

In another terminal, run `pio mqtt -t 'pioreactor/+/+/example_message/message'` to see the value. To change it, publish a plain string to `pioreactor/<unit>/<experiment>/example_message/message/set`. Stop the job with Ctrl+C in the first terminal.

## Keep projects consistent

The mypy hook installs its own copy of Pioreactor. When changing the supported version, update both `pyproject.toml` and `.pre-commit-config.yaml`, then rerun `make install check`. CI runs the same checks and builds a wheel without publishing it.

From this checkout, compare other plugin directories with the template.

```sh
.venv/bin/python scripts/check_plugins.py . ../my-plugin ../another-plugin
```

The checker reads each project's configuration without executing its code. It compares the mypy revision, Python version and Pioreactor dependency, and checks for pytest discovery paths, Make targets and a CI workflow filename. It exits with status 1 for differences. Review intentional exceptions before adopting any changes.
