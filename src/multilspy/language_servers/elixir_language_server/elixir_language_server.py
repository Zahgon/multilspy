"""
Provides Elixir specific instantiation of the LanguageServer class using ElixirLS.
"""

import asyncio
from contextlib import asynccontextmanager
import logging
import os
import pathlib
import shutil
import stat
import json
from typing import AsyncIterator

from multilspy.language_server import LanguageServer
from multilspy.lsp_protocol_handler.server import ProcessLaunchInfo
from multilspy.multilspy_config import MultilspyConfig
from multilspy.multilspy_logger import MultilspyLogger
from multilspy.multilspy_settings import MultilspySettings
from multilspy.multilspy_utils import FileUtils, PlatformUtils


class ElixirLanguageServer(LanguageServer):
    """
    Provides Elixir-specific instantiation of the LanguageServer class using ElixirLS.
    """

    def __init__(self, config, logger, repository_root_path):
        executable_path = self.setup_runtime_dependencies(logger, config)
        super().__init__(
            config,
            logger,
            repository_root_path,
            ProcessLaunchInfo(cmd=executable_path, cwd=repository_root_path),
            "elixir",
        )

    def setup_runtime_dependencies(self, logger: MultilspyLogger, config: MultilspyConfig) -> str:
        pass

    def _get_initialize_params(self, repository_absolute_path: str):
        pass

    @asynccontextmanager
    async def start_server(self) -> AsyncIterator["ElixirLanguageServer"]:
        pass
