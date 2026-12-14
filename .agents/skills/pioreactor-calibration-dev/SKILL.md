---
name: pioreactor-calibration-dev
description: Implement or migrate a Pioreactor plugin calibration protocol, typed curve data, calibration persistence, and forward or inverse predictions.
---

# Pioreactor plugin calibrations

Check the Pioreactor pin in `pyproject.toml` before changing a calibration. Inspect `pioreactor.structs` and `pioreactor.calibrations.registry` in that installation. Keep the device identifier, protocol name, and saved calibration name distinct.

## Register and fit

1. For a CLI protocol, subclass `CalibrationProtocol`, declare `target_device` and `protocol_name`, and implement `run`. Import the subclass through the plugin entry point. Confirm that `get_protocol(device, protocol_name)` returns the class. On a configured unit, `pio calibrations protocols` lists registered protocols.
2. Use a compatible calibration type. If the plugin defines a new `CalibrationBase` subclass, give it a unique, stable serialization tag and import it before loading saved files.
3. Record paired x and y observations with explicit labels. Store a typed curve in `curve_data_`. For an identity line in Pioreactor 26.13.0, use `structs.PolyFitCoefficients(coefficients=[1.0, 0.0])`. Older examples passing a separate `curve_type` argument are incompatible.
4. For an interactive CLI fit, return the fitted object from `utils.crunch_data_and_confirm_with_user`. Let the CLI handle saving and activation. A web session requires a separate step registry and session implementation. Use the session context for persistence in that mode.

## Test without hardware

Use a temporary data root and set configuration before importing Pioreactor. The registry can load built-in protocols that require extra config sections such as `od_config.photodiode_channel`. Consult the matching release's `config.dev.ini` for fixture values.

Test a known non-identity line to catch accidental reversal of `x_to_y` and `y_to_x`. Check missing active calibration, out-of-range input, and a save/reload round trip through the plugin’s registered type. Preserve existing saved data when updating a reader. Use a copy of an old artifact to verify any compatibility logic.
