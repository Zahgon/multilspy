"""
Defines the settings for multilspy.
"""

import os
import pathlib

class MultilspySettings:
    """
    Provides the various settings for multilspy.
    """
    @staticmethod
    def get_language_server_directory() -> str:
        """Returns the directory for language servers"""
        pass

    @staticmethod
    def get_server_install_directory(server_name: str) -> str:
        """Returns the install directory for a specific language server"""
        pass

    @staticmethod
    def get_global_cache_directory() -> str:
        """Returns the cache directory"""
        pass
