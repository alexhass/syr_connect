# export_iobroker_data.py - Command Reference

The ioBroker adapter [ioBroker.syrconnectapp](https://github.com/alexhass/ioBroker.syrconnectapp) has a JavaScript port of the library aiosyrconnect. Its logic is ported by hand; its device data comes from this project. The script writes the device data as JSON into a checkout of the adapter, so a new model, code, setting value or text is added once, here.

## Requirements

The script imports the integration and therefore needs the dependencies of the project's virtualenv (Home Assistant, `defusedxml`, `pycryptodomex`). Run it from the repository root with the virtualenv's Python and the path of the adapter checkout as the only argument:

```powershell
.venv\Scripts\python.exe scripts/export_iobroker_data.py ..\ioBroker.syrconnectapp
```

On Linux and macOS, or with the virtualenv activated:

```bash
python scripts/export_iobroker_data.py ../ioBroker.syrconnectapp
```

If a module is missing, the script names it and exits. If the path holds no `io-package.json`, the script exits without writing anything.

## Written Files

| File in the adapter | Content | Source in this project |
| ------ | ------ | ------ |
| `lib/syrconnect/data/protocol.json` | Cloud services, constants, code tables, setting values, value tables, commands | `aiosyrconnect/const.py`, `codes.py`, `units.py`, `settings.py`, `values.py`, `commands.py` |
| `lib/syrconnect/data/signatures.json` | Model signatures; code and unit tables are referenced by their name | `aiosyrconnect/model_detection.py` |
| `lib/data/datapoints.json` | Sensor descriptions and the global allowlists | `sensor.py`, `binary_sensor.py`, `select.py`, `switch.py`, `button.py`, `valve.py`, `update.py` |
| `lib/data/profiles.json` | Device profiles, written once per device file, and the profile of every model | `devices/*.py`, `models.py` |
| `lib/data/i18n.json` | Names and state texts of the entities in all languages | `translations/*.json` |
| `admin/jsonConfig.json` | Options of the app and model selection; the rest of the file stays unchanged | `aiosyrconnect/const.py`, `aiosyrconnect/model_detection.py` |

The translations cover `en`, `de`, `es`, `fr`, `it`, `nl`, `pl` and `pt`. ioBroker shows the English text for its other languages (`ru`, `uk`, `zh-cn`).

## When to Run It

After a change of one of the sources above: a new or changed model, device profile, code, setting value, sensor description or translation. Then, in the adapter:

1. Check the written changes with `git diff`.
2. Run `npm test`, `npm run lint` and `npm run check`.
3. Commit the written files together with the JavaScript that the change needs. New logic, such as a new value format or command, is ported to the adapter by hand.

The written files are not edited by hand in the adapter. An export without changes in this project leaves them unchanged.
