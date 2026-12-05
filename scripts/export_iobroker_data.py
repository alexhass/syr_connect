#!/usr/bin/env python3
"""Export the device knowledge as JSON for the ioBroker adapter ioBroker.syrconnectapp.

The adapter (https://github.com/alexhass/ioBroker.syrconnectapp) has a JavaScript port
of the library aiosyrconnect. The logic is ported by hand; the data is exported by this
script, so a new model, code, setting value or text is added once, here, and the adapter
gets it with the next export:

- the cloud services, constants, codes, settings and value tables of the library
- the model signatures of the library
- the descriptions of the sensors and the global allowlists of the integration
- the device profiles of the integration
- the names and state texts of the translations

Usage, from the root of this repository with the virtualenv of the project (the
integration imports Home Assistant):

    python scripts/export_iobroker_data.py ../ioBroker.syrconnectapp

Written files in the adapter:
- lib/syrconnect/data/protocol.json: services, constants, codes, settings, value tables
- lib/syrconnect/data/signatures.json: the model signatures
- lib/data/datapoints.json: data point descriptions and the global allowlists
- lib/data/profiles.json: the device profiles of the models
- lib/data/i18n.json: names and state texts of the data points in all languages
- admin/jsonConfig.json: the options of the service and model selection

Commit the written files in the adapter, after its tests pass.
"""

from dataclasses import fields
from enum import Enum
import json
from pathlib import Path
import sys
from typing import Any

# Make the custom_components package importable when running from the repository root
_REPO_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(_REPO_ROOT))

try:
    from custom_components.syr_connect import devices
    from custom_components.syr_connect.aiosyrconnect import (
        codes,
        commands,
        const,
        model_detection,
        settings,
        units,
        values,
    )
    from custom_components.syr_connect.aiosyrconnect.model_detection import (
        SyrConnectModelSignature,
    )
    from custom_components.syr_connect.binary_sensor import (
        _SYR_CONNECT_BINARY_SENSOR_SUPPORTED_KEYS,
        _SYR_CONNECT_BINARY_SENSOR_TYPES,
    )
    from custom_components.syr_connect.button import _SYR_CONNECT_BUTTON_TYPES
    from custom_components.syr_connect.models import _SYR_CONNECT_MODEL_PROFILES
    from custom_components.syr_connect.select import _SYR_CONNECT_SELECT_TYPES
    from custom_components.syr_connect.sensor import (
        _SYR_CONNECT_SENSOR_SUPPORTED_KEYS,
        _SYR_CONNECT_SENSOR_TYPES,
    )
    from custom_components.syr_connect.switch import _SYR_CONNECT_SWITCH_TYPES
    from custom_components.syr_connect.update import (
        _SYR_CONNECT_UPDATE_SUPPORTED_KEYS,
        _SYR_CONNECT_UPDATE_TYPES,
    )
    from custom_components.syr_connect.valve import _SYR_CONNECT_VALVE_TYPES
except ModuleNotFoundError as err:
    sys.exit(
        f"Missing module {err.name}: run the script with the Python of the virtualenv "
        "of this project (pip install -r requirements-dev.txt)"
    )

# Languages of ioBroker that the integration has translations for; ioBroker shows
# English for the others
_LANGUAGES = (
    "en",
    "de",
    "pt",
    "nl",
    "fr",
    "it",
    "es",
    "pl",
)
_TRANSLATIONS = _REPO_ROOT / "custom_components" / "syr_connect" / "translations"


def to_json(value: Any) -> Any:
    """Return a value of the Python sources in a form JSON can hold.

    Args:
        value: Value of a module of the integration.

    Returns:
        The value with enums as their value, sets as sorted lists and tuples as lists.
    """
    if isinstance(value, Enum):
        return value.value
    if isinstance(value, dict):
        return {str(key): to_json(item) for key, item in value.items()}
    if isinstance(value, (set, frozenset)):
        return sorted(to_json(item) for item in value)
    if isinstance(value, (list, tuple, range)):
        return [to_json(item) for item in value]
    return value


