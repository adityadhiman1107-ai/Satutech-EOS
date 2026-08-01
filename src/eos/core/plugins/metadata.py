"""
EOS Plugin Metadata
~~~~~~~~~~~~~~~~~~~

Metadata describing an EOS plugin.
"""

from __future__ import annotations

from dataclasses import dataclass, field


@dataclass(slots=True, frozen=True)
class PluginMetadata:
    """
    Immutable metadata for an EOS plugin.
    """

    name: str

    version: str

    author: str = ""

    description: str = ""

    dependencies: tuple[str, ...] = field(
        default_factory=tuple,
    )

    min_eos_version: str = "1.0.0"

    enabled_by_default: bool = True

    def __post_init__(self) -> None:
        if not self.name.strip():
            raise ValueError("Plugin name cannot be empty.")

        if not self.version.strip():
            raise ValueError("Plugin version cannot be empty.")

    def __repr__(self) -> str:
        return (
            f"{self.__class__.__name__}("
            f"name='{self.name}', "
            f"version='{self.version}')"
        )
