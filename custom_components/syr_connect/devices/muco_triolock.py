"""Entity allowlist override for the muco_triolock model (SYR TRIO Lock Connect, dkv=506, getDFM=5).

Model type: Backwash filter with pressure reducer (DM) + leak protection (LS)

This is a POSITIVE list: only keys confirmed to be meaningful for this model
are listed, unlike the shared global allowlists of the platforms which have to
cover every supported model at once.

Derived from tests/fixtures/xml/SyrTrioLock_GetDeviceCollectionStatus.xml,
the first real-device capture for this model. This "Lock Connect" role
reports a shutoff valve (getAB=False/getVLV=20) and the full 8-slot
leak-protection-profile family populated with real distinct values
(getPA1/getPA2=True, getPN1="Anwesend"/getPN2="Abwesend", getPRF=1).
The microleakage-test config has genuinely populated values (getDBD=10,
getDMA=1, getDRP=2, getDTT="04:00" - a real formatted duration, not a zero
stub), so those are included too, along with setDEX (gated on getDSV
presence).

Deliberately NOT included:
- getCEL, getBAR, getCND: 0 in the fixture, and the official "Per-model
  validity" matrix (docs/syrconnect-protocol.md) explicitly marks CEL/BAR/
  CND as X (not available) for TRIO Lock specifically.
- getTYP: 0 in the fixture.
- getCNL: reported (10 in the JSON fixture), but the conductivity limit needs
  a conductivity sensor, which the matrix marks X (CND) for TRIO Lock.
- getT2: appears alone without its usual getT1/getLE/getUL siblings (the
  single-profile leak keys) - too little evidence to include alone.

The self-learning phase and the temporary deactivation (getTMP) are included
although the fixture reports no self-learning results and no getTMP: the
official API documentation lists both for TRIO Lock Connect, and other
roles of the same MultiController firmware report real self-learning results.

The paired floor sensors (getFSL) are included from the local JSON API: the JSON
fixture lists one paired SafeFloor, the XML fixture does not report the key.

If real-device testing shows any of the above (or other) keys are actually
used, move them into SENSOR_SUPPORTED_KEYS below.

The selects and switches were confirmed on a real SYR TRIO Lock Connect (firmware
MuCo V.2.24) through the local JSON API: every setting was changed with its set
command, read back and restored (see "Setters confirmed on a TRIO Lock Connect" in
docs/syrconnect-protocol.md). The settings of a leak protection profile only become
entities while the profile is active (getPAx). setDEX, which was offered before, got
HTTP 400 on that device while it was not connected to the water supply.

Deliberately NOT offered as select, switch or button:
- getBPB: the device does not know the command (HTTP 404).
- getPRN: follows the active profiles (getPAx) and cannot be set (HTTP 400).
- getPAx, getPNx: activating a profile and naming it works, but the profiles 3-8
  have to be activated in order and need a name; that is left to the SYR app.
- getRSE, getSSE: the device takes them, but the official validity matrix lists the
  backwash reminder for the RSA Connect only.
- setSLD: the tested device answered the documented value with HTTP 400. It was not
  connected to the water supply, so it is open whether it refuses the command only
  in that state.
"""

from . import SyrConnectDeviceProfile

