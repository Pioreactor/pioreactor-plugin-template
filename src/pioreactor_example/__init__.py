"""A minimal Pioreactor plugin with one editable MQTT setting."""

import click
from pioreactor.background_jobs.base import BackgroundJobContrib
from pioreactor.whoami import get_assigned_experiment_name, get_unit_name

__plugin_name__ = "pioreactor-example"


class ExampleMessage(BackgroundJobContrib):
    job_name = "example_message"
    published_settings = {"message": {"datatype": "string", "settable": True}}

    def __init__(self, unit: str, experiment: str, message: str) -> None:
        super().__init__(unit=unit, experiment=experiment, plugin_name=__plugin_name__)
        self.message = message


@click.command(name=ExampleMessage.job_name)
@click.option("--message", default="Hello from Pioreactor", show_default=True)
def click_example_message(message: str) -> None:
    """Publish a message until the job is stopped."""
    unit = get_unit_name()
    with ExampleMessage(unit, get_assigned_experiment_name(unit), message) as job:
        job.block_until_disconnected()
