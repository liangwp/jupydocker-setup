from config import Configs
from loguru import logger
import sys
import asyncio
import os
import pty

logger.remove()  # Remove all handlers

logger.add(sys.stdout, level="DEBUG", enqueue=True, colorize=False)
# logger.add(sys.stdout, level='DEBUG', format="{time} - {level} - {message}", filter="sub.module")


async def async_main():
    logger.debug("Hello from jupydocker!")
    logger.debug(f"Current working directory: {os.getcwd()}")


def main():

    if Configs.get("JD_JUPYTER"):
        # Running the container for experimentation, with access to the same
        # source code. main program will NOT be run.

        logger.debug("pty.spawn(command)")
        command = [
            "jupyter",
            "notebook",
            "--no-browser",
            "--ip=0.0.0.0",
            "--notebook-dir",
            "/home/appuser",
        ]
        pty.spawn(command)
        # a = pty.spawn(command)
        logger.debug("pty.spawn(command) returned")

    else:
        logger.debug("asyncio.run")
        asyncio.run(async_main(), debug=Configs.get("JD_DEBUG"))
        logger.debug("asyncio.run returned")


if __name__ == "__main__":
    logger.info(f"===== Start, Python {sys.version} =====")
    logger.info("===== Loading Configs =====")

    Configs.load_env()
    Configs.print_conf()
    main()
