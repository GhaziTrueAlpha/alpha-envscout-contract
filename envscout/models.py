from dataclasses import dataclass, field


@dataclass
class EnvRef:
    name: str
    source: str
    line: int
    required: bool = True
    default: str | None = None


@dataclass
class ScanResult:
    refs: list[EnvRef] = field(default_factory=list)
    warnings: list[str] = field(default_factory=list)

    def by_name(self):
        grouped = {}
        for ref in self.refs:
            grouped.setdefault(ref.name, []).append(ref)
        return grouped
