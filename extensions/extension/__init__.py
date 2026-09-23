from typing import TYPE_CHECKING, override

from melon.core.base.extensions import BaseExtension

from .cli import CLI
from .options import Options

if TYPE_CHECKING:
	from ... import SourceOperator as SourceOperator

class Extension(BaseExtension["SourceOperator", Options]):
	"""Расширение."""

	#==========================================================================================#
	# >>>>> OVERRIDABLE METHODS <<<<< #
	#==========================================================================================#

	@override
	def _export_options_model(self) -> type[Options]:
		"""
		Export extension options [pydantic](https://github.com/pydantic/pydantic) model. 

		:return: Extension options model.
		:rtype: type[Options]
		"""

		return Options

	@override
	def _post_init(self):
		"""Execute after instance initialization."""

		pass

	@override
	def _provide_cli(self) -> type[CLI]:
		"""
		Export CLI processing class.

		:return: CLI processing class.
		:rtype: type[CLI]
		"""

		return CLI

	#==========================================================================================#
	# >>>>> PUBLIC METHODS <<<<< #
	#==========================================================================================#
