"""This module provides a function for deleting data from FDB."""

import logging
import os
import subprocess
from datetime import datetime
from pathlib import Path

_logger = logging.getLogger(__name__)


def wipe_fdb(forecasts: list[datetime], exception: int = 0, model: str = "") -> None:
    """
    Delete oldest forecast stored in FDB.
    To ignore statically archived data (the oldest forecast), set exception = 1 else 0
    """

    if not forecasts:
        raise RuntimeError(f"Unable to wipe a forecast from empty list: {forecasts}")

    if exception > len(forecasts) - 1:
        raise ValueError(
            f"Cannot ignore index {exception} of {len(forecasts)} archived forecasts."
        )

    forecasts.sort()

    to_delete_date = forecasts[exception].strftime("%Y%m%d")
    to_delete_time = forecasts[exception].strftime("%H%M")
    wipe_filter = f"date={to_delete_date},time={to_delete_time}"
    if model:
        wipe_filter += f",model={model}"

    # FDB wipe is not available in the Python API so use the CLI.
    if "FDB_HOME" in os.environ:
        fdb_wipe_exe = f"{os.environ['FDB_HOME']}/bin/fdb-wipe"
    elif "FDB5_HOME" in os.environ:
        fdb_wipe_exe = f"{os.environ['FDB5_HOME']}/bin/fdb-wipe"
    elif "FDB5_DIR" in os.environ:
        fdb_wipe_exe = f"{os.environ['FDB5_DIR']}/bin/fdb-wipe"
    else:
        raise RuntimeError(
            "Cannot find fdb-wipe executable: set either FDB_HOME, FDB5_HOME or FDB5_DIR."
        )

    if not Path(fdb_wipe_exe).exists():
        raise RuntimeError(
            f"Cannot find fdb-wipe executable: no file at {fdb_wipe_exe}"
        )

    _logger.info("Deleting forecast: %s", wipe_filter)

    # The --unsafe-wipe-all flag also wipes all (unowned) contents of an unclean database.
    subprocess.run(
        [fdb_wipe_exe, "--doit", "--unsafe-wipe-all", "--minimum-keys=", wipe_filter],
        check=True,
    )