def camel(name: str) -> str:
    """Return a snake_case name in camelCase ("alarm_style_alm" -> "alarmStyleAlm").

    Args:
        name: Name in snake_case.

    Returns:
        The name in camelCase.
    """
    first, *rest = name.split("_")
    return first + "".join(part.title() for part in rest)


def write(adapter: Path, path: str, data: Any) -> None:
    """Write a JSON file in the format of the adapter (4 spaces, LF, final newline).

    Args:
        adapter: Root of the adapter checkout.
        path: Path of the file below the root.
        data: Content.
    """
    target = adapter / path
    target.parent.mkdir(parents=True, exist_ok=True)
    # The adapter keeps LF line endings; text mode would write CRLF on Windows
    target.write_text(
        json.dumps(data, indent=4, ensure_ascii=False) + "\n",
        encoding="utf-8",
        newline="\n",
    )
    print(f"wrote {path}")


def table_names(module: Any, prefix: str) -> dict[int, str]:
    """Return the names of the tables of a module by the id of the table object.

    Args:
        module: Module with the tables.
        prefix: Prefix of the names of the tables.

    Returns:
        The names by the id of the table.
    """
    return {
        id(value): name
        for name, value in vars(module).items()
        if name.startswith(prefix) and isinstance(value, dict)
    }


def export_protocol(adapter: Path) -> None:
    """Export the services, constants, codes, settings and value tables of the library.

    Args:
        adapter: Root of the adapter checkout.
    """
    data = {
        "services": {
            key: to_json(vars(service)) for key, service in const.API_SERVICES.items()
        },
        "xml": {
            "loginUrl": const.XML_LOGIN_URL,
            "deviceListUrl": const.XML_DEVICE_GET_LIST_URL,
            "deviceStatusUrl": const.XML_DEVICE_GET_STATUS_URL,
            "deviceSetStatusUrl": const.XML_DEVICE_SET_STATUS_URL,
            "deviceServicePath": const.XML_DEVICE_SERVICE_PATH,
            "secureKey": const.XML_SECURE_KEY,
            "secureVector": const.XML_SECURE_VECTOR,
            "checksumKey1": const.XML_CHECKSUM_KEY1,
            "checksumKey2": const.XML_CHECKSUM_KEY2,
            "client": {
                "osLanguage": const.CLIENT_OS_LANGUAGE,
                "osName": const.CLIENT_OS_NAME,
                "osVersion": const.CLIENT_OS_VERSION,
                "osModel": const.CLIENT_OS_MODEL,
                "bundleVersion": const.CLIENT_CF_BUNDLE_VERSION,
            },
        },
        "responseSizeMaximum": const.RESPONSE_SIZE_MAXIMUM,
        "jsonSessionTimeoutSeconds": int(const.JSON_SESSION_TIMEOUT.total_seconds()),
        "noCodeValues": to_json(codes.NO_CODE_VALUES),
        "codeTables": {
            name: to_json(value)
            for name, value in vars(codes).items()
            if name.split("_")[0] in ("ALA", "NOT", "WRN") and isinstance(value, dict)
        },
        "whuUnits": {
            name: to_json(value)
            for name, value in vars(units).items()
            if name.startswith("WHU_UNITS_")
        },
        "whuFactorsFromDh": to_json(units.WHU_FACTORS_FROM_DH),
        "settingValues": to_json(settings.SETTING_VALUES),
        "settingOffValues": to_json(settings.SETTING_OFF_VALUES),
        "settingUpperLimits": to_json(settings.SETTING_UPPER_LIMITS),
        "flushingTemperatureGap": settings.FLUSHING_TEMPERATURE_GAP,
        "flushingTemperatureRanges": to_json(settings.FLUSHING_TEMPERATURE_RANGES),
        "casValueMap": to_json(values.CAS_VALUE_MAP),
        "crsValueMap": to_json(values.CRS_VALUE_MAP),
        "t1ValueMap": to_json(values.T1_VALUE_MAP),
        "ulValueMap": to_json(values.UL_VALUE_MAP),
        "staValueMap": to_json(values.STA_VALUE_MAP),
        "cndPerDh": values.CND_PER_DH,
        "leakProtectionProfiles": to_json(values.LEAK_PROTECTION_PROFILES),
        "commandStatusKeys": to_json(commands.COMMAND_STATUS_KEYS),
        "jsonOnlyCommands": to_json(commands.JSON_ONLY_COMMANDS),
        "triggerCommands": to_json(commands.TRIGGER_COMMANDS),
    }
    write(adapter, "lib/syrconnect/data/protocol.json", data)