SENSOR_SUPPORTED_KEYS = {
    # --- Connectivity ---
    "dst",
    # --- Valve & Flow ---
    "getAB",
    "getAVO",
    "getFLO",
    "getVLV",
    # --- Alarm / Notification / Warning ---
    "getALA",
    "getALM",
    "getALN",
    "getALW",
    "getNOT",
    "getWRN",
    # --- Pressure ---
    "getBAR2",
    # --- Voltage / Battery ---
    "getBAP",
    "getBAT",
    "getNET",
    # --- Water Consumption & Volume ---
    "getLTV",
    "getVOL",
    # --- Alarm Duration ---
    "getALD",
    # --- Self-Learning Phase ---
    "getSLE",
    "getSLF",
    "getSLO",
    "getSLP",
    "getSLT",
    "getSLV",
    "getSMF",
    "getSOF",
    # --- Microleakage Test ---
    "getDBD",
    "getDBT",
    "getDCM",
    "getDMA",
    "getDOM",
    "getDPL",
    "getDRP",
    "getDST",
    "getDSV",
    "getDTC",
    "getDTT",
    "getNPS",
    # --- Leak Protection (paired floor sensors; warning threshold; deactivation timer) ---
    "getFSL",
    "getLWT",
    "getTMP",
    # --- Leak Protection Profiles 1-8 ---
    "getPA1",
    "getPA2",
    "getPA3",
    "getPA4",
    "getPA5",
    "getPA6",
    "getPA7",
    "getPA8",
    "getPB1",
    "getPB2",
    "getPB3",
    "getPB4",
    "getPB5",
    "getPB6",
    "getPB7",
    "getPB8",
    "getPF1",
    "getPF2",
    "getPF3",
    "getPF4",
    "getPF5",
    "getPF6",
    "getPF7",
    "getPF8",
    "getPM1",
    "getPM2",
    "getPM3",
    "getPM4",
    "getPM5",
    "getPM6",
    "getPM7",
    "getPM8",
    "getPN1",
    "getPN2",
    "getPN3",
    "getPN4",
    "getPN5",
    "getPN6",
    "getPN7",
    "getPN8",
    "getPR1",
    "getPR2",
    "getPR3",
    "getPR4",
    "getPR5",
    "getPR6",
    "getPR7",
    "getPR8",
    "getPT1",
    "getPT2",
    "getPT3",
    "getPT4",
    "getPT5",
    "getPT6",
    "getPT7",
    "getPT8",
    "getPV1",
    "getPV2",
    "getPV3",
    "getPV4",
    "getPV5",
    "getPV6",
    "getPV7",
    "getPV8",
    "getPW1",
    "getPW2",
    "getPW3",
    "getPW4",
    "getPW5",
    "getPW6",
    "getPW7",
    "getPW8",
    "getPRF",
    "getPRN",
    # --- Filter ---
    "getFFM",
    # --- Display ---
    "getSRO",
    # --- Lock / Connection Centre ---
    "getNMS",
    "getNMT",
    "getNPT",
    # --- Device Status ---
    "getDFM",
    # --- Device Info & Diagnostics ---
    "getEGW",
    "getEIP",
    "getLNG",
    "getMAC1",
    "getMAC2",
    "getSRN",
    "getTMZ",
    "getVER",
    # --- Wi-Fi ---
    "getAPT",
    "getWFC",
    "getWFR",
    "getWFS",
    "getWGW",
    "getWIP",
}

# Settings confirmed on a real device (firmware MuCo V.2.24, local JSON API): each one
# was changed with its set command, read back and restored.
SELECT_SUPPORTED_KEYS = {
    # --- Leak Protection (active profile; temporary deactivation) ---
    "getPRF",
    "getTMP",
    # --- Leak Protection Profiles 1-8 (flow, return time, duration, volume) ---
    "getPF1",
    "getPF2",
    "getPF3",
    "getPF4",
    "getPF5",
    "getPF6",
    "getPF7",
    "getPF8",
    "getPR1",
    "getPR2",
    "getPR3",
    "getPR4",
    "getPR5",
    "getPR6",
    "getPR7",
    "getPR8",
    "getPT1",
    "getPT2",
    "getPT3",
    "getPT4",
    "getPT5",
    "getPT6",
    "getPT7",
    "getPT8",
    "getPV1",
    "getPV2",
    "getPV3",
    "getPV4",
    "getPV5",
    "getPV6",
    "getPV7",
    "getPV8",
    # --- Leak Protection Monitoring ---
    "getALD",
    "getLWT",
    "getNMT",
    "getNPT",
    # --- Microleakage Test ---
    "getDMA",
    "getDRP",
    "getDTT",
    # --- Display ---
    "getSRO",
}

SWITCH_SUPPORTED_KEYS = {
    # --- Buzzer / Floor Sensor ---
    "getBSA",
    "getBUZ",
    # --- Leak Protection Profiles 1-8 (buzzer, microleakage test, leak warning) ---
    "getPB1",
    "getPB2",
    "getPB3",
    "getPB4",
    "getPB5",
    "getPB6",
    "getPB7",
    "getPB8",
    "getPM1",
    "getPM2",
    "getPM3",
    "getPM4",
    "getPM5",
    "getPM6",
    "getPM7",
    "getPM8",
    "getPW1",
    "getPW2",
    "getPW3",
    "getPW4",
    "getPW5",
    "getPW6",
    "getPW7",
    "getPW8",
}

BINARY_SENSOR_SUPPORTED_KEYS = {
    "get71",
    "getBSA",
    "getBUZ",
    "getIDS",
    "getSFV",
    "getVTO",
}

# setDEX (microleakage test) gated on getDSV presence.
BUTTON_SUPPORTED_KEYS = {
    "setALA",
    "setNOT",
    "setWRN",
    "setDEX",
}

# getAB (valve shutoff control) kept - this model genuinely controls a valve.
VALVE_SUPPORTED_KEYS = {
    "getAB",
}


PROFILE = SyrConnectDeviceProfile(
    binary_sensor=BINARY_SENSOR_SUPPORTED_KEYS,
    button=BUTTON_SUPPORTED_KEYS,
    select=SELECT_SUPPORTED_KEYS,
    sensor=SENSOR_SUPPORTED_KEYS,
    switch=SWITCH_SUPPORTED_KEYS,
    valve=VALVE_SUPPORTED_KEYS,
)
