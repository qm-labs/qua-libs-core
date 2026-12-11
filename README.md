# qua-libs-core

Shared Python package for the QUA Libraries. It provides `qua_libs_core.telemetry`,
which the platform-specific QUA Libraries repositories and tutorials use to keep a
record of their runs: which script ran, how long each step took, and whether it
worked. Telemetry is off until you turn it on, and records stay in a file on your
own machine unless you configure an Uptrace server.

```bash
pip install qua-libs-core
```

```python
from qua_libs_core.telemetry import start_qca_telemetry, instrument_calibration_node
```

## Documentation

- [QUA Libraries](https://docs.quantum-machines.co/latest/docs/Libraries/libs_repository/): platform repositories, tutorials, and this package
- [QUA Libraries installer](https://docs.quantum-machines.co/latest/docs/Libraries/libs_installer/): download and options
- [Telemetry](https://docs.quantum-machines.co/latest/docs/Libraries/libs_telemetry/): what is recorded, settings, and reading your records
- [Add telemetry to your scripts](https://docs.quantum-machines.co/latest/docs/Libraries/libs_telemetry_instrumentation/)
- [Browse runs with Uptrace](https://docs.quantum-machines.co/latest/docs/Libraries/libs_telemetry_uptrace/)

## Repository contents

This repository also holds the source of the QUA Libraries installer
([`tools/installer/`](tools/installer/README.md)). Signed installer builds are
published to [qua-platform/qua-libs-releases](https://github.com/qua-platform/qua-libs-releases/releases).

For development and releases, see [CONTRIBUTING.md](CONTRIBUTING.md) and
[docs/README.md](docs/README.md).

## License

Distributed under the [Quantum Machines End User License Agreement](LICENSE).
