from typing import TYPE_CHECKING, override

from melon.core.base.source_operator import BaseSourceOperator, SourceProperties

from .custom import CustomSettingsModel

if TYPE_CHECKING:
	from collections.abc import Sequence

	from dublib.web_requestor import WebRequestor

	from melon.core.base.parsers.components.images_downloader import (
		ImageDownloadingResult,
	)

class SourceOperator(BaseSourceOperator[CustomSettingsModel]):
	"""Source operator."""

	#==========================================================================================#
	# >>>>> OVERRIDABLE METHODS <<<<< #
	#==========================================================================================#

	@override
	def _authorize(self):
		"""
		It is executed after `_InitializeRequestor()` and wrapped to catch `TokenExpiredError` exceptions.

		Used to set up authorization based on the _Authorization_ header.
		"""

		pass

	@override
	def _collect_slugs(self, period: int | None = None, filters: str | None = None, pages: int | None = None) -> "Sequence[str]":
		"""
		Collect titles slug by parameters.

		:param period: Number of hours until the current moment, which constitutes the data parsing period.
		:type period: int | None
		:param filters: Filtering parameters. For more details see parser *README.md*.
		:type filters: str | None
		:param pages: Количество запрашиваемых страниц каталога.
		:type pages: int | None
		:return: Number of requested catalog pages.
		:rtype: Sequence[str]
		"""

		return ()

	@override
	def _export_custom_settings_model(self) -> type[CustomSettingsModel]:
		"""
		Export custom parser settings [pydantic](https://github.com/pydantic/pydantic) model.

		:return: Custom parser settings model.
		:rtype: type[BaseModel]
		"""

		return CustomSettingsModel

	@override
	def _export_source_properties(self) -> SourceProperties:
		"""
		Export source properties.

		:return: Source properties.
		:rtype: SourceProperties
		"""

		return SourceProperties(
			one_cover = True
		)

	@override
	def _extract_slug_from_string(self, string: str) -> str | None:
		"""
		Extract title slug from string. Can be used to extract slugs from links.

		:param string: String to extraction.
		:type string: str
		:return: Title slug or `None` if extracting failed or not implemented.
		:rtype: str | None
		"""

		return string

	@override
	def _initialize_requestor(self) -> "WebRequestor":
		"""
		Initialize requests operator.

		:return: Requests operator.
		:rtype: WebRequestor
		"""
		
		return super()._initialize_requestor()

	@override
	def _is_title_exists(self, slug: str) -> bool | None:
		"""
		Check if title exists in source.

		:param slug: Title slug.
		:type slug: str
		:return: Return `True` if title exists in source or `None` if checking failed or not implemented.
		:rtype: bool | None
		"""

		return None

	@override
	def _post_init(self):
		"""Execute after instance initialization."""

		pass

	@override
	def _post_mirror_changing(self, mirror: str | None):
		"""
		Execute after mirror changing.

		:param mirror: Mirror domain.
		:type mirror: str | None
		"""

		pass

	@override
	def _temp_image(self, url: str, force_mode: bool = False) -> "ImageDownloadingResult":
		"""
		Download image into parser temporary directory.

		:param url: Link to image.
		:type url: str
		:param force_mode: Enable images overwritting mode.
		:type force_mode: bool
		:return: Image downloading result.
		:rtype: ImageDownloadingResult
		"""

		return super()._temp_image(url, force_mode)
