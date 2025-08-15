from typing import Set

def parse_admins(raw: str | None) -> Set[str]:
    if not raw:
        return set()
    return {x.strip().lstrip('@') for x in raw.split(',') if x.strip()}
