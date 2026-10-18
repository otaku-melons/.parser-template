from typing import TYPE_CHECKING, override

from melon.core.base.formats.base_format.branch import Branch
from melon.core.base.formats.ranobe.chapter import Chapter
from melon.core.base.parsers.ranobe import BaseRanobeParser

if TYPE_CHECKING:
	from . import SourceOperator as SourceOperator
	from .custom import CustomSettingsModel as CustomSettingsModel

class Parser(BaseRanobeParser["SourceOperator", "CustomSettingsModel"]):
	"""Ranobe parser."""

	#==========================================================================================#
	# >>>>> OVERRIDDEN METHODS <<<<< #
	#==========================================================================================#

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
