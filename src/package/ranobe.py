from typing import TYPE_CHECKING, override

from melon.core.base.formats.base_format.branch import Branch
from melon.core.base.formats.ranobe.chapter import Chapter
from melon.core.base.parser.presets import BaseRanobeParser

if TYPE_CHECKING:
	from . import SourceOperator  # noqa: F401
	from .settings.custom import CustomSettingsModel  # noqa: F401

class Parser(BaseRanobeParser["SourceOperator", "CustomSettingsModel"]):
	"""Ranobe parser."""

	@override
	def _amend(self, branch: Branch, chapter: Chapter) -> str | None:
		"""
		Amend chapter by content.

		:param branch: Title content branch.
		:type branch: Branch
		:param chapter: Chapter.
		:type chapter: Chapter
		:return: Optional additional message about amending result or `None`.
		:rtype: str | None
		"""

		pass

	@override
	def _parse(self):
		"""Parse title data witchout chapters content."""

		pass

	@override
	def _post_init(self):
		"""Execute after instance initialization."""

		pass

	@override
	def _pre_saver(self):
		"""Run before title saving in descriptive JSON file."""

		pass
