import logging
import os
import subprocess


_logger = logging.getLogger(__name__)


def validate_environment() -> None:
    if not any(var in os.environ for var in ('FDB_CONFIG_FILE', 'FDB5_CONFIG_FILE', 'FDB5_CONFIG')):
        raise RuntimeError("FDB config is unset, set either FDB_CONFIG_FILE, FDB5_CONFIG_FILE or FDB5_CONFIG.")
    if not ('FDB5_HOME' in os.environ or 'FDB5_DIR' in os.environ):
        raise RuntimeError("Path to FDB5 library is undefined, set either FDB5_HOME or FDB5_DIR.")


def fdb_info() -> None:
    """Print information on FDB environment using `fdb-info --all`."""

    output = subprocess.run([
        "fdb-info",
        '--all'
        ], stdout=subprocess.PIPE, check=False)

    print(output.stdout.decode('utf-8'))
