"""Read-only bundled Alpha UI catalogs, independent of game language."""
from functools import lru_cache
from importlib.resources import files
import json
LANGUAGE_IDS=("en","ko","ja","zh-CN","zh-TW","fr","de","es-ES","it","ru","pl","cs","pt-BR","ko-x-project")
ALIASES={"english":"en","koreana":"ko"}
@lru_cache(maxsize=14)
def _catalog(language):
    if language not in LANGUAGE_IDS:
        return {}
    path=("User","ko2.json") if language=="ko-x-project" else ("Default",language+".json")
    try:
        data=json.loads(files("dd_viewer.frontend").joinpath("Languages",*path).read_text(encoding="utf-8"))
        if data["schema_version"]!=1 or data["language_id"]!=language or not isinstance(data["keys"],dict):
            return {}
        return data["keys"]
    except (OSError,ValueError,KeyError,TypeError):
        return {}
def ui_text(language,key):
    value=_catalog(ALIASES.get(language,language)).get(key)
    if isinstance(value,str) and value:
        return value
    value=_catalog("en").get(key)
    return value if isinstance(value,str) and value else key
