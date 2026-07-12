from app.services.missing_info import MissingInfoDetector


class EmailValidator:
    """Compatibility wrapper retained for older imports."""

    @staticmethod
    def find_missing(
        category: str,
        details: dict[str, str | None],
        customer_name: str | None = None,
    ) -> list[str]:
        return MissingInfoDetector.detect(category, details, customer_name)
