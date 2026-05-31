from dataclasses import dataclass


@dataclass(frozen=True)
class Config:
    api_key: str
    api_url: str


_config: Config | None = None


def configure(api_key: str, api_url: str) -> Config:
    """Configure the default API credentials used by new clients."""
    global _config

    if not api_key:
        raise ValueError("api_key is required")

    if not api_url:
        raise ValueError("api_url is required")

    _config = Config(api_key=api_key, api_url=api_url.rstrip("/"))
    return _config


def get_config() -> Config:
    if _config is None:
        raise RuntimeError(
            "assinafy_api is not configured. "
            "Call assinafy_api.configure(api_key=..., api_url=...) first."
        )

    return _config
