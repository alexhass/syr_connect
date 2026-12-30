# Known issues — SYR JSON API

This document lists known deviations between the official SYR JSON API
documentation (<https://iotsyrpublicapi.z1.web.core.windows.net/#einleitung>)
and the behavior observed in real devices, the test fixtures in this
repository.

## Purpose

- Provide a concise, actionable reference of non-conformant device
  behavior that the integration must tolerate.
- Point maintainers and integrators to the code and tests that implement
  the necessary workarounds.

## Summary of major deviations

- **Missing `Content-Type: application/json` header:** Devices omit the `Content-Type` header and the `application/json` media type entirely; this is present across all devices and firmwares.
- **ADM login optional / 404 / NSC:** The `/set/ADM/(2)f` login endpoint is not implemented on all firmwares and may return HTTP 404 or the error code `NSC`.
- **Percent-encoding issues:** Some firmwares reject percent-encoded path segments (e.g., `%3A`) and expect literal characters.
- **Response key and URL path casing inconsistencies:** `set` response keys and `/set` path segment casing vary between devices and firmwares.
- **Data-type inconsistencies:** Identical fields may appear as numbers, strings, or booleans depending on firmware/version.
- **API error-code case-sensitivity:** Error codes `NSC`, `MIMA` and `ADM` are always uppercase, as documented by SYR; a value in another case (such as a Wi-Fi name `adm`) is an ordinary value.
- **`getLAR` is UTC on most devices, local time on the LEX:** see issue 5 in [known_issues_xml_api.md](known_issues_xml_api.md).
- **`getRTC` of the Trio DFR/LS is local time:** the Trio DFR/LS encodes local wall time as a UNIX timestamp; see issue 6 in [known_issues_xml_api.md](known_issues_xml_api.md).
- **Canonical response format (compact status-key):** Devices commonly return compact status-key responses (e.g. {"setABtrue":"OK"}) instead of the typed JSON shown in the official documentation; the integration operates on the compact device format at runtime and treats it as the canonical representation.
- **SafeTech+ pressure key:** The official documentation lists `getBAR2` for the SafeTech+; the devices report the pressure in `getBAR`.
- **All-in-One+ filling volumes:** The official documentation gives the filling volumes `getCFV` and `getLFV` and the last tapped volume `getLTV` in liters; the All-in-One+ reports them in milliliters. The cumulative refilled volume `getTRV` is in liters.
- **All-in-One+ reports `getCNF` twice:** The `/get/all` answer of the All-in-One+ contains the key `getCNF` twice; JSON objects should not repeat a key.
- **Optima T2 Dual reports `getAPT` and `getVER` twice:** The `/get/all` answer of the Optima T2 Dual (firmware `NSR.1.82`) contains the keys `getAPT` and `getVER` twice; JSON objects should not repeat a key.
- **TRIO Lock Connect reports errors as HTTP status:** The TRIO Lock Connect (firmware `MuCo V.2.24`) answers a value outside the allowed range with HTTP 400 instead of `MIMA`, an unknown command with HTTP 404 instead of `NSC` and a protected command with HTTP 401.
- **TRIO Lock Connect drops overlapping requests:** The web server of the TRIO Lock Connect (firmware `MuCo V.2.24`) cuts off the answers of requests that overlap and then refuses connections for about 12 seconds; under a longer load of a second client it stopped answering for about 9 minutes.

## Detailed deviations, impacts, and references

### 1. Missing `Content-Type` header

- Tentatively be considered a bug in current device firmware.
- Description: All SYR devices return JSON without the `Content-Type: application/json` header. Devices use non-standard header casing (for example `content-length` in lowercase).
- Rationale (IANA / RFC): Per the IANA media types registry, `application/json` is the registered media type for JSON; HTTP semantics (RFC 7231) require senders to advertise the media type via `Content-Type`, and the JSON specification (RFC 8259) associates JSON with `application/json`. Devices SHOULD send `Content-Type: application/json; charset=utf-8` to ensure correct parsing, caching, and security behavior.
- Impact: HTTP clients that enforce a `Content-Type` check can fail to parse valid JSON responses.
- Mitigation in this project:
  - The client reads the body as text (`read_response_text`, limited to 1 MB) and parses it with `json.loads()`, whatever the `Content-Type` says.
- Evidence / references:
  - Client: [custom_components/syr_connect/aiosyrconnect/json_api.py](custom_components/syr_connect/aiosyrconnect/json_api.py)

### 2. ADM login endpoint is optional (HTTP 404 or NSC)

- To be considered as a good design change in newer devices.
- Description: The legacy ADM login (`/set/ADM/(2)f`) is required by some older firmwares (SafeTech v4 / Pontos) but absent on all newer devices. Devices without this endpoint typically return HTTP 404. The NeoSoft firmware `NSR.1.82` answers HTTP 200 with `{"setADM(2)f": "ERROR: NSC"}` instead.
- Impact: Integrations must treat a 404 or an `NSC` from the login endpoint as "login not required" instead of failing initialization.
- Mitigation in this project:
  - `SyrConnectJsonAPI.login()` treats 404 and `NSC` (`ERROR: NSC`) as "login not required" and continues.
- Evidence / references:
  - Client: [custom_components/syr_connect/aiosyrconnect/json_api.py](custom_components/syr_connect/aiosyrconnect/json_api.py) (login handles 404 and NSC)
  - Tests: [tests/aiosyrconnect/test_json_api.py](tests/aiosyrconnect/test_json_api.py) (test_login_404_treated_as_not_required, test_login_nsc_treated_as_not_required)

### 3. Percent-encoding and literal special characters

- Tentatively be considered a bug in current firmware. Every webserver on this planet works this way except SYR devices.
- Description: Firmwares do not decode percent-encoded path components correctly. For example, `02:30` encoded as `02%3A30` may be rejected; the device expects the literal `:`.
- Impact: `set` requests must be sent with literal characters (no percent-encoding) to be accepted.
- Mitigation in this project:
  - The client sends all URL parts without percent-encoding (see `_construct_url` and `_build_set_url`).
- Quick reproduction (against a device):

```bash
# literal colon (required)
curl -i "http://localhost:5333/neosoft/set/RTM/02:30"

# percent-encoded (not accepted by firmwares)
curl -i "http://localhost:5333/neosoft/set/RTM/02%3A30"
```

### 4. `set` response key and URL path casing inconsistencies

- Tentatively be considered a bug in current firmware.
- Description: Devices are inconsistent in how they treat `set` commands and their responses:
  - **Response-key casing:** Neosoft devices return `set` response keys in lowercase (for example `{"setsv15":"OK"}`) while others return mixed/upper-case variants (for example `{"setSV15":"OK"}`).
  - **URL path casing:** Neosoft firmwares accept mixed-case path segments (e.g., `/set/SV/15`) while all other devices require lowercase paths (e.g., `/set/sv/15`).
- Impact: Sending the same logical command with different path casing can produce different response keys or cause the command to fail on devices that require lowercase. This breaks strict key matching and can cause higher-level logic to misinterpret results.
- Mitigation in this project: The client tolerates these inconsistencies by:
  - Normalizing `/set` path segments to lowercase when issuing commands to maximize compatibility.
  - Performing case-insensitive matching for `set` response keys (`_validate_set_response`).
- Examples:

```bash
# lowercase path -> Neosoft devices
curl -i "http://localhost:5333/neosoft/set/sv/15"  # -> {"setsv15":"OK"}

# mixed/upper-case path -> Neosoft devices
curl -i "http://localhost:5333/neosoft/set/SV/15"  # -> {"setSV15":"OK"}

# mixed/upper-case path -> all other devices (as documented)
curl -i "http://localhost:5333/trio/set/ab/false"  # -> {"setABtrue":"OK"}
```

- Evidence / references:
  - Client: [custom_components/syr_connect/aiosyrconnect/json_api.py](custom_components/syr_connect/aiosyrconnect/json_api.py)
  - Tests: [tests/aiosyrconnect/test_json_api.py](tests/aiosyrconnect/test_json_api.py)

### 5. Data-type inconsistencies

- Description: The same parameter can be delivered as different JSON types (number vs string) across devices and firmware versions. Examples include boolean-like values represented as the string `"true"`, and timestamps or counters delivered either as numbers or strings.
- Impact: Type-sensitive parsing or strict schemas can break; integrations should coerce and normalize types.
- Mitigation in this project: lookup what the device returns before setting.
  - Normalize to true/false internally.
  - Use "1/0" for older devices when sending set commands
  - Use "true/false" for newer devices when sending set commands
  - A boolean is always sent in lowercase (`/set/buz/true`), also when the device reports it as JSON `true` or the string `"True"` (`_set_device_status_single`).
- Evidence / references:
  - Fixtures: [tests/fixtures/json/SyrSafeTech_get_all.json](tests/fixtures/json/SyrSafeTech_get_all.json), [tests/fixtures/json/SyrNeoSoft2500_get_all.json](tests/fixtures/json/SyrNeoSoft2500_get_all.json)

### 6. API error code inconsistencies (HTTP 404)

- Tentatively be considered a bug in current firmware.
- Trio DFRLS devices models do not return an `"NSC"` value for unknown commands; instead the endpoint responds with HTTP 404 (Not Found). Impact: HTTP 404 causes the HTTP layer (`_execute_http_get`) to raise an HTTP/connection error instead of returning a JSON error code. Mitigation: callers should treat HTTP 404 from command endpoints as "no such command" where appropriate and handle it the same way as an `NSC` response.
- Mitigation in this project:
  - Catch and normalize to "no such command" if 404 is returned
- Evidence / references:
  - Client: [custom_components/syr_connect/aiosyrconnect/json_api.py](custom_components/syr_connect/aiosyrconnect/json_api.py) (`_execute_http_get()` HTTP 404 handling)
  - Tests: [tests/aiosyrconnect/test_json_api.py](tests/aiosyrconnect/test_json_api.py) (test_execute_http_get_404_error)

### 7. Documentation accuracy and misleading examples

- Tentatively be considered documentation defects.
- Description: The official SYR JSON API documentation contains incorrect or misleading examples. Implementers following the documented examples may expect typed JSON responses, but devices often reply with compact status keys. Example:

Documented for `GET /set/ab/true`:

```json
{"setAB": true}
```

Actual (expected) device response:

```json
{"setABtrue":"OK"}
```

Documented for `GET /set/pa3/true`:

```json
{"setPA3": true}
```

Actual (expected) device response:

```json
{"setPA3true":"OK"}
```

Documented for `GET /set/prf/2`:

```json
{"setPRF": 2}
```

Actual (expected) device response:

```json
{"setPRF2":"OK"}
```

- Impact: Relying on the documented shapes leads to parsing errors and incorrect client assumptions; the documentation is unreliable in multiple places.
- Mitigation in this project: The integration requires and expects the actual device response format — the compact status-key representation (e.g. {"setABtrue":"OK"}). The API documentation should be regarded as incorrect.
- Official incorrect documentation: [SYR JSON API documentation](https://iotsyrpublicapi.z1.web.core.windows.net/)

### 8. `getLAR` is UTC on most devices, local time on the LEX

- Description: In the local API captures `tests/fixtures/json/SyrNeoSoft2500_get_all.json` and `tests/fixtures/json/SanibelSoftwaterUNOA25_get_all.json`, `getLAR` (last regeneration) read as a UNIX timestamp in UTC matches the configured regeneration time (`getRTM`). See issue 5 in [known_issues_xml_api.md](known_issues_xml_api.md).
- Impact: see issue 5 in [known_issues_xml_api.md](known_issues_xml_api.md).
- Mitigation in this project: `_value_lar()` in `custom_components/syr_connect/sensor.py` reads the value as UTC, and as local time in the time zone of Home Assistant for the LEX Plus families, whose profiles set `local_time_timestamps`.

### 9. SafeTech+ reports the pressure in `getBAR`, not `getBAR2`

- Tentatively be considered a documentation defect.
- Description: The official per-model validity matrix marks `BAR2` as available and `BAR` as not available for the SafeTech+. The devices do the opposite: `getBAR` carries the pressure in mbar and `getBAR2` is `null` in the JSON API and empty in the XML API.
- Impact: Following the documentation, the SafeTech+ has no pressure sensor.
- Mitigation in this project: The SafeTech+ allowlist in `custom_components/syr_connect/devices/safetechplus.py` contains `getBAR` instead of `getBAR2`, and the matrix in [syrconnect-protocol.md](syrconnect-protocol.md) is corrected.
- Evidence / references:
  - Fixtures: [tests/fixtures/json/SyrSafeTechPlus_get_all.json](tests/fixtures/json/SyrSafeTechPlus_get_all.json), [tests/fixtures/xml/SyrSafeTechPlus_GetDeviceCollectionStatus.xml](tests/fixtures/xml/SyrSafeTechPlus_GetDeviceCollectionStatus.xml)

### 10. All-in-One+ reports the filling volumes and the last tapped volume in milliliters

- Tentatively be considered a documentation defect.
- Description: The official documentation gives the filling volumes `getCFV` (current filling volume) and `getLFV` (last refilled volume) in liters. The All-in-One+ (firmware `All-in-One+ V4.05`) reports them in milliliters, for example `getLFV` "6600" for a refill of 6.6 l, which took 159 s (`getLFT`). The cumulative refilled volume `getTRV` is in liters, as documented, for example "501" for 501 l. The last tapped volume `getLTV` is in milliliters too; SYR confirmed this for the All-in-One+, an older model that their current API documentation does not cover. The later MultiController filling controllers report liters.
- Impact: Read as liters, the All-in-One+ shows refills 1000 times too large.
- Mitigation in this project: The All-in-One+ signature in `custom_components/syr_connect/aiosyrconnect/model_detection.py` divides `getCFV` and `getLFV` by 1000 (`value_divisors`); `getTRV` is read as liters. `getLTV` is not offered, as the device does not report it in the fixtures.
- Evidence / references:
  - Report: [issue #64](https://github.com/alexhass/syr_connect/issues/64)
  - Confirmation of `getLTV` by SYR: [issue #64](https://github.com/alexhass/syr_connect/issues/64#issuecomment-6817416797)

### 11. All-in-One+ reports `getCNF` twice in `/get/all`

- Tentatively be considered a bug in current device firmware.
- Description: The `/get/all` answer of the All-in-One+ (firmware `All-in-One+ V4.05`) contains the key `getCNF` (conductivity factor) twice, once after `getLW2` and once after `getTMZ`, both times with the same value (for example "20" for the factor 2.0).
- Rationale (RFC): RFC 8259 says that the names within a JSON object SHOULD be unique; with duplicate names, the behavior of a parser is unpredictable. Many parsers keep the last value, others the first one or reject the answer.
- Impact: None while both values are equal. If the firmware ever reported two different values, the integration would silently use the last one.
- Mitigation in this project: None needed. The client parses the answer with `json.loads()` (`_execute_http_get`), which keeps the last value of a repeated key.
- Evidence / references:
  - Report: [issue #64](https://github.com/alexhass/syr_connect/issues/64)
  - Client: [custom_components/syr_connect/aiosyrconnect/json_api.py](custom_components/syr_connect/aiosyrconnect/json_api.py)
  - The anonymized fixture [tests/fixtures/json/SyrAllInOnePlus_get_all.json](tests/fixtures/json/SyrAllInOnePlus_get_all.json) contains `getCNF` only once.

### 12. Optima T2 Dual reports `getAPT` and `getVER` twice in `/get/all`

- Tentatively be considered a bug in current device firmware.
- Description: The `/get/all` answer of the Optima T2 Dual (firmware `NSR.1.82`) contains the keys `getAPT` and `getVER` (firmware version) twice, each time as two consecutive entries with the same value (`getAPT` 0, `getVER` "NSR.1.82").
- Rationale (RFC): RFC 8259 says that the names within a JSON object SHOULD be unique; with duplicate names, the behavior of a parser is unpredictable. Many parsers keep the last value, others the first one or reject the answer.
- Impact: None while both values are equal. If the firmware ever reported two different values, the integration would silently use the last one.
- Mitigation in this project: None needed. The client parses the answer with `json.loads()` (`_execute_http_get`), which keeps the last value of a repeated key.
- Evidence / references:
  - Client: [custom_components/syr_connect/aiosyrconnect/json_api.py](custom_components/syr_connect/aiosyrconnect/json_api.py)
  - Fixture: [tests/fixtures/json/OptimaT2Dual_get_all.json](tests/fixtures/json/OptimaT2Dual_get_all.json)

### 13. TRIO Lock Connect reports errors as HTTP status, not in the payload

- Tentatively be considered a bug in current device firmware.
- Description: The official documentation returns errors in the payload with HTTP 200: `NSC` for a command that does not exist and `MIMA` for a value outside the allowed range. The TRIO Lock Connect (firmware `MuCo V.2.24`) answers with an HTTP status and an empty body instead:
  - HTTP 404 for a command it does not know, for example `/get/bpb`, `/set/bpb/1` and the ADM login `/set/ADM/(2)f` (see issues 2 and 6).
  - HTTP 400 for a value outside the allowed range, for example `/set/pv1/9001` (documented range 0–9000), and for a command that cannot be used that way, for example `/set/prn/2` and `/get/fsa`. The documented commands `/set/dex/true` and `/set/sld/true` got HTTP 400 as well; the tested device was not connected to the water supply (0 bar), so it is open whether the device refuses them only in that state.
  - HTTP 401 for a command that needs a higher access level, for example `/get/t2` and `/get/71`. The device has no ADM login to get it (HTTP 404).
- Impact: A client that waits for `MIMA` or `NSC` in the payload never sees them; it gets an HTTP error.
- Mitigation in this project: None needed. `_execute_http_get()` raises `SyrConnectHTTPError` for every HTTP error, and the entities report it as a failed write, as they do for `MIMA`. The selects only offer values within the documented range.
- Evidence / references:
  - Tested on a real TRIO Lock Connect (firmware `MuCo V.2.24`), see "Setters confirmed on a TRIO Lock Connect" in [syrconnect-protocol.md](syrconnect-protocol.md).
  - Client: [custom_components/syr_connect/aiosyrconnect/json_api.py](custom_components/syr_connect/aiosyrconnect/json_api.py) (`_execute_http_get()`)

### 14. TRIO Lock Connect drops overlapping requests

- Tentatively be considered a bug in current device firmware.
- Description: The web server of the TRIO Lock Connect (firmware `MuCo V.2.24`) does not serve two requests at the same time. While requests were sent every 2.5 seconds in addition to the poll of `/get/all` every 60 seconds, the answer of a request broke off three times within 90 seconds: the device sent the header with the `content-length` and closed the connection before or within the body (for example 2068 of 3417 bytes of `/get/all`). After that, it refused every connection for about 12 seconds. The device did not restart (`getNMS` and `getNPS` kept counting), and no setting was lost. With 8 seconds between the additional requests it became rare, but single polls still failed: what matters is that two requests overlap, not how many are sent. After about half an hour of such requests, the body of one answer was the text `AT+CIPBSDCLOSE=` instead of the JSON, and the web server then answered nothing for about 9 minutes, while the device still answered pings. It recovered without a restart.
- Impact: A request that overlaps with the poll fails, and so does the poll. A set command whose answer is cut off was still applied by the device.
- Mitigation in this project: None needed. A failed poll keeps the previous values (see the deliberate decisions in `AGENTS.md`), the platforms send their commands one after another (`PARALLEL_UPDATES = 1`), and the smallest update interval of the local API is 10 seconds, as SYR recommends. A second client of the same device (a script, another integration) collides with the poll sooner or later.
- Evidence / references:
  - Tested on a real TRIO Lock Connect (firmware `MuCo V.2.24`).
  - Official API documentation, "Abfrageintervall": at least 10 seconds between two requests.

## Recommendations

- Treat device responses as potentially non-conformant and normalize as needed (coerce numeric/boolean/string differences).
- Accept missing or incorrect `Content-Type` headers when parsing JSON.
- Treat 404 from the ADM login endpoint as "login not required." Do not fail the setup.
- Always send `get` and `set` commands lowercase only.
- Use case-insensitive matching for `set` response keys.
- Treat 404 from other endpoints as "no such command". (Trio defect)
- Treat 400 from a set command as "value not accepted", like `MIMA`. (TRIO Lock defect)
- Keep at least 10 seconds between two requests to the same device and never send two at the same time.

## Quick reproduction checklist

```bash
# 1) ADM login (may return 200, 200 with NSC or 404 depending on firmware)
curl -i "http://localhost:5333/neosoft/set/ADM/(2)f"

# 2) Fetch all values
curl -i "http://localhost:5333/neosoft/get/all"

# 3) Fetch single value (missing key -> NSC)
curl -i "http://localhost:5333/neosoft/get/XYZ"

# 4) Set with literal special chars (required)
curl -i "http://localhost:5333/neosoft/set/RTM/02:30"

# 5) Fetch single value (missing key -> 404 http status code)
curl -i "http://localhost:5333/trio/get/XYZ"
```

## References

- Official API documentation: <https://iotsyrpublicapi.z1.web.core.windows.net/>
- Client code: [custom_components/syr_connect/aiosyrconnect/json_api.py](custom_components/syr_connect/aiosyrconnect/json_api.py)
- Tests: [tests/aiosyrconnect/test_json_api.py](tests/aiosyrconnect/test_json_api.py)
- Fixtures: [tests/fixtures/json/SyrSafeTech_get_all.json](tests/fixtures/json/SyrSafeTech_get_all.json), [tests/fixtures/json/SyrNeoSoft2500_get_all.json](tests/fixtures/json/SyrNeoSoft2500_get_all.json)
