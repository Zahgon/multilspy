"""
Provides PHP specific instantiation of the LanguageServer class using Intelephense.
"""

from contextlib import asynccontextmanager
import logging
import os
import pathlib
import shutil
import stat
import subprocess
from typing import AsyncIterator
from multilspy.language_server import LanguageServer
from multilspy.lsp_protocol_handler.server import ProcessLaunchInfo
from multilspy.multilspy_config import MultilspyConfig
from multilspy.multilspy_settings import MultilspySettings
from multilspy.multilspy_utils import PlatformUtils, PlatformId
import json

# Conditionally import pwd module (Unix-only)
if not PlatformUtils.get_platform_id().value.startswith("win"):
    import pwd


class Intelephense(LanguageServer):
    """
    Provides PHP specific instantiation of the LanguageServer class using Intelephense.
    """

    def __init__(self, config, logger, repository_root_path):
        """
        Creates an Intelephense instance. This class is not meant to be instantiated directly. Use LanguageServer.create() instead.
        """

        executable_path = self.setup_runtime_dependencies(logger, config)
        super().__init__(
            config,
            logger,
            repository_root_path,
            ProcessLaunchInfo(cmd=executable_path, cwd=repository_root_path),
            "php",
        )

    def setup_runtime_dependencies(self, logger, config: MultilspyConfig) -> str:
        pass

    def _get_initialize_params(self, repository_absolute_path: str):
        """
        Returns the initialize params for the Intelephense PHP Language Server.
        """
        pass

    @asynccontextmanager
    async def start_server(self) -> AsyncIterator["Intelephense"]:
        """
        Start the language server and yield when the server is ready.
        """
        pass
