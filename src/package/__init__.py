from typing import TYPE_CHECKING, override

from melon.core.base.parser.enums import ContentType
from melon.core.base.source_operator import BaseSourceOperator, SourceProperties

from .settings.custom import CustomSettingsModel

if TYPE_CHECKING:
	from collections.abc import Sequence

	from dublib.web_requestor import WebRequestor

	from melon.core.base.parser.components.images_downloader import (
		ImageDownloadingResult,
	)

class SourceOperator(BaseSourceOperator[CustomSettingsModel]):
	"""Source operator."""

	@override
	def _authorize(self):
		"""
		It is executed after `_initialize_requestor()` and wrapped to catch `TokenExpiredError` exceptions.

		Used to set up authorization based on the _Authorization_ header.
		"""

		pass

	@override
	def _collect_slugs(self, period: int | None = None, filters: str | None = None, pages: int | None = None) -> "Sequence[str]":
		"""
		Collect slugs by parameters.

		Args:
			period (int | None): Period in hours.
			filters (str | None): Filters, specified by parser.
			pages (int | None, optional): Catalog pages count.

		Returns:
			Sequence[str]: Collected slugs.
		"""

		return ()

	@override
	def _export_custom_settings_model(self) -> type[CustomSettingsModel]:
		"""
		Export custom parser settings [pydantic](https://github.com/pydantic/pydantic) model.

		Returns:
			type[BaseModel]: Custom parser settings model.
		"""

		return CustomSettingsModel

	@override
	def _export_domain(self) -> str:
		"""Export source domain."""

		return ""

	@override
	def _export_source_properties(self) -> SourceProperties:
		"""
		Export source properties.

		Returns:
			SourceProperties: Source properties.
		"""

		return SourceProperties(
			one_cover = True,
		)

	@override
	def _extract_slug_from_string(self, string: str) -> str | None:
		"""
		Extract title slug from string.

		Args:
			string (str): String data.

		Returns:
			str | None: Title slug.
		"""

		return string

	@override
	def _get_content_type_by_slug(self, slug: str) -> ContentType:
		"""
		Get content type by title slug.

		Args:
			slug (str): Title slug.

		Returns:
			ContentType: Content type.
		"""

		# By default always return first type.
		# Change it if parser support more than 1 content type.
		return self.parser_operator.content_types[0]

	@override
	def _get_franchises(self) -> "Sequence[str]":
		"""
		Get source franchises.

		Returns:
			Sequence[str]: Source franchises.
		"""

		return ()

	@override
	def _get_genres(self) -> "Sequence[str]":
		"""
		Get source genres.

		Returns:
			Sequence[str]: Source genres.
		"""

		return ()

	@override
	def _get_persons(self) -> "Sequence[str]":
		"""
		Get source persons main names.

		Returns:
			Sequence[str]: Source persons main names.
		"""

		return ()

	@override
	def _get_tags(self) -> "Sequence[str]":
		"""
		Get source tags.

		Returns:
			Sequence[str]: Source tags.
		"""

		return ()


	@override
	def _initialize_requestor(self) -> "WebRequestor":
		"""
		Initialize requests operator.

		Returns:
			WebRequestor: Requests operator.
		"""

		return super()._initialize_requestor()

	@override
	def _is_title_exists(self, slug: str) -> bool | None:
		"""
		Check is title exists.

		Args:
			slug (str): Title slug.

		Returns:
			bool | None: Title existing status or `None` if unable check.
		"""

		return

	@override
	def _post_init(self):
		"""Execute after instance initialization."""

		pass

	@override
	def _post_mirror_changing(self, mirror: str | None):
		"""
		Execute after mirror changing.

		Args:
			mirror (str | None): Mirror domain.
		"""

		pass

	@override
	def _temp_image(self, url: str, force_mode: bool = False) -> "ImageDownloadingResult":
		"""
		Download image into parser temporary directory.

		Args:
			url (str): Image URL.
			force_mode (bool): Condition: is image overwriting enabled.

		Returns:
			ImageDownloadingResult: Image downloading result.
		"""

		return super()._temp_image(url, force_mode)


