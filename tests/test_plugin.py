from unittest.mock import patch

from click.testing import CliRunner
from pioreactor.cli.run import run
from pioreactor.plugin_management import get_plugins

import pioreactor_example as plugin


def test_installed_entry_point() -> None:
    assert get_plugins()[plugin.__plugin_name__].module is plugin


def test_run_command() -> None:
    # Exercise Pioreactor's real command discovery without connecting to a broker.
    with patch.object(plugin, "ExampleMessage") as job:
        result = CliRunner().invoke(run, ["example_message", "--message", "hello"])
        assert result.exit_code == 0, result.output
        assert job.call_args.args[-1] == "hello"
        job.return_value.__enter__.return_value.block_until_disconnected.assert_called_once()
