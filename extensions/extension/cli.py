from typing import TYPE_CHECKING, override

from melon.core.base.extensions.cli import BaseExtensionCLI

if TYPE_CHECKING:
	from dublib.cli.terminalyzer import ModelsGroup
	from dublib.cli.terminalyzer.parser.entities import CommandEntity

	from . import Extension as Extension

class CLI(BaseExtensionCLI["Extension"]):
	"""Оператор CLI."""

	#==========================================================================================#
	# >>>>> PRIVATE COMMANDS HANDLERS <<<<< #
	#==========================================================================================#

	def __handler_example(self, entity: "CommandEntity"):  # noqa: ARG002
		"""
		Command handler: **example**.

		:param entity: Command entity.
		:type entity: CommandEntity
		"""

		pass

	#==========================================================================================#
	# >>>>> OVERRIDDEN METHODS <<<<< #
	#==========================================================================================#

	@override
	def _command_not_found(self):
		"""Called if no command model matches for parameters."""

		super()._command_not_found()

	@override
	def _build_models_group(self, group: "ModelsGroup"):
		"""
		Fill group by commands models.

		:param group: Commands models group.
		:type group: ModelsGroup
		"""

		model = group.create_model("example", description = "Description of example command.")
		model.register_handler(self.__handler_example)