def export_signatures(adapter: Path) -> None:
    """Export the model signatures; code and unit tables are referenced by their name.

    Args:
        adapter: Root of the adapter checkout.
    """
    code_tables = table_names(codes, "")
    unit_tables = table_names(units, "WHU_UNITS_")
    signatures = []
    for signature in model_detection.MODEL_SIGNATURES:
        entry: dict[str, Any] = {}
        for field in fields(signature):
            value = getattr(signature, field.name)
            if (
                field.name in ("ala_codes", "not_codes", "wrn_codes")
                and value is not None
            ):
                value = code_tables[id(value)]
            elif field.name == "whu_units" and value is not None:
                value = unit_tables[id(value)]
            elif field.name == "statistics":
                value = [to_json(vars(statistic)) for statistic in value]
            elif field.name == "hardness_ranges":
                value = {
                    key: {str(code): list(limits) for code, limits in ranges.items()}
                    for key, ranges in value.items()
                }
            entry[camel(field.name)] = to_json(value)
        signatures.append(entry)
    write(adapter, "lib/syrconnect/data/signatures.json", signatures)


def handler_name(function: Any) -> str | None:
    """Return the name of a value handler without its prefix ("_value_ab" -> "ab").

    Args:
        function: Value handler of a sensor, or None.

    Returns:
        The name, or None without a handler.
    """
    if function is None:
        return None
    name: str = function.__name__
    return name.removeprefix("_value_")


def export_datapoints(adapter: Path) -> None:
    """Export the descriptions of the data points and the global allowlists.

    Args:
        adapter: Root of the adapter checkout.
    """
    sensors = {
        description.key: {
            "unit": to_json(description.native_unit_of_measurement),
            "deviceClass": to_json(description.device_class),
            "stateClass": to_json(description.state_class),
            "category": to_json(description.entity_category),
            "enabled": description.entity_registry_enabled_default,
            "precision": description.suggested_display_precision,
            "keepAsString": description.keep_as_string,
            "divideBy": description.divide_by,
            "multiplyBy": description.multiply_by,
            "hiddenWhen": description.hidden_when,
            "valueFn": handler_name(description.value_fn),
        }
        for description in _SYR_CONNECT_SENSOR_TYPES
    }
    binary_sensors = {
        description.key: {
            "deviceClass": to_json(description.device_class),
            "category": to_json(description.entity_category),
            "hiddenWhen": description.hidden_when,
            "isOnFn": description.is_on_fn.__name__ if description.is_on_fn else None,
        }
        for description in _SYR_CONNECT_BINARY_SENSOR_TYPES
    }
    data = {
        "sensor": sensors,
        "binarySensor": binary_sensors,
        "select": [d.key for d in _SYR_CONNECT_SELECT_TYPES],
        "switch": [d.key for d in _SYR_CONNECT_SWITCH_TYPES],
        "button": [d.key for d in _SYR_CONNECT_BUTTON_TYPES],
        "valve": [d.key for d in _SYR_CONNECT_VALVE_TYPES],
        "update": [d.key for d in _SYR_CONNECT_UPDATE_TYPES],
        # The global sensor allowlist already leaves out the keys that only a device
        # profile enables, so the adapter needs no list of them
        "allowlists": {
            "sensor": to_json(_SYR_CONNECT_SENSOR_SUPPORTED_KEYS),
            "binarySensor": to_json(_SYR_CONNECT_BINARY_SENSOR_SUPPORTED_KEYS),
            "update": to_json(_SYR_CONNECT_UPDATE_SUPPORTED_KEYS),
        },
    }
    write(adapter, "lib/data/datapoints.json", data)


