import logging
import os
import subprocess


_logger = logging.getLogger(__name__)


def validate_environment() -> None:
    # FDB5_CONFIG_FILE and FDB5_CONFIG are deprecated, but FDB still reads them.
    if not any(var in os.environ for var in ('FDB_CONFIG_FILE', 'FDB_CONFIG', 'FDB5_CONFIG_FILE', 'FDB5_CONFIG')):
        raise RuntimeError("FDB config is unset, set either FDB_CONFIG_FILE or FDB_CONFIG.")
    if not any(var in os.environ for var in ('FDB_HOME', 'FDB5_HOME', 'FDB5_DIR')):
        raise RuntimeError("Path to FDB is undefined, set either FDB_HOME, FDB5_HOME or FDB5_DIR.")


def fdb_info() -> None:
    """Print information on FDB environment using `fdb-info --all`."""

    output = subprocess.run([
        "fdb-info",
        '--all'
        ], stdout=subprocess.PIPE, check=False)

    print(output.stdout.decode('utf-8'))
