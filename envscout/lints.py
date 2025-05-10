from .models import ScanResult

SECRET_HINTS = ("SECRET", "TOKEN", "PASSWORD", "PASSWD", "API_KEY", "PRIVATE_KEY")


def lint_result(result: ScanResult) -> list[str]:
    warnings = []
    for name, refs in sorted(result.by_name().items()):
        defaults = {r.default for r in refs if r.default is not None}
        if len(defaults) > 1:
            warnings.append(name + ": conflicting defaults " + ", ".join(sorted(defaults)))
        if any(hint in name.upper() for hint in SECRET_HINTS) and defaults:
            warnings.append(name + ": secret-like name should not ship with a default value")
        if not any(r.source.endswith(".py") for r in refs) and any(r.source.endswith(".sh") for r in refs):
            pass
    return warnings