def export_profiles(adapter: Path) -> None:
    """Export the device profiles and the profile of every model (null: none).

    Several models share one profile (rebrands of the same hardware), so the profiles
    are written once, by the name of their device file, and the models name them.

    Args:
        adapter: Root of the adapter checkout.
    """
    names = {
        id(module.PROFILE): name
        for name, module in vars(devices).items()
        if hasattr(module, "PROFILE") and name != "SyrConnectDeviceProfile"
    }
    profiles: dict[str, dict[str, Any]] = {}
    profile_names: dict[str, str | None] = {}
    for model, profile in _SYR_CONNECT_MODEL_PROFILES.items():
        if profile is None:
            profile_names[model] = None
            continue
        name = names[id(profile)]
        profile_names[model] = name
        profiles[name] = {
            camel(field.name): to_json(getattr(profile, field.name))
            for field in fields(profile)
        }
    write(
        adapter,
        "lib/data/profiles.json",
        {"profiles": dict(sorted(profiles.items())), "models": profile_names},
    )


def export_i18n(adapter: Path) -> None:
    """Export the names and state texts of the data points: platform -> key -> language.

    Args:
        adapter: Root of the adapter checkout.
    """
    translations = {
        lang: json.loads((_TRANSLATIONS / f"{lang}.json").read_text(encoding="utf-8"))
        for lang in _LANGUAGES
    }
    result: dict[str, dict[str, Any]] = {}
    for platform, entities in translations["en"]["entity"].items():
        target = result.setdefault(camel(platform), {})
        for key, entity in entities.items():
            item: dict[str, Any] = {"name": {}, "states": {}}
            for lang in _LANGUAGES:
                localized = (
                    translations[lang]["entity"].get(platform, {}).get(key, entity)
                )
                item["name"][lang] = localized.get("name", entity["name"])
                for state, text in entity.get("state", {}).items():
                    item["states"].setdefault(state, {})[lang] = localized.get(
                        "state", {}
                    ).get(state, text)
            if not item["states"]:
                del item["states"]
            target[key] = item
    write(adapter, "lib/data/i18n.json", result)


def model_label(signature: SyrConnectModelSignature) -> str:
    """Return the name of a model with its manufacturer, unless the name contains it.

    Args:
        signature: Signature of the model.

    Returns:
        The label of the model in the selection of the adapter.
    """
    if signature.manufacturer.lower() in signature.display_name.lower():
        return signature.display_name
    return f"{signature.manufacturer} {signature.display_name}"


def export_admin_options(adapter: Path) -> None:
    """Write the options of the service and the model selection into the admin UI.

    Only the options are replaced; the rest of admin/jsonConfig.json is maintained in
    the adapter.

    Args:
        adapter: Root of the adapter checkout.
    """
    path = "admin/jsonConfig.json"
    config = json.loads((adapter / path).read_text(encoding="utf-8"))
    items = config["items"]
    items["service"]["options"] = [
        {"label": service.display_name, "value": key}
        for key, service in const.API_SERVICES.items()
    ]
    local_models = sorted(
        (
            signature
            for signature in model_detection.MODEL_SIGNATURES
            if signature.base_path
        ),
        key=lambda signature: (signature.manufacturer, signature.display_name),
    )
    items["model"]["options"] = [
        {"label": model_label(signature), "value": signature.name}
        for signature in local_models
    ]
    write(adapter, path, config)


def main() -> None:
    """Export everything into the adapter checkout given as the only argument."""
    if len(sys.argv) != 2:
        sys.exit("usage: export_iobroker_data.py <path of the adapter checkout>")
    adapter = Path(sys.argv[1]).resolve()
    if not (adapter / "io-package.json").is_file():
        sys.exit(f"{adapter} is no checkout of the adapter (no io-package.json)")
    export_protocol(adapter)
    export_signatures(adapter)
    export_datapoints(adapter)
    export_profiles(adapter)
    export_i18n(adapter)
    export_admin_options(adapter)


if __name__ == "__main__":
    main()
