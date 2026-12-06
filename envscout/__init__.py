"""EnvScout - environment variable contract extractor."""
from .scanner import scan_path
from .render import render_env_example, render_json

__version__ = "1.0.0"
__all__ = ["scan_path", "render_env_example", "render_json", "__version__"]
