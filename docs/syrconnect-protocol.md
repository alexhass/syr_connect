# SYR Connect Protocol

The SYR water softening units of the LEX Plus series, e.g. LEX Plus 10 Connect or LEX Plus 10 S Connect, are sharing their status with the SYR Connect cloud and receiving commands and settings changes from it. The SYR Connect cloud can be either accessed through the [SYR Connect web interface](https://syrconnect.de/) or the [SYR App](https://www.syr.de/de/SYR_App).

The protocol between SYR water softening unit and SYR Connect cloud is partially reverse engineered through analyzing the exchanged messages. A LEX Plus 10 S Connect with firmware SLPS 1.7 was used for this analysis; later SLSP 1.9 was analyzed. Additionally, a LEX Plus 10 SL Connect was analyzed that contains an integrated leakage detection device, called Safeconnect.  

## Communication

The communication happens for firmware version 1.7 via http to syrconnect.consoft.de and connect.saocal.pl. Both domains seem to use the same protocol, but only the former seems to be used for the SYR Connect cloud. Both domains are resolved via DNS, which means the communication can easily be redirected by using a DNS server (either via DHCP or via static configuration) that resolves these domains to the desired server IP. With firmware version 1.9 https is used instead of http, but no certificate checking seems to happen. The
used domains changed to syrconnect.de and maintenance.syrconnect.de but the communication protocol is still the same.

The water softening unit is querying two webservices via the request method 'POST' and parameter 'xml':

- GetBasicCommands:  
  Full address (SLSP 1.7): syrconnect.consoft.de/WebServices/SyrConnectLimexWebService.asmx/GetBasicCommands  
  Full address (SLSP 1.9): syrconnect.de/WebServices/SyrConnectLimexWebService.asmx/GetBasicCommands  
  Alternative (SLSP 1.7): connect.saocal.pl/GetBasicCommands  
  Alternative (SLSP 1.9): maintenance.syrconnect.de/GetBasicCommands
- GetAllCommands:  
  Full address (SLSP 1.7): syrconnect.consoft.de/WebServices/SyrConnectLimexWebService.asmx/GetAllCommands  
  Full address (SLSP 1.9): syrconnect.de/WebServices/SyrConnectLimexWebService.asmx/GetAllCommands  
  Alternative (SLSP 1.7): connect.saocal.pl/GetAllCommands  
  Alternative (SLSP 1.9): maintenance.syrconnect.de/GetAllCommands

The water softening unit is asking the server in an interval of ~10s for new commands which are actually remote procedure calls from the server to the unit. The response to these commands is then sent from the unit to the server in the next request. The commands are either getter or setters for certain properties of the water softening unit.

The following shows a sample conversation between unit and server (confidential values like SRN and MAC have been replaced by dummy values):

### First request

The first request is to the web service GetBasicCommands which basically requests the unit to identify:

- Queried URL: <http://syrconnect.consoft.de/WebServices/SyrConnectLimexWebService.asmx/GetBasicCommands>
- POST-Parameters: *nothing*
- Server response:  

  ```xml
  <?xml version="1.0" encoding="utf-8"?>
  <sc version="1.0">
    <d>
      <c n="getSRN" v="" />
      <c n="getVER" v="" />
      <c n="getFIR" v="" />
      <c n="getTYP" v="" />
      <c n="getCNA" v="" />
    </d>
  </sc>
  ```

### Second Request

The second request is to the web service GetAllCommands and answers the previous request:

- Queried URL: <http://syrconnect.consoft.de/WebServices/SyrConnectLimexWebService.asmx/GetAllCommands>
- POST-Parameters 'xml' (url-encoded):

  ```xml
  <?xml version="1.0" encoding="utf-8"?>
  <sc version="1.0">
    <d>
      <c n="getSRN" v="123456789" />
      <c n="getVER" v="1.7" />
      <c n="getTYP" v="80" />
      <c n="getCNA" v="LEXplus10S" />
    </d>
  </sc>
  ```

- Server response:  

  ```xml
  <?xml version="1.0" encoding="utf-8"?>
  <sc version="1.0">
    <d>
      <c n="getSRN" v="" />
      <c n="getVER" v="" />
      <c n="getFIR" v="" />
      <c n="getTYP" v="" />
      <c n="getCNA" v="" />
      <c n="getALM" v="" />
      <c n="getCDE" v="" />
      <c n="getCS1" v="" />
      <c n="getCS2" v="" />
      <c n="getCS3" v="" />
      <c n="getCYN" v="" />
      <c n="getCYT" v="" />
      <c n="getDEN" v="" />
      <c n="getDGW" v="" />
      <c n="getDWF" v="" />
      <c n="getFCO" v="" />
      <c n="getFLO" v="" />
      <c n="getINR" v="" />
      <c n="getIPA" v="" />
      <c n="getIWH" v="" />
      <c n="getLAR" v="" />
      <c n="getMAC" v="" />
      <c n="getMAN" v="" />
      <c n="getNOR" v="" />
      <c n="getNOT" v="" />
      <c n="getOWH" v="" />
      <c n="getPRS" v="" />
      <c n="getPST" v="" />
      <c n="getRDO" v="" />
      <c n="getRES" v="" />
      <c n="getRG1" v="" />
      <c n="getRG2" v="" />
      <c n="getRG3" v="" />
      <c n="getRPD" v="" />
      <c n="getRPW" v="" />
      <c n="getRTH" v="" />
      <c n="getRTI" v="" />
      <c n="getRTM" v="" />
      <c n="getSCR" v="" />
      <c n="getSIR" v="" />
      <c n="getSRE" v="" />
      <c n="getSS1" v="" />
      <c n="getSS2" v="" />
      <c n="getSS3" v="" />
      <c n="getSTA" v="" />
      <c n="getSV1" v="" />
      <c n="getSV2" v="" />
      <c n="getSV3" v="" />
      <c n="getTOR" v="" />
      <c n="getVS1" v="" />
      <c n="getVS2" v="" />
      <c n="getVS3" v="" />
      <c n="getWHU" v="" />
    </d>
  </sc>
  ```

### Third and following requests

The third request and all following requests are also to GetAllCommands answering the previous requests:

- Queried URL: <http://syrconnect.consoft.de/WebServices/SyrConnectLimexWebService.asmx/GetAllCommands>
- POST-Parameters 'xml' (url-encoded):

  ```xml
  <?xml version="1.0" encoding="utf-8"?>
  <sc version="1.0">
    <d>
      <c n="getSRN" v="123456789" />
      <c n="getVER" v="1.7" />
      <c n="getTYP" v="80" />
      <c n="getCNA" v="LEXplus10S" />
      <c n="getALM" v="" />
      <c n="getCDE" v="010SCA19DF0917.01.024.1.1.0010" />
      <c n="getCS1" v="44" />
      <c n="getCS2" v="0" />
      <c n="getCS3" v="0" />
      <c n="getCYN" v="0" />
      <c n="getCYT" v="00:00" />
      <c n="getDEN" v="1" />
      <c n="getDGW" v="123.123.123.1" />
      <c n="getDWF" v="200" />
      <c n="getFCO" v="0" />
      <c n="getFIR" v="SLPS" />
      <c n="getFLO" v="0" />
      <c n="getHED" v="2" />
      <c n="getHEM" v="9" />
      <c n="getHEY" v="2023" />
      <c n="getHSD" v="2" />
      <c n="getHSM" v="9" />
      <c n="getHSY" v="0" />
      <c n="getIPH" v="" />
      <c n="getIWH" v="14" />
      <c n="getMAC" v="01:23:45:67:89:AB" />
      <c n="getMAN" v="Syr" />
      <c n="getNOT" v="" />
      <c n="getOWH" v="7" />
      <c n="getPA1" v="0" />
      <c n="getPA2" v="0" />
      <c n="getPA3" v="0" />
      <c n="getPRS" v="40" />
      <c n="getPST" v="1" />
      <c n="getRDO" v="90" />
      <c n="getRES" v="1392" />
      <c n="getRG1" v="0" />
      <c n="getRG2" v="0" />
      <c n="getRG3" v="0" />
      <c n="getRPD" v="4" />
      <c n="getRPW" v="0" />
      <c n="getRTH" v="16" />
      <c n="getRTI" v="00:00" />
      <c n="getRTM" v="0" />
      <c n="getSCR" v="0" />
      <c n="getSRE" v="0" />
      <c n="getSS1" v="3" />
      <c n="getSS2" v="0" />
      <c n="getSS3" v="0" />
      <c n="getSTA" v="" />
      <c n="getSV1" v="12" />
      <c n="getSV2" v="0" />
      <c n="getSV3" v="0" />
      <c n="getTOR" v="423" />
      <c n="getVAC" v="0" />
      <c n="getVS1" v="0" />
      <c n="getVS2" v="0" />
      <c n="getVS3" v="0" />
      <c n="getWHU" v="0" />
    </d>
  </sc>
  ```

- Server response:  

  ```xml
  <?xml version="1.0" encoding="utf-8"?>
  <sc version="1.0">
    <d>
      <c n="getSRN" v="" />
      <c n="getVER" v="" />
      <c n="getFIR" v="" />
      <c n="getTYP" v="" />
      <c n="getCNA" v="" />
      <c n="getALM" v="" />
      <c n="getCDE" v="" />
      <c n="getCS1" v="" />
      <c n="getCS2" v="" />
      <c n="getCS3" v="" />
      <c n="getCYN" v="" />
      <c n="getCYT" v="" />
      <c n="getDEN" v="" />
      <c n="getDGW" v="" />
      <c n="getDWF" v="" />
      <c n="getFCO" v="" />
      <c n="getFLO" v="" />
      <c n="getINR" v="" />
      <c n="getIPA" v="" />
      <c n="getIWH" v="" />
      <c n="getLAR" v="" />
      <c n="getMAC" v="" />
      <c n="getMAN" v="" />
      <c n="getNOR" v="" />
      <c n="getNOT" v="" />
      <c n="getOWH" v="" />
      <c n="getPRS" v="" />
      <c n="getPST" v="" />
      <c n="getRDO" v="" />
      <c n="getRES" v="" />
      <c n="getRG1" v="" />
      <c n="getRG2" v="" />
      <c n="getRG3" v="" />
      <c n="getRPD" v="" />
      <c n="getRPW" v="" />
      <c n="getRTH" v="" />
      <c n="getRTI" v="" />
      <c n="getRTM" v="" />
      <c n="getSCR" v="" />
      <c n="getSIR" v="" />
      <c n="getSRE" v="" />
      <c n="getSS1" v="" />
      <c n="getSS2" v="" />
      <c n="getSS3" v="" />
      <c n="getSTA" v="" />
      <c n="getSV1" v="" />
      <c n="getSV2" v="" />
      <c n="getSV3" v="" />
      <c n="getTOR" v="" />
      <c n="getVS1" v="" />
      <c n="getVS2" v="" />
      <c n="getVS3" v="" />
      <c n="getWHU" v="" />
    </d>
  </sc>
  ```

## Local JSON API

Newer devices also offer a local HTTP API, documented officially by SYR (see [Further information](#further-information)). The official documentation covers TRIO Lock, SafeTech Lock, AC 3200, AC 3228 and RSA (from firmware v.2.24), Trio DFR/LS and SafeTech+ (from v.134), NeoSoft 2500 (from v1.026) and NeoSoft 5000 (from v1.060).

- Requests: `http://{IP}:5333/{device name}/get/{command}` reads a value, `http://{IP}:5333/{device name}/set/{command}/{value}` writes one. The command is written in lowercase, e.g. `/get/vlv`.
- Device name: `trio` for TRIO Lock, SafeTech Lock, AC 3200, AC 3228, RSA, Trio DFR/LS and SafeTech+; `neosoft` for NeoSoft 2500/5000. Older devices use other names, e.g. `safe-tec` for the SafeTech.
- Responses are JSON and repeat the request, e.g. `{"getVLV": 10}` or `{"setPRF2": "OK"}`.
- Clear commands have no value: `http://{IP}:5333/{device name}/clr/{command}`, e.g. `/clr/ala`. A set command that resets a code takes the decimal `255`, see [Resetting alarms, notifications and warnings](#resetting-alarms-notifications-and-warnings).
- Errors are returned in the payload, not as HTTP status: `NSC` = the command does not exist (e.g. `{"setADM": "ERROR: NSC"}`), `MIMA` = the value is outside the allowed range.
- SYR recommends at least 10 seconds between two requests.

## Device types

### deviceKinds (dk)

- Subtype: "sbt" attribute is visible in XML
- `alarm_clear_via_set` (alarmClearViaSet) and `alarm_style_alm` (alarmStyleAlm) choose the command that resets an alarm, see [Resetting alarms, notifications and warnings](#resetting-alarms-notifications-and-warnings)

| dk | Device name | Subtype (sbt) | Notes |
| --- | --- | --- | --- |
| 1 | Safe-T stand-alone | | |
| 2 | Safe-T Master | | |
| 3 | Safe-T Slave | | |
| 4 | Hygiene module | | dkv 5, 11, 15 (Safe-T Hygiene module); not a Safe-T Slave, the in-wall Safe-T Slave (dkv 4) is dk 3 |
| 5 | Safe-T Communication module | | |
| 20 | HVA | | |
| 25 | Inliner-HWA 3300 | | |
| 40 | Limex | 1=Limex 10<br>2=Limex 20<br>3=Limex 30 | alarm_style_alm (alarmStyleAlm) |
| 60 | Hygiene module | | |
| 61 | Hygiene module | | |
| 62 | Hygiene module | | |
| 63 | Hygiene module | | |
| 80 | LEX Plus 10 | 2=LEX Plus 10 S<br>3=LEX 10 (?)<br>4=LEX 20 (?)<br>5=LEX 30 (?)<br>6=R+F Ion One Connect<br>7=LEX Plus 10 SL | alarm_style_alm (alarmStyleAlm) |
| 100 | CONTROLICmini | | |
| 120 | SafeFloor | | |
| 122 | SafeFloor | | |
| 140 | SafeTech | | |
| 141 | SafeTech | | |
| 142 | SafeTech+ | | |
| 145 | SafeTech | | |
| 160 | All-in-One+ | | |
| 180 | HygBox | | |
| 190 | Dosing Pump | | |
| 1100 | Trio LS | | alarm_clear_via_set (alarmClearViaSet) |
| 1110 | concept 200 Wechselfilter | | alarm_clear_via_set (alarmClearViaSet) |
| 1111 | Optima T Wechselfilter | | alarm_clear_via_set (alarmClearViaSet) |
| 1112 | SafeTech+ | | alarm_clear_via_set (alarmClearViaSet) |
| 1113 | Trio DFR LS | | alarm_clear_via_set (alarmClearViaSet) |
| 1200 | NeoSoft | | alarm_clear_via_set (alarmClearViaSet) |
| 1206 | NeoSoft Single | | alarm_clear_via_set (alarmClearViaSet) |
| 1207 | comfort-Enthärtungsanlage Softwater Uno | | alarm_clear_via_set (alarmClearViaSet) |
| 1208 | concept Einzelenthärtungsanlage | | alarm_clear_via_set (alarmClearViaSet) |
| 1209 | Optima Einzelenthärtungsanlage | | alarm_clear_via_set (alarmClearViaSet) |
| 1210 | concept 200 Doppelenthärtungsanlage | | alarm_clear_via_set (alarmClearViaSet) |
| 1211 | Optima T2.2 Doppelenthärtungsanlage | | alarm_clear_via_set (alarmClearViaSet) |
| 1212 | comfort-Enthärtungsanlage Softwater Duo | | alarm_clear_via_set (alarmClearViaSet) |
| 1213 | Optima Doppelenthärtungsanlage | | alarm_clear_via_set (alarmClearViaSet) |
| 1214 | CLEAR PRO SOFT TWIN CONEL | | alarm_clear_via_set (alarmClearViaSet) |
| 1215 | CLEAR PRO SOFT CONEL | | alarm_clear_via_set (alarmClearViaSet) |
| 1216 | concept Doppelenthärtungsanlage | | alarm_clear_via_set (alarmClearViaSet) |
| 1217 | Ditech Doppelenthärtungsanlage | | alarm_clear_via_set (alarmClearViaSet) |
| 1218 | TAKE Doppelenthärtungsanlage | | alarm_clear_via_set (alarmClearViaSet) |
| 1219 | Ditech Einzelenthärtungsanlage | | alarm_clear_via_set (alarmClearViaSet) |
| 1220 | TAKE Einzelenthärtungsanlage | | alarm_clear_via_set (alarmClearViaSet) |
| 1221 | NeoSoft Lock Connect II | | alarm_clear_via_set (alarmClearViaSet) |
| 1222 | NeoSoft Lock Connect I | | alarm_clear_via_set (alarmClearViaSet) |
| 1500 | MultiController | | alarm_clear_via_set (alarmClearViaSet), subtypeAttr=dfm |
| 1501 | MultiController (comfort) | | alarm_clear_via_set (alarmClearViaSet), subtypeAttr=dfm |
| 1502 | Ditech Multicontroller | | alarm_clear_via_set (alarmClearViaSet), subtypeAttr=dfm |
| 1503 | TAKE Multicontroller | | alarm_clear_via_set (alarmClearViaSet), subtypeAttr=dfm |
| 1504 | concept Multicontroller | | alarm_clear_via_set (alarmClearViaSet), subtypeAttr=dfm |
| 1505 | Optima Multicontroller | | alarm_clear_via_set (alarmClearViaSet), subtypeAttr=dfm |
| 1506 | SYR MultiController | | alarm_clear_via_set (alarmClearViaSet), subtypeAttr=dfm |

### deviceKindVersions (dkv) — SRN-Prefix = dkv-Number

- "dkv" value seems to be the serial prefix of newer devices.
- RSA = Rückspülautomatik
- DM = Druckminderer
- LS = Leckageschutz
- DFM = role of a MultiController (`getDFM`). With DFM 1 (Leckageschutz) `getFFM` is also read: 1 = Rückspülfilter, 2 = Wechselfilter, 3 = kein Filter.
- DFR = Druckminderer mit Rückspülfilter

| dkv | Device name | Brand | Brand product name | Notes |
| --- | --- | --- | --- | --- |
| 2 | Safe-T leakage detector unit – Primary unit | | | |
| 3 | Safe-T leakage detector unit – Secondary unit (front-wall mounted) | | | |
| 4 | Safe-T leakage detector unit – Secondary unit (in-wall mounted) | | | ref=3 |
| 5 | Safe-T Hygiene module (front-wall installation) | | | |
| 6 | Safe-T – stand-alone – leakage detector unit | | | |
| 10 | Safe-T Secondary unit Dual module | | | ref=3, inCollectionAmount=2 |
| 11 | Safe-T Hygiene module (in-wall installation) | | | only a name in the app, no entry in its device list |
| 12 | Safe-T – Communication module | | | |
| 13 | Safe-T Dual leakage detector unit | | | inCollectionAmount=2 |
| 14 | Safe-T Triple leakage detector unit | | | inCollectionAmount=3 |
| 15 | Safe-T Hygiene module | | | |
| 16 | Limex | | | sbt:<br>1=Limex 10<br>2=Limex 20<br>3=Limex 30<br>5–12=Doppel-Pendelanlagen XL<br>14=Limex T2 |
| 17 | Safe-T Master Dual | | | ref=13 |
| 18 | Safe-T Master Triple | | | ref=14 |
| 19 | HVA | | | |
| 20 | HVA | | | ref=19 |
| 21 | Hygiene module cold | | | |
| 22 | Hygiene module hot | | | |
| 23 | Hygiene module hot and cold | | | |
| 24 | Hygiene module cold and hot | | | |
| 25 | LEX Plus | | | sbt:<br>1=LEX Plus 10<br>2=LEX Plus 10 S<br>3=1500-00-010<br>4=1500-00-020<br>5=1500-00-030<br>6=1500-01-611<br>7=LEX Plus 10 SL |
| 26 | Inliner-HWA 3300 | | | |
| 27 | CONTROLICmini | | | |
| 34 | SafeFloor | | | WiFi-AP: `Floorsensor[…]` |
| 35 | SafeTech | | | WiFi-AP: `Safe-Tec[…]` |
| 36 | All-in-One+ | | | WiFi-AP: `All-in-One+[…]` |
| 37 | HygBox | | | WiFi-AP: `HygBox[…]` |
| 38 | SafeTech (Polygonvatro) | | | ref=35 |
| 39 | SafeTech+ | | | ref=35 |
| 42 | SafeTech (RWC) | Reliance Valves | MultiSafe Leak Detector Control Valve | ref=35 |
| 43 | SafeFloor (RWC) | Reliance Valves | MultiSafe Floor Leak Sensor | ref=34 |
| 44 | Dosing Pump | | | WiFi-AP: `DosingPump[…]` |
| 100 | Trio LS | | | Azure, WiFi-AP: `SYR` |
| 110 | concept 200 Wechselfilter | | | ref=100 |
| 111 | Optima T Wechselfilter | | | ref=100 |
| 112 | SafeTech+ | | | Azure, WiFi-AP: `SYR` |
| 113 | Trio DFR LS | | | Azure, ref=100 |
| 200 | NeoSoft | SYR | NeoSoft 5000 Connect | Azure |
| 206 | NeoSoft Single | SYR | NeoSoft 2500 Connect | ref=200; product number 2500.00.000 |
| 207 | comfort-Enthärtungsanlage Softwater Uno | Sanibel | Softwater UNO A25 | ref=200 |
| 208 | concept Einzelenthärtungsanlage | | | ref=200 |
| 209 | Optima Einzelenthärtungsanlage | | | ref=200 |
| 210 | concept 200 Doppelenthärtungsanlage | | | ref=200 |
| 211 | Optima T2.2 Doppelenthärtungsanlage | | | ref=200 |
| 212 | comfort-Enthärtungsanlage Softwater Duo | Sanibel | Softwater DUO A25 | ref=200 |
| 213 | Optima Doppelenthärtungsanlage | | | ref=200 |
| 214 | CLEAR PRO SOFT TWIN CONEL | CONEL | CLEAR PRO SOFT TWIN | ref=200 |
| 215 | CLEAR PRO SOFT CONEL | CONEL | CLEAR PRO SOFT | ref=200 |
| 216 | concept Doppelenthärtungsanlage | | | ref=200 |
| 217 | Ditech Doppelenthärtungsanlage | | | ref=200 |
| 218 | TAKE Doppelenthärtungsanlage | | | ref=200 |
| 219 | Ditech Einzelenthärtungsanlage | | | ref=200 |
| 220 | TAKE Einzelenthärtungsanlage | | | ref=200 |
| 221 | NeoSoft Lock Connect II | | | ref=200 |
| 222 | NeoSoft Lock Connect I | | | ref=200 |
| 500 | MultiController (CONEL) | CONEL | | Azure, WiFi-AP: `SYR`;<br>DFM<br>1=Leckageschutz<br>2=Anschlusscenter<br>3=All-in-One<br>4=RSA |
| 501 | MultiController (GSH) | Sanibel | | ref=500;<br>DFM:<br>1=Leckageschutz<br>2=Anschlusscenter<br>4=RSA |
| 502 | Ditech Multicontroller | Ditech | | ref=500;<br>DFM:<br>1=Leckageschutz<br>2=Anschlusscenter<br>4=RSA<br>5=Rückspülfilter mit DM+LS |
| 503 | TAKE Multicontroller | TAKE | | ref=500;<br>DFM: analog 502 |
| 504 | concept Multicontroller | concept | | ref=500;<br>DFM: analog 502, but<br>5=Trio mit LS |
| 505 | Optima Multicontroller | Optima | | ref=500;<br>DFM: analog 502, but<br>5=Trio mit LS |
| 506 | SYR MultiController | | | ref=500;<br>DFM:<br>1=SafeTech Lock Connect<br>2=AC 3200 Connect<br>3=AC All-in-One 3228<br>4=RSA Connect<br>5=TRIO Lock Connect |

### WiFi-APs

Note: A `dkv` entry with `ref=XX` refers to `dkv` `XX` and uses the same Wi-Fi access point. The table below lists the known Wi-Fi access points and also includes the referencing `dkv` IDs.

| dkv | Device name | WiFi-AP |
| --- | --- | --- |
| 34 | SafeFloor | Floorsensor[…] |
| 43 | SafeFloor (RWC) (ref=34) | Floorsensor[…] |
| 35 | SafeTech | Safe-Tec[…] |
| 38 | SafeTech (Polygonvatro) (ref=35) | Safe-Tec[…] |
| 39 | SafeTech+ (ref=35) | Safe-Tec[…] |
| 42 | SafeTech (RWC) (ref=35) | Safe-Tec[…] |
| 36 | All-in-One+ | All-in-One+[…] |
| 37 | HygBox | HygBox[…] |
| 44 | Dosing Pump | DosingPump[…] |
| 100 | Trio LS | SYR |
| 110 | concept 200 Wechselfilter (ref=100) | SYR |
| 111 | Optima T Wechselfilter (ref=100) | SYR |
| 113 | Trio DFR LS (ref=100) | SYR |
| 112 | SafeTech+ | SYR |
| 500 | MultiController (CONEL) | SYR |
| 501 | MultiController (GSH) (ref=500) | SYR |
| 502 | Ditech Multicontroller (ref=500) | SYR |
| 503 | TAKE Multicontroller (ref=500) | SYR |
| 504 | concept Multicontroller (ref=500) | SYR |
| 505 | Optima Multicontroller (ref=500) | SYR |
| 506 | SYR MultiController (ref=500) | SYR |

## Command attribute: `v` (value) and `s` (shadow/pending value)

Every `<c>` element carries a `v` attribute (last confirmed device value) and an optional `s` attribute (shadow/pending value set by the server but not yet applied by the device).

- **`v`** – authoritative when no pending change exists.
- **`s`** – present while a desired value has been pushed but not yet acknowledged. The integration always prefers `s` over `v` so the UI immediately reflects the intended state.

```xml
<!-- pending change: server wants 95, device still uses 100 -->
<c n="getMXH" v="100" s="95" />

<!-- after device confirms: s disappears -->
<c n="getMXH" v="95" />
```

**Battery-powered devices (SafeFloor):** `getBMP` defaults to 43200 s (12 h), so `s` can persist for up to 12 hours — this is expected, not an error.

**Actuator properties (`getAB` / `setAB`):** valve travel takes ~60–120 s; `s` bridges that window to avoid a state flicker in the UI.

```xml
<!-- valve command sent, not yet confirmed -->
<c n="getAB" v="false" s="true" />
<!-- close valve command sent, not yet confirmed -->
<c n="getAB" v="1" s="2" />
<!-- open valve command sent, not yet confirmed -->
<c n="getAB" v="2" s="1" />
```

## Getters and Setters

All known properties have 2-character names, e.g. XY or 3-character names, e.g. XYZ. The SYR Connect cloud can either call "getXYZ" to receive the property value during the next request, or it can call "setXYZ" with an appropriate value. Currently, most analysis focused on the getters. In is currently unknown if for each getter also a setter is working. If setters have been found to work, they are listed in below tables.

The column "Access level" names the level a command requires on the local JSON API of devices with dk < 1100: USER, SERVICE or FACTORY (see [Access levels](#access-levels)). When the getter and the setter differ, both are listed in the order of the property, e.g. "USER / FACTORY" for "getTSD / setTSD". An empty cell or "?" means the level is unknown.

The column "Default" names the factory default as raw value. It applies to the SafeTech; other models may use other defaults. An empty cell means the default is unknown or the property is a measured value.

### Basic Device data

This data is used to "register" the device in the SYR Connect cloud via GetBasicCommands.

| Property | Example | Unit | Access level | Default | Description |
| --- | --- | --- | --- | --- | --- |
| getCNA | "LEXplus10S" | | | | Name of device. Known values: "LEXplus10", "LEXplus10S", "LEXplus10SL" |
| getSRN | "123456789" | | USER | | Serial number of the device. Used to identify the unit in the SYR Connect cloud |
| getTYP / setTYP | "80" | | USER / FACTORY | 140 | Type of device. See "dk" values in "deviceKinds" table. Devices may return empty string "" or "0" in XML, but values are correct in JSON format. See fixtures for examples. SafeTech: range 1–255, 0 = return to the default value; not changeable with the default settings |
| getVER | "1.7" | | USER | | Firmware version |

### Further Device data

Some further data about the device

| Property | Example | Unit | Access level | Default | Description |
| --- | --- | --- | --- | --- | --- |
| getCDE | "010SCA19DF0917.01.024.1.1.0010" | | | | *unknown constant (some kind of device identifier?)* |
| getCFW | "176" | | | | Connected firmware component version (Trio DFR/LS, Sanibel) |
| getCNO | "XXXXXXXXXXXXXXXX" | | USER | | Code number (16 characters) printed on a label on the device; it registers the device to a SYR Connect account (Safe-T+, LEXplus10SL, SafeFloor, SafeTech). Deliberately not exposed by the integration and redacted in diagnostics |
| getDAT | "1694635165" | | | | Current time as UNIX timestamp (seconds since 1.1.1970) |
| getDKI / setDKI | "35" | | USER / FACTORY | 35 | Device kind ID. Range: 1–255, 0 = return to the default value; not changeable with the default settings. Possibly the dkv (see "deviceKindVersions" table), as the SafeTech default 35 matches its dkv. Not confirmed: a SafeTech V4 capture (`getVER` "Safe-Tech V4.08", `getTYP` 140) reports 36, although dkv 36 is the All-in-One+. So either getDKI is not the dkv, or the device or the capture is wrong. The SafeTech V4 is treated as dkv 35 |
| getENV | "PROD" | | | | Deployment environment identifier (Trio DFR/LS, NeoSoft, Sanibel) |
| getFFM | "1" | | | | Filter type, for display only. Read it, never set it: 0 = not defined, 1 = backwash filter, 2 = replaceable filter, 3 = no filter (issue #23) |
| getFIR | "SLPS" | | | | Firmware name. Used to find the correct firmware file during firmware update |
| getFRN | "A25032111217" | | | | Factory reference number (NeoSoft, Sanibel). Possibly "A" + production date (YYMMDD) + 5 digits: all known values contain a valid date ("A25032111217" = 2025-03-21). Not confirmed |
| getHWV | "V1"<br>"35" | | USER | | Hardware version variant (NeoSoft 2500/5000, SafeTech, SafeTech+). SafeTech: version without dot, e.g. 35 = v3.5 |
| getIDS / setIDS | "1"<br>"True" | | USER / SERVICE | 1 | Automatic daylight saving time: 0/False = disabled, 1/True = enabled |
| getLAN | "1" | | | | Language of the UI (0=English, 1=German, 3=Spanish) |
| getMAN | "Syr" | | | | Manufacturer |
| getRTC / setRTC | "1775055037" | | USER / SERVICE | | Device RTC as UNIX timestamp (NeoSoft, Sanibel, SafeTech). UTC or local time depending on the device: UTC on NeoSoft and Floorsensor, local time on Trio DFR/LS, see issues 5 and 6 in [known_issues_xml_api.md](known_issues_xml_api.md). Not shown as an entity: the value changes with every poll. See also getDAT |
| getRURL | `"https://storageiotsyr.blob..."` | | | | Firmware update resource URL (NeoSoft, Sanibel) |
| getSFV | "0"<br>"False" | | USER | | Firmware check, done at startup and every 6 hours. dk < 1100: 0 = no new firmware, 1 = new firmware available. dk ≥ 1100: False = no new firmware, True = new firmware available |
| getSRH | "23.08.2025" | | | | Next semi-annual maintenance date, format dd.mm.yyyy (NeoSoft) |
| getSRV | "14.02.2027" | | USER | | Next annual maintenance date. Empty string means no scheduled maintenance (Trio DFR/LS, NeoSoft, Sanibel) |
| getTMZ / setTMZ | "4" | 1/4 h | USER / SERVICE | 4 | Time zone as UTC offset in quarter hours. Range: -44–48 (UTC-11:00 to UTC+12:00 in steps of 15 minutes), default 4 = UTC+01:00. Conversion: offset = value × 15 minutes, e.g. 4 -> UTC+01:00, 22 -> UTC+05:30 (India), -14 -> UTC-03:30 (Newfoundland). Daylight saving time is handled separately by getIDS |
| setUPG | "" | | SERVICE | | Triggers a firmware update (write-only). The device must be connected to the internet via Wi-Fi. Identical implementation shared by 8 device base classes: SafeTech, SafeFloor, LEX Plus, All-in-One+, MultiController, HygBox, Dosing Pump and Trio LS. Same command in JSON and XML. Always sent with an empty value (`setUPG=""`). |
| getVER2 | "2.4.2.0_4.3.2_2.4.6" | | | | Combined multi-component firmware version string (Trio DFR/LS, Sanibel). See also getVER |

### Device Status

| Property | Example | Unit | Access level | Default | Description |
| --- | --- | --- | --- | --- | --- |
| getALA | "" | | USER | | Current alarm code. Each device family has its own codes, see [Alarm codes (getALA) — common table](#alarm-codes-getala--common-table) and the tables of the families below. FF = no alarm |
| setALA | "255"<br>"161" | | SERVICE | | 255 = acknowledges the current alarm (official API; the value is decimal, getALA returns hexadecimal). The cloud (XML API) takes the acknowledgment as hexadecimal "FF". SafeTech: 161–172 = sets alarm A1–AC (write-only) |
| clrALA | "" | | SERVICE | | Clears the current alarm and opens the valve (write-only) |
| getALH | "2026-02-07 17:41:10:A0..." | | USER | 10 | Alarm history log — multiline, one timestamped entry per line (NeoSoft, Sanibel). SafeTech: the last 0–100 entries as CSV; the number of entries is passed as value |
| setALH | "1" | | USER | | Requests sending the alarm history, starting at the given UNIX timestamp; 1 = the whole history (write-only) |
| getALM | "" | | SERVICE | | Alarm code (e.g. `NoSalt`, `LowSalt`), a human readable message can be received via getSTA()<br>Newer systems show list of last 8 error codes. Alarm memory (SafeTech): the last eight alarms, `->` before the current alarm, FF = empty slot, e.g. "Alarms:->A4 A4 AF AF A3 AF A3 AF" |
| clrALM | "" | | SERVICE | | Clears the alarm memory (eight alarms) (write-only) |
| getDEN | "1" | | | | Device enabled/disabled flag (1 = enabled, 0 = disabled) |
| getLOCK | "False" | | | | Shut-off lock during a filter change: True = a filter change of a replaceable filter is running, and the shut-off is locked so that it cannot be moved. Read it for display only, never set it (issue #23). Reported by Trio DFR/LS and SafeTech |
| setNOT | "255" | | | | 255 = acknowledges the current notification; the cloud (XML API) takes "FF" (write-only) |
| getNOT | "" | | | | Current notification code, see [Notification codes (getNOT) — common table](#notification-codes-getnot--common-table) |
| getSTA | "Bitte Salz nachfüllen"<br>"Płukanie wsteczne"<br>"Płukanie regenerantem"<br>"Płukanie wolne"<br>"Płukanie szybkie"<br>"Napełnianie" | | | | Status messages of the regeneration, in this case in German: "Please refill salt". Polish strings are not localized.<br>Newer models (Syr AC 3200, AC 3228 / SYR MultiController) report this as an integer instead: 0 = Standby, 1 = Initial filling, 2 = Automatic filling, 3 = Manual filling. |
| setWRN | "255" | | | | 255 = acknowledges the current warning; the cloud (XML API) takes "FF" (write-only) |
| getWRN | "" | | | | Current warning code (non-critical), see [Warning codes (getWRN) — common table](#warning-codes-getwrn--common-table) |

#### Resetting alarms, notifications and warnings

The rule follows the official SYR API documentation (see [Further information](#further-information)):

- A set command that resets a code (`setALA`, `setALM`, `setNOT`, `setWRN`) takes a decimal value in the local JSON API: `255`, e.g. `/set/ala/255`, `/set/not/255`, `/set/wrn/255`. The cloud (XML API) takes the same code as hexadecimal text: `FF`.
- A clear command (`clrALA`, `clrALM`) has no value: the local JSON API calls `/clr/ala` or `/clr/alm`, the cloud gets `clrALA` or `clrALM` with an empty value.
- `alarm_clear_via_set` (alarmClearViaSet) of the device kind (see [deviceKinds (dk)](#devicekinds-dk)) only chooses the command that resets an alarm: `setALA`/`setALM` with the value above, otherwise `clrALA`/`clrALM`. It does not change the value. `alarm_style_alm` (alarmStyleAlm) chooses ALM instead of ALA.
- After a reset the device reports `FF` (no code). Until the next poll, the optimistic status of the integration keeps the value it sent, e.g. `255`. The library treats `""`, `0`, `00`, `FF`, `A0X0000` and `255` as no code (`NO_CODE_VALUES`, `is_code_active()` in `aiosyrconnect/codes.py`), so the sensors show no code at once.

#### Alarm codes (getALA) — common table

Every device family numbers its alarm, warning and notification codes differently. There is no generic table: a model without the codes of its family shows the raw code.

The common table applies to NeoSoft (dk 1200–1222), Trio DFR/LS (dk 1100, 1110, 1111, 1113), SafeTech+ (dk 1112) and the MultiController (dk 1500–1506, every getDFM role) (`ALA_CODES_COMMON` in `aiosyrconnect/codes.py`). The SafeTech+ with dk 142 uses the SafeTech codes (see below).

| Code | Meaning | Translation key |
| --- | --- | --- |
| 01 | Inlet pressure too low | `alarm_pressure_too_low` |
| 02 | Inlet pressure too high | `alarm_pressure_too_high` |
| 03 | Position error of the mixing valve | `alarm_mixing_valve_position` |
| 04 | Position error of the changeover valve | `alarm_changeover_valve_position` |
| 05 | Position error of column 1 | `alarm_column_1_position` |
| 06 | Position error of column 2 | `alarm_column_2_position` |
| 07 | Level in the salt container too low | `alarm_brine_level_low` |
| 08 | Too little brine drawn in during the regeneration | `alarm_brine_suction_too_low` |
| 09 | Electrolysis cell of column 1 | `alarm_electrolysis_cell_column_1` |
| 0A | Electrolysis cell of column 2 | `alarm_electrolysis_cell_column_2` |
| 0B | No USB drive detected | `alarm_no_usb_drive` |
| 0C | Electrolysis cell | `alarm_electrolysis_cell` |
| 0D | Salt supply empty | `alarm_salt_supply_empty` |
| 0E | Position error of the column | `alarm_valve_position` |
| 15 | Volume leakage of the heating filling | `alarm_heating_fill_volume_leak` |
| 16 | Time leakage of the heating filling | `alarm_heating_fill_time_leak` |
| 17 | Filling cycles exceeded | `alarm_fill_cycles_exceeded` |
| 18 | Cartridge exhausted (capacity) | `alarm_cartridge_exhausted_capacity` |
| 19 | Cartridge exhausted (conductivity) | `alarm_cartridge_exhausted_conductivity` |
| 1A | Target pressure cannot be reached | `alarm_target_pressure_unreachable` |
| 96 | Volume leakage without shut-off | `alarm_leakage_volume_no_shutoff` |
| 97 | Time leakage without shut-off | `alarm_leakage_time_no_shutoff` |
| 9F | End switch | `alarm_end_switch` |
| A0 | Connection to the leak protection interrupted | `alarm_leak_protection_connection` |
| A1 | End switch | `alarm_end_switch` |
| A2 | Motor current | `alarm_motor_current_exceeded` |
| A3 | Volume leakage | `alarm_leakage_volume_reached` |
| A4 | Time leakage | `alarm_leakage_time_reached` |
| A5 | Flow leakage | `alarm_max_flow_rate_reached` |
| A6 | Microleakage | `alarm_microleakage_detected` |
| A7 | Floor sensor leakage | `alarm_external_sensor_leakage_radio` |
| A8 | Flow sensor fault | `alarm_flow_sensor_fault` |
| A9 | Pressure sensor fault | `alarm_pressure_sensor_faulty` |
| AA | Temperature sensor fault | `alarm_temperature_sensor_faulty` |
| AB | Conductivity sensor fault | `fault_conductance_sensor` |
| AC | Increased water hardness | `alarm_increased_water_hardness` |
| AD | Conductivity sensor 2 fault | `alarm_conductivity_sensor_2_faulty` |
| AE | Shut-off valve does not move | `alarm_valve_no_movement` |
| AF | Pressure sensor 2 fault | `alarm_pressure_sensor_2_faulty` |
| FF | No alarm | `no_alarm` |

#### Alarm codes (getALA) — SafeTech

Alarm codes of the SafeTech (dk 140, 141, 145) and of the SafeTech+ with dk 142 (`ALA_CODES_SAFETECH`). A1 and A3–AB match the common table above; A2 and AC–AF differ. The SafeTech and the SafeTech+ with dk 142 have no known warning or notification codes; only FF (none) is mapped.

| Code | Meaning (official) | Translation key |
| --- | --- | --- |
| A1 | Alarm end switch | `alarm_end_switch` |
| A2 | No network | `alarm_no_network_connection` |
| A3 | Alarm volume leakage | `alarm_leakage_volume_reached` |
| A4 | Alarm time leakage | `alarm_leakage_time_reached` |
| A5 | Alarm max flow leakage | `alarm_max_flow_rate_reached` |
| A6 | Alarm micro leakage | `alarm_microleakage_detected` |
| A7 | Alarm ext. sensor leakage | `alarm_external_sensor_leakage_radio` |
| A8 | Alarm turbine blocked | `alarm_turbine_blocked` |
| A9 | Alarm pressure sensor error | `alarm_pressure_sensor_faulty` |
| AA | Alarm temperature sensor error | `alarm_temperature_sensor_faulty` |
| AB | Alarm conductivity sensor error | `fault_conductance_sensor` |
| AC | Alarm too high conductivity (getCNL exceeded) | `alarm_conductivity_too_high` |
| AD | Low battery | `alarm_battery_low` |
| AE | Warning volume leakage | `alarm_leakage_volume_approaching` |
| AF | Alarm no power supply | `alarm_no_power_supply` |
| FF | No alarm | `no_alarm` |

#### Alarm codes (getALA) — LEX family

There are two tables. All numeric codes are hex-parsed (single-digit codes 1-7 decode to themselves, two-digit codes 11-23 decode to 17-35); `lowsalt`/`nosalt` are also reported as literal text instead of a numeric code on some firmware versions. Any unmatched code (including `0`) is treated as no alarm.

L10-L100, LEX10-100 (dk 40) and LEXplus10/10S (dk 80, sbt 1 and 2) know only these codes (`ALA_CODES_LEX`):

| Code | Match type | Decoded (dec) | Enum (official) | Title (official English string) | Translation key |
| --- | --- | --- | --- | --- | --- |
| 0 | Hex-parse | 0 | – (null) | no alarm | `no_alarm` |
| lowsalt (text) | String literal | – | lowSalt | Lack of salt – Please refill salt (reason: the salt supply is running out) | `alarm_salt_supply_low` |
| nosalt (text) | String literal | – | noSalt2 | Lack of salt – Please refill salt | `alarm_salt_supply_empty` |
| 1 | Hex-parse | 1 | noSalt | Lack of salt – Please refill salt | `alarm_salt_supply_empty` |
| 2 | Hex-parse | 2 | pressureTooLow | Inlet pressure too low | `alarm_pressure_too_low` |
| 3 | Hex-parse | 3 | pressureTooHigh | Inlet pressure too high | `alarm_pressure_too_high` |
| 4 | Hex-parse | 4 | pressureSensorError | Malfunction pressure sensor | `alarm_pressure_sensor_faulty` |
| 5 | Hex-parse | 5 | valveMalfunction | Valve mechanism defect | `alarm_valve_malfunction` |
| other unmatched | Hex-parse | – | – (null) | no alarm (fallback) | `no_alarm` |

LEXplus10SL (dk 80, sbt 7) knows the full table (`ALA_CODES_LEXPLUS10SL`):

| Code | Match type | Decoded (dec) | Enum (official) | Title (official English string) | Translation key |
| --- | --- | --- | --- | --- | --- |
| 0 | Hex-parse | 0 | – (null) | no alarm | `no_alarm` |
| lowsalt (text) | String literal | – | lowSalt | Lack of salt – Please refill salt (reason: the salt supply is running out) | `alarm_salt_supply_low` |
| nosalt (text) | String literal | – | noSalt2 | Lack of salt – Please refill salt | `alarm_salt_supply_empty` |
| 1 | Hex-parse | 1 | noSalt | Lack of salt – Please refill salt | `alarm_salt_supply_empty` |
| 2 | Hex-parse | 2 | chlorGenerator | Malfunction chlor generator | `alarm_chlor_generator_fault` |
| 3 | Hex-parse | 3 | valveMalfunction | Valve mechanism defect | `alarm_valve_malfunction` |
| 4 | Hex-parse | 4 | pressureTooLow | Inlet pressure too low | `alarm_pressure_too_low` |
| 5 | Hex-parse | 5 | pressureTooHigh | Inlet pressure too high | `alarm_pressure_too_high` |
| 6 | Hex-parse | 6 | brineLevelLow | Filling level in salt container too low | `alarm_brine_level_low` |
| 7 | Hex-parse | 7 | brineLevelHigh | Filling level in salt container too high | `alarm_brine_level_high` |
| 11 | Hex-parse | 17 | endSwitch | Malfunction shutoff | `alarm_end_switch` |
| 12 | Hex-parse | 18 | noNetworkConnection | Malfunction network | `alarm_no_network_connection` |
| 13 | Hex-parse | 19 | volumeLeakage | Volume leakage suspected | `alarm_leakage_volume_reached` |
| 14 | Hex-parse | 20 | timeLeakage | Time leakage suspected | `alarm_leakage_time_reached` |
| 15 | Hex-parse | 21 | maxFlowLeakage | Flow volume leakage suspected | `alarm_max_flow_rate_reached` |
| 16 | Hex-parse | 22 | microLeakage | Micro leakage suspected | `alarm_microleakage_detected` |
| 17 | Hex-parse | 23 | externalSensorLeakage | Floor sensor leakage | `alarm_external_sensor_leakage_radio` |
| 18 | Hex-parse | 24 | turbineBlocked | Malfunction flow rate sensor | `alarm_turbine_blocked` |
| 19 | Hex-parse | 25 | pressureSensorError | Malfunction pressure sensor | `alarm_pressure_sensor_faulty` |
| 20 | Hex-parse | 32 | temperatureSensorError | Malfunction temperature sensor | `alarm_temperature_sensor_faulty` |
| 21 | Hex-parse | 33 | conductivitySensorError | Malfunction conductivity sensor | `fault_conductance_sensor` |
| 23 | Hex-parse | 35 | volumeLeakageApproaching | Warning volume leakage | `alarm_leakage_volume_approaching` |
| other unmatched | Hex-parse | – | – (null) | no alarm (fallback) | `no_alarm` |
| anything else | – | – | – | no alarm | `no_alarm` |

#### Alarm codes (getALA) — Safe-T family

Alarm codes of the Safe-T+, Safe-T Master/Slave, communication module and Safe-T hygiene module (dk 1–5), also used by the Inliner-HWA 3300 (dk 25) and the CONTROLICmini (dk 100) (`ALA_CODES_SAFETPLUS`).

| Code | Meaning | Translation key |
| --- | --- | --- |
| A0 | Microleakage detected | `alarm_safet_microleakage_detected` |
| A1 | Valve cannot be operated | `alarm_safet_valve_cannot_be_operated` |
| A2 | No turbine signal (no water drawn for 30 days) | `alarm_safet_turbine_no_signal` |
| A3 | Presence leakage (volume exceeded) | `alarm_safet_leakage_volume_reached` |
| A4 | Flow leakage (flow > 3500 l/h) | `alarm_safet_flow_leakage_detected` |
| A5 | Absence leakage (volume exceeded) | `alarm_safet_absence_leakage_detected` |
| A6 | Leakage at the floor sensor (input IN1) | `alarm_safefloor_flood` |
| A7 | Leakage at the external input IN2 | `alarm_external_sensor_leakage_in2` |
| A8 | 48-hour leakage | `alarm_safet_48h_leakage` |
| A9 | Flow time exceeded | `alarm_safet_flow_time_exceeded` |
| BA | Batteries empty | `alarm_battery_low` |
| LOWBAT (text) | Batteries empty | `alarm_battery_low` |
| WEAKBAT (text) | Batteries almost empty | `alarm_battery_weak` |
| FF | No alarm | `no_alarm` |

#### Alarm codes (getALA) — All-in-One+

Alarm codes of the All-in-One+ (dk 160, `ALA_CODES_ALLINONEPLUS`).

| Code | Meaning | Translation key |
| --- | --- | --- |
| A1 | Stop valve is not operating | `alarm_end_switch` |
| A2 | Pressure sensor P1 fault | `alarm_pressure_sensor_faulty` |
| A3 | Pressure sensor P2 fault | `alarm_pressure_sensor_2_faulty` |
| A4 | Flow sensor fault | `alarm_flow_sensor_fault` |
| A5 | Conductivity sensor LW1 fault | `fault_conductance_sensor` |
| A6 | Conductivity sensor LW2 fault | `alarm_conductivity_sensor_2_faulty` |
| A7 | Temperature sensor fault | `alarm_temperature_sensor_faulty` |
| A8 | Filling cycles exceeded | `alarm_fill_cycles_exceeded` |
| A9 | Volume leakage of the filling | `alarm_heating_fill_volume_leak` |
| AA | Time leakage of the filling | `alarm_heating_fill_time_leak` |
| AB | Cartridge almost exhausted | `alarm_cartridge_almost_exhausted` |
| AC | Cartridge exhausted | `alarm_cartridge_exhausted` |
| AD | Batteries exhausted | `alarm_battery_low` |
| AE | SL module communication failure | `alarm_sl_module_communication` |
| AF | Inlet pressure too low | `alarm_pressure_too_low` |
| B0 | Target pressure cannot be reached | `alarm_target_pressure_unreachable` |
| B1 | Power outage | `alarm_no_power_supply` |
| FF | No alarm | `no_alarm` |

#### Alarm codes (getALA) — HVA

Alarm codes of the HVA (dk 20, `ALA_CODES_HVA`). The HVA has no known warning or notification codes; only FF (none) is mapped.

| Code | Meaning | Translation key |
| --- | --- | --- |
| A1 | Shut-off valve cannot be operated | `alarm_safet_valve_cannot_be_operated` |
| A2 | Flow sensor sends no signal | `alarm_flow_sensor_fault` |
| A3 | Volume limit exceeded during the filling | `alarm_heating_fill_volume_leak` |
| A4 | Flow limit exceeded during the filling | `alarm_heating_fill_flow_leak` |
| A5 | Conductivity sensor sends no signal, or the HVE cartridge is exhausted | `alarm_conductivity_sensor_or_cartridge` |
| A6 | Batteries exhausted | `alarm_battery_low` |
| A7 | Cartridge exhausted | `alarm_cartridge_exhausted` |
| A8 | Filling time exceeded during the filling | `alarm_heating_fill_time_leak` |
| A9 | Filling cycles exceeded during the filling | `alarm_fill_cycles_exceeded` |
| AA | Minimum filling volume not reached in time | `alarm_minimum_fill_volume_not_reached` |
| AB | No minimum pressure rise in time | `alarm_minimum_pressure_rise_not_reached` |
| AC | Pressure sensor sends no signal | `alarm_pressure_sensor_faulty` |
| FF | No alarm | `no_alarm` |

#### Warning codes (getWRN) — common table

Non-critical warnings of the same device families as the common alarm codes (`WRN_CODES_COMMON`). The other device families have no known warning codes: the SafeTech, the SafeTech+ with dk 142 and the HVA only map FF (`WRN_CODES_NONE`), every other model shows the raw code.

| Code | Meaning | Translation key |
| --- | --- | --- |
| 01 | Power outage | `power_outage` |
| 02 | Salt supply running low | `salt_supply_low` |
| 03 | Water temperature too low (below 5 °C) | `water_temperature_too_low` |
| 04 | Water temperature too high (above 25 °C) | `water_temperature_too_high` |
| 05 | Salt container not refilled in time | `salt_refill_timeout` |
| 06 | Possible change of the raw water hardness | `water_hardness_change` |
| 07 | Leakage warning (volume almost reached) | `leak_warning` |
| 08 | Batteries exhausted | `battery_low` |
| 09 | Initial filling | `initial_filling` |
| 0A | Leakage warning (volume) | `leak_warning_volume` |
| 0B | Leakage warning (time) | `leak_warning_time` |
| 10 | Cartridge almost exhausted | `cartridge_almost_exhausted` |
| 11 | Regeneration due, but the leak protection is closed | `regeneration_required` |
| 12 | Batteries running low | `batteries_running_low` |
| 13 | No batteries detected | `no_batteries_detected` |
| 14 | Pressure too high | `outlet_pressure_too_high` |
| 1A | System time lost (no internet connection for too long) | `system_time_lost` |
| 1B | Start condition of a profile missing | `start_condition_missing` |
| A6 | Microleakage suspected | `microleakage_suspected` |
| FF | No warning | `no_warning` |

#### Notification codes (getNOT) — common table

Notifications of the same device families as the common alarm codes (`NOT_CODES_COMMON`). The other device families have no known notification codes: the SafeTech, the SafeTech+ with dk 142, the HVA and the LEX family only map FF (`NOT_CODES_NONE`), every other model shows the raw code.

| Code | Meaning | Translation key |
| --- | --- | --- |
| 01 | New software update available | `new_software_available` |
| 02 | Semi-annual maintenance due | `bi_annual_maintenance` |
| 03 | Annual maintenance due | `annual_maintenance` |
| 04 | New software update installed | `new_software_installed` |
| 07 | Filter maintenance reminder | `filter_maintenance_reminder` |
| 08 | Filter service | `filter_service_reminder` |
| 09 | Pressure-controlled backwash reminder | `backwash_reminder_pressure` |
| FF | No notification | `no_notification` |

### Network

| Property | Example | Unit | Access level | Default | Description |
| --- | --- | --- | --- | --- | --- |
| getAPT / setAPT | "300" | s | SERVICE | 0 | Access point timeout: 0 = timeout not active, > 0 = the access point is disabled n seconds after the internet connection is established. Range: 0–3600 |
| getCURL | "iot-syrconnect.azure-devices.net" | | | | Azure IoT Hub connection URL (Trio DFR/LS, SafeTech, NeoSoft, Sanibel) |
| getDGW | "123.123.123.254" | | | | Default gateway |
| getDNS | "123.123.123.254" | | | | DNS server |
| getDWL / setDWL | "0" | | FACTORY | 0 | Wi-Fi interface deactivated: 0 = active, 1 = deactivated; not changeable with the default settings |
| getHTD / setHTD | "0" | | USER | 0 | HTTPS connection disabled: 0 = HTTPS not disabled, 1 = HTTPS disabled (MQTT only) |
| getIPA | "123.123.123.1" | | | | IP-Adress |
| getMAC | "01:23:45:67:89:AB" | | USER | | MAC address of the network port (SafeTech: Wi-Fi interface) |
| getMQT / setMQT | "1" | | USER | 1 | Protokoll: 0 = no MQTT (HTTPS), 1 = MQTT |
| getMRT / setMRT | "5" | min | SERVICE | 10 | MQTT reconnect time after a disconnect: 0 = disabled (the device then uses 7 h), 1–60 min |
| getMSC / setMSC | "0" | | SERVICE | 0 | Connection to the maintenance server (Husty): 0 = disabled, 1 = enabled |
| getNIC | "1" | | | | Active network interface card: 1 = MAC1 (getMAC1), 2 = MAC2 (getMAC2) (JSON API only; assumed, not yet confirmed by the official API documentation) |
| getSNM | "255.255.255.0" | | | | Subnet mask |
| getWAD / setWAD | "False" | | SERVICE | 0 | Wi-Fi access point disabled: 0/False = not disabled, 1/True = disabled |
| getWAH / setWAH | "false" | | SERVICE | 0 | Wi-Fi access point hidden: 0/False = visible, 1/True = hidden |
| getWFC / setWFC | "MyNetwork" | | USER | | Connected Wi-Fi SSID. Setting it sets the SSID (1–32 characters) and connects to the network |
| setWFD | "" | | USER | | Disconnects from the current Wi-Fi network and deletes the SSID and the key (write-only, no value: `/set/wfd`) |
| setWFK | "" | | USER | | Wi-Fi key, 8–64 characters (write-only). Must be set before setWFC, which starts the connection attempt |
| getWFL | ["SSID1:Strength", ...] | | USER | | Nearby Wi-Fi networks with signal strength (NeoSoft, Trio DFR/LS, Sanibel). SafeTech: Wi-Fi scan list in JSON format |
| getWFR | "75" | % | USER | | Wi-Fi signal strength (RSSI), 1–100 |
| getWFS | "2" | | USER | | Wi-Fi state: 0 = disconnected, 1 = connecting, 2 = connected |
| getWGW | "192.168.178.1" | | USER | | Wi-Fi default gateway obtained from DHCP |
| getWIP | "192.168.178.20" | | USER | | Wi-Fi IP address obtained from DHCP |
| getWNS / setWNS | "False" | | SERVICE | 0 | Wi-Fi scan before connecting: 0/False = scan for the access point before connecting, 1/True = scan disabled |
| getWTI | "1740" | s | | | Wi-Fi timeout configuration — value ~29 min (NeoSoft, Sanibel) |

### Holiday

Some devices seem to support setting holidays. The consequences for the water softening unit are unknown. For devices with leakage detection it makes the device more sensitive to consumed water. On the SYR Lex Plus 10 S Connect that was analyzed the system automatically sets the holiday end to the current date.

| Property | Example | Unit | Description |
| --- | --- | --- | --- |
| getHED | "13" | | Holiday end day |
| getHEM | "9" | | Holiday end month |
| getHEY | "2023" | | Holiday end **year** |
| getHSD | "13" | | Holiday start day |
| getHSM | "9" | | Holiday start month |
| getHSY | "19" | | Holiday start **hour** |

### Settings

These settings can be set by the user.

| Property | Example | Unit | Access level | Default | Description |
| --- | --- | --- | --- | --- | --- |
| getALD / setALD | "20" | s | SERVICE | 600 | Duration of alarm in seconds (Neosoft, SafeFloor), GUI Settings: 1s/5s/10s/20s/30s/1m/2m/3m till 10m. SafeTech: 0 = unlimited, 1–3600 s |
| getBFT / setBFT | "300" | | SERVICE | 300 | Button filter threshold. Range: 100–1000. Trio DFR/LS mostly reports "" |
| getBPB / setBPB | "0" | | USER | 0 | Profile change by button: 0 = locked, 1 = allowed |
| getBPT / setBPT | "40" | | SERVICE | 40 | Button proximity threshold. Range: 1–100 |
| getBUP / setBUP | "BUZ: Puls[100ms]:4 Periode[100ms]:60" | 100 ms | FACTORY | 4 60 | Buzzer parameters: X = duration of the sound (1–100), Y = repetition period (1–1000), both in 100 ms; set with "X Y". Default X = 4 (400 ms), Y = 60 (6000 ms) |
| getBUZ / setBUZ | "1"<br>"true" | | USER | 1 | Buzzer on alarm: 0/false = disabled, 1/true = enabled |
| getCFO | "0" | | | | Cycle flow offset, numeric counter |
| getCHG / setCHG | "0" | | | | Type of chlor generator: 0 = Chlor generator, 1 = Salt sensor, 2 = not available |
| getCLP / setCLP | "0" | | USER | 0 | Cluster profile: 0 = the display shows the profile name, 1 = the display shows "Cluster" instead of the profile name |
| getCNF / setCNF | "10" | 1/10 | USER | 10 | Conductivity factor: multiplier of the measured conductivity, 0.5–5.0, raw value 5–50 (e.g. 10 = 1.0) |
| getCNL / setCNL | "0" | µS/cm | USER | 0 | Conductivity limit: 0 = disabled, 1–5000 µS/cm. Exceeding it triggers alarm AC (SafeTech). NeoSoft 2500 reports it as empty string |
| getCSD / setCSD | "0"<br>"True" | | USER / FACTORY | 0 | Conductivity sensor setting. Value meaning depends on the API, see note below |
| getDTR | "[0,0,0,0,0,0,0,0]" | | | | Daily time-range configuration — 8-element array, paired with getDTT (Trio DFR/LS, Sanibel) |
| getDWF / setDWF | "200" | L | | | Expected daily water consumption. If at the regeneration time getRES() < getDWF() a regeneration will start |
| getFCD / setFCD | "15552000" | s | | | Filter backwash interval. No longer supported and must not be used; the device resets a new value (issue #23) |
| getFCM | "0" | | | | No longer supported and must not be used (issue #23). Reported by the JSON API of the SafeTech |
| getFCO / setFCO | "0" | ppm | | | Iron content (always 0?) |
| getIWH / setIWH | "14" | getWHU | | | Raw water hardness (of the untreated water), can be set from 1-100 °dH. NeoSoft: 1–85 °dH, read-only. Unit: see the water hardness unit codes below |
| getLNG / setLNG | "0" | | USER | 0 | Language setting: 0 = German, 1 = English, 2 = Spanish, 3 = Italian, 4 = Polish. Can be set on the SafeTech (dkv 35, 38, 39, 42). Some devices append the languages to the value, e.g. "0 (0=Deutsch 1=English)" |
| getMIH / setMIH | "5" | % | | | Minimum huminity; Values: 0=Off, 0-95% (5% steps), below getMXH |
| getMIT / setMIT | "-40" | 1/10 | | | Minimum temperature, Value "-40" = "-4 degree"; Values: Off="-400", -300 = "-30 degree" to 500 = "50 degree" (1 degree steps), below getMXT unless getMXT is off |
| getMPR / setMPR | "40" | 1/10 bar | | | The set water pressure |
| getMXH / setMXH | "95" | % | | | Maximum huminity, Values: 100=Off, 5-100% (5% steps), above getMIH |
| getMXT / setMXT | "490" | 1/10 | | | Maximum temperature, Value "490" = "49 degree"; Values: Off="700", 10="1 degree" to 500="50 degree" (1 degree steps), above getMIT unless getMIT is off |
| getOWH / setOWH | "7" | getWHU | | | Soft water hardness (that the treated water should have), can be set from 0-100 °dH. NeoSoft: 1–85 °dH, read-only. Unit: see the water hardness unit codes below |
| getPSD / setPSD | "0"<br>"True" | | USER / FACTORY | 0 | Pressure sensor setting. Value meaning depends on the API, see note below |
| getPST / setPST | "1" | | | | Pressure sensor installed: 1 = not available, 2 = available |
| getRCP / setRCP | "43200" | s | | | Settings synchronization interval (used in battery powered devices), shown in hours/days/weeks in interface e.g. 43200 = 12h; Select values: 1h/2h/3h/6h/12h/1d - 6d/1w/1w 1d/1w 2d up to 2w, at least getWMP. HVA: different meaning, "remaining capacity" in the format `"<n> (<m>L)"`: n / 100 = remaining capacity in %, m = remaining capacity in liters |
| getRDO / setRDO | "90" | g/L | | | Salt dosage |
| getRMO / setRMO | "1" | | | | Regeneration mode (NeoSoft): 1 = Standard, 2 = ECO, 3 = Power, 4 = Automatic (switches the mode depending on consumption) |
| getRPD / setRPD | "4" | days | | | Regeneration interval. NeoSoft: 1–3; no effect on the NeoSoft 5000, which regenerates on its own as soon as a column is exhausted |
| getRPW / setRPW | "0" | bits | | | Days on which regeneration is allowed stored as a bit mask (bit 0 = Mon .. bit 6 = Sun); mask `0` indicates no days configured. |
| getRTH / setRTH | "16" | hour | | | Regeneration time (hour) |
| getRTM / setRTM | "0" | minute | | | Regeneration time (minute) |
| getRTY / setRTY | "0" | | | | 0 = Delayed regeneration, 1 = Immediate regeneration |
| getSRO / setSRO | "0" | ° | SERVICE | 0 | Screen rotation: 0, 90, 180 or 270 degrees |
| getTSD / setTSD | "0"<br>"True" | | USER / FACTORY | 0 | Temperature sensor setting. Value meaning depends on the API, see note below |
| getUNI / setUNI | "0" | | USER | 0 | Units: 0 = °C, bar, liter; 1 = °F, psi, US liquid gallon (SafeTech, Safe-T+, Sanibel) |
| getWHU / setWHU | "0" | | | | Water hardness unit; each device family numbers the units differently, see the table below |
| getWMP / setWMP | "3600" | s | | | Measurement interval, shown in minutes/hours/days in interface e.g. 3600 = 1h, Values: 1m/10m/15m/30m/1h/2h/3h/6h/9h/12h/16h/20h/1d, at most getRCP |

Water hardness unit codes (`getWHU`) per device family. Other device kinds have no water hardness unit. In mmol/l, the NeoSoft family reports the water hardness (`getIWH`, `getOWH`) in tenths: "15" = 1.5 mmol/l.

| Code | LEX, LEXplus (dk 40, 80) | MultiController, All-in-One+ (dk 1500–1506, 160) | NeoSoft family (dk 1200–1222) |
| ------ | ------ | ------ | ------ |
| 0 | °dH | °dH | °dH |
| 1 | °fH | °e | mmol/l |
| 2 | °e | °fH | °fH |
| 3 | mg/l CaCO₃ | ppm | |
| 4 | ppm | | |
| 5 | mmol/l | | |
| 6 | mval/l | | |

The sensor settings `getTSD`, `getPSD` and `getCSD` are read with `get` and changed with `set`. From dk ≥ 1100 on, the API changed from integer to boolean values, and with it the meaning of these settings flipped:

| API | Devices | Sensor active | Sensor deactivated |
| --- | --- | --- | --- |
| Integer | dk < 1100, e.g. SafeTech (firmware `Safe-Tech V4.08`) | "0" | "1" |
| Boolean | dk ≥ 1100, e.g. Trio DFR/LS, SafeTech+ (firmware `syr001-A-B-…`) | "True" | "False" |

- Integer API: the setting means "Deactivate … sensor" (0 = active, 1 = deactivated, default active). A live test on a SafeTech showed `getCSD` = 1 with `getCND` = 0; after `setCSD/0`, `getCND` returned 157.
- Boolean API: a Trio DFR/LS reports `getTSD` = `getPSD` = "False" and empty `getCEL` and `getBAR`; it has neither sensor (see the per-model validity matrix).
- Empty values ("") are reported by devices without these sensors (NeoSoft).

### Measurements

| Property | Example | Unit | Access level | Default | Description |
| --- | --- | --- | --- | --- | --- |
| getBAR | "4077" | mbar | USER | | Measured inlet pressure (Safe-T+, SafeTech+). On the All-in-One+ the pressure of the heating system; it reports the inlet pressure in getIBA. Example: "4077 mbar" = 4.077 bar |
| getAVO | "0mL" | mL | FACTORY | | Volume of the current water withdrawal in mL; resets when the withdrawal is finished. Syr Apps shows value in "L" |
| getBAR2 | "3479" | mbar | | | Measured outlet pressure (Trio DFR/LS / SYR TRIO Lock Connect, Sanibel). Example: "3479 mbar" = 3.479 bar |
| getCS1<br>getCS2<br>getCS3 | "63"<br>"0"<br>"0" | % | | | Remaining capacity of the resin in tank 1, 2 or 3 |
| getFLO | "0" | L/h | USER | | Measured water flow. Range: 0–5000 (official API), 0–6000 (SafeTech). The LEX family (LEX, L20, i-LEX, LEXplus10S/10SL) reports it in L/min, e.g. "4" = 240 L/h |
| getHMD | "43" | % | | | Humidity in % (SafeFloor) |
| getIBA | "2300 mbar" | mbar | | | Measured inlet pressure (All-in-One+). Example: "2300 mbar" = 2.3 bar |
| getLTV | "1655" | L | USER | | Last volume tapped |
| getMNP | "40" | 1/10 bar | | | The minimum measured water pressure (reset at midnight) |
| getMPO | "0" | | | | Max pressure offset (Sanibel Leak Protection Module A25) |
| getMXF | "22" | L/h | | | Maximum flow within this hour |
| getMXP | "40" | 1/10 bar | | | The maximum measured water pressure (reset at midnight) |
| getPRE | "0" | | | | Pressure-related value (NeoSoft 2500/5000) |
| getPRS | "40" | 1/10 bar | | | Measured water pressure if sensor is available (getPST() = 2), otherwise same as getMPR()<br>255 indicates an invalid values, e.g. when no pressure sensor is available but getPST() = 2 |
| getRE1<br>getRE2 | "500"<br>"0" | L | | | Reserve capacity bottle 1 or 2 |
| getRES | "1982" | L | | | Remaining capacity of water that can be treated |
| getSS1<br>getSS2<br>getSS3 | "1"<br>"0"<br>"0" | weeks | | | Salt in tank 1, 2 or 3 lasts for n weeks. NeoSoft: 0–40 |
| getSV1 / setSV1<br>getSV2 / setSV2<br>getSV3 / setSV3 | "7"<br>"0"<br>"0" | kg | | | Salt stored in tank 1, 2 or 3. LEX family: can also be set, e.g. on refill. NeoSoft: read-only value of the built-in salt level sensor, 0–40 kg (official API: GET only) |
| getVOL | "2000" | L | SERVICE | | Total volume, App shows in m³ (L/1000). Range: 0–4294967295 |
| clrVOL | "" | | FACTORY | | Clears the value of getVOL (write-only) |
| getVS1<br>getVS2<br>getVS3 | "0"<br>"0"<br>"0" | L | | | Volume threshold 1–3 (advanced configuration) |

### Regeneration

| Property | Example | Unit | Access level | Default | Description |
| --- | --- | --- | --- | --- | --- |
| getCYN | "0" | | | | Number of the running program |
| getCYT | "00:00" | min | | | Remaining time of the running regeneration program: minutes as a number (NeoSoft, Sanibel UNO, Conel Clear Pro Soft) or "minutes:seconds" (LEX, L20) |
| setDEF | "" | | SERVICE | | Resets all parameters to their factory defaults (write-only) |
| getERE | "19" | | | | Expected regenerations remaining (NeoSoft 2500/5000) |
| getINR | "2" | | | | Number of incomplete regeneration cycles |
| getLAR | "1694501839" | | | | Last regeneration as UNIX timestamp (seconds since 1.1.1970); UTC on most devices, local time on the LEX, see `docs/known_issues_xml_api.md`, issue 5 |
| getNOR | "427" | | | | Number of regeneration cycles in normal mode |
| getNRE | "3" | | | | Number of remaining regenerations (NeoSoft 2500/5000) |
| getRG1<br>getRG2<br>getRG3 | "0"<br>"0"<br>"0" | | | | "1" if regeneration is running for tank 1, 2 or 3. NeoSoft (getRG1 only): 0 = no regeneration, 1 = bottle 1 regenerates, 2 = bottle 2 regenerates. On the NeoSoft, getRG1 also tells that the device has the manual regeneration (setSIR, dmSIR); it cannot be started while getRG1, getRG2 or getRG3 reports a running regeneration. After a manual regeneration (setSIR) the device rinses first and sets getRG1 (getRG2, getRG3) only when it regenerates; 0 again means the whole process has finished |
| getRST | "0" | | | | Reset device control — unclear what values trigger |
| setRST | "1" | | SERVICE | | Restarts the device (write-only) |
| getRTI | "00:00"<br>"3540" | | | | Total duration of the regeneration cycle. NeoSoft: time until the regeneration ends, in seconds (0–5940) |
| getSCR | "0" | | | | *unknown, likely number of service regeneration cycles* |
| setSDR | "1" | | | | Trigger delayed regeneration (write-only) |
| setSIR | "1" | | | | When set to "0" a regeneration is started immediately (e.g. SYR Connect Cloud uses this), "1" stops it (LEX Plus). The cloud keeps "0" as the pending value (`s="0"`) while the device rinses and reports "1" again when the device regenerates (getRG1-3); a regeneration cannot be started again during both phases. The NeoSoft takes dmSIR instead with the SYR Connect cloud |
| dmSIR | "true" | | | | NeoSoft: starts a regeneration immediately with the SYR Connect cloud (write-only) |
| setSMR | "1" | | | | Trigger multi-tank regeneration (write-only) |
| getTOR | "429" | | | | Number of total regeneration cycles |
| getVRE1<br>getVRE2 | "22"<br>"" | L? | | | Volume of last regeneration in tank 1 or 2 (NeoSoft 2500/5000) |

### Statistics

| Property | Example | Unit | Access level | Default | Description |
| --- | --- | --- | --- | --- | --- |
| getMHF | "8, 6, 115, 261, 251, 283, 136, 12, 20, 3, 16, 25, 31, 5, 0, 15, 40, 24, 21, 17, 3, 10, 323, 294" | L | | | Hourly water consumption last Monday |
| getUHF | "57, 22, 121, 255, 257, 288, 171, 13, 1, 1, 3, 20, 18, 17, 12, 10, 6, 5, 5, 7, 22, 9, 76, 33" | L | | | Hourly water consumption last Tuesday |
| getWHF | "20, 0, 158, 272, 288, 33, 1, 4, 9, 7, 18, 6, 8, 17, 14, 0, 19, 9, 17, 16, 0, 0, 0, 0" | L | | | Hourly water consumption last Wednesday (in the example it is currently Wednesday, so they are for today; remaining hours are 0) |
| getHHF | "30, 1, 122, 254, 257, 144, 3, 15, 157, 147, 51, 24, 12, 3, 49, 8, 1, 23, 15, 2, 9, 23, 88, 42" | L | | | Hourly water consumption last Thursday |
| getFHF | "8, 1, 128, 256, 258, 143, 0, 12, 180, 168, 24, 14, 30, 11, 26, 7, 9, 14, 22, 3, 6, 33, 299, 296" | L | | | Hourly water consumption last Friday |
| getSHF | "0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 20, 0, 0, 0, 0, 0, 12, 12, 33, 71, 28" | L | | | Hourly water consumption last Saturday |
| getNHF | "7, 15, 124, 255, 260, 285, 137, 34, 3, 18, 0, 0, 0, 42, 6, 30, 2, 8, 9, 11, 10, 0, 1, 43" | L | | | Hourly water consumption last Sunday |
| getMOF | "1234" | L | | | Water consumption last Monday |
| getTUF | "1752" | L | | | Water consumption last Tuesday |
| getWEF | "997" | L | | | Water consumption last Wednesday |
| getTHF | "1212" | L | | | Water consumption last Thursday |
| getFRF | "1077" | L | | | Water consumption last Friday |
| getSAF | "1492" | L | | | Water consumption last Saturday |
| getSUF | "1168" | L | | | Water consumption last Sunday |
| getTOF | "916" | L | | | Water consumption today (continuously updated) |
| getYEF | "1429" | L | | | Water consumption yesterday |
| getCWF | "4265" | L | | | Water consumption this week (continuously updated) |
| getLWF | "11056" | L | | | Water consumption last week |
| getCMF | "19751" | L | | | Water consumption this month (continuously updated) |
| getLMF | "37998" | L | | | Water consumption last month |
| getCOF | "583939" | L | | | Cumulated water consumption in the past (continuously updated)<br>In theory this should reflect the numbers on your water metering device but the precision seems to be low. |
| getOHF | "9,0,0,..." | L | | | Hourly water flow for today — 24-element comma-separated array (LEXplus10SL) |
| getYHF | "2,0,0,6,..." | L | | | Hourly water flow for yesterday — 24-element array (LEXplus10SL) |
| getLDF | "529,749,..." | L | | | Daily water flow for the current week — 7-element array (LEXplus10SL) |
| getMTF | "2873,0,..." | L | | | Monthly water flow — 12-element array (LEXplus10SL) |
| getLMS | "[0,0,...]" | | | | Monthly flow statistics — 12-element array (NeoSoft 2500/5000) |
| getCMS | "[2736,1881,...]" | | | | Monthly consumption statistics — 12-element array (Sanibel Softwater UNO A25) |
| getTFO | "9508" | L | | | Peak/total consumption level |
| getUWF | "15599" | L | | | Untreated water consumption |
| getSTH | "" | | USER | 10 | Statistics history: the last 0–100 entries as CSV; the number of entries is passed as value |
| setSTH | "1" | | USER | | Requests sending the statistics history, starting at the given UNIX timestamp; 1 = the whole history (write-only) |
| getPAH | "[]" | | USER | 10 | Parameter history: the last 0–100 entries as CSV; the number of entries is passed as value (JSON API only; entity name exceeds 255 chars) |
| setPAH | "1" | | USER | | Requests sending the parameter history, starting at the given UNIX timestamp; 1 = the whole history (write-only) |

### Leakage protection

These properties are only available on devices that contain leakage protection, e.g. LEX Plus 10 SL Connect, Safe-T+.

| Property | Example | Unit | Access level | Default | Description |
| --- | --- | --- | --- | --- | --- |
| get71 / set71 | "0"<br>"False" | | FACTORY | 0 | Leakage protection deactivated: 0/False = no, 1/True = yes |
| getAB / setAB | "true"<br>"1" | | USER | 1 | Valve shut-off: false = open, true = closed<br>Older devices: 1 = open, 2 = closed |
| getBAT | "6,11 4,38 3,90" | V | USER | | Battery voltage e.g. 6,11 Volt. Other examples e.g. "0,00 4,38 3,90 LowBat". Only the first value is the battery voltage; the meaning of the other values is unknown (Safe-T+) |
| getBAT | "363" | V | USER | | Battery voltage in 1/100 V e.g. 3,63 Volt. |
| getBAT | "40" | % | | | Battery state 0–100 % (SafeFloor): getBMI = 0 %, getBMA = 100 % |
| getBMA / setBMA | "310"<br>"585" | 1/100 V | | 310 | Battery voltage of 100 % battery state (SafeFloor: 310 = 3.10 V; MultiController: 585 = 5.85 V). See the battery level below |
| getBMI / setBMI | "240"<br>"515" | 1/100 V | | 240 | Battery voltage of 0 % battery state (SafeFloor: 240 = 2.40 V; MultiController: 515 = 5.15 V). See the battery level below |
| getBSA / setBSA | "1"<br>"True" | | USER | 1 | Floor sensor monitoring: 0/False = disabled, 1/True = enabled |
| getBSI | "2 (16 bar)" | | | | Pressure sensor type and range identifier (Safe-T+) |
| getCEL | "203" | 1/10 °C | USER | | Temperature / Water temperature, e.g. 203 = 20.3°C |
| getCND | "250" | µS/cm | USER | | Conductivity (LEXplus10SL, Trio DFR/LS, SafeTech, SafeTech+, Sanibel). SafeTech family: getCND / 35 estimates the water hardness in °dH, shown as range: soft up to 8 °dH, medium up to 14 °dH, hard above |
| getCND2 | "0" | µS/cm | | | Conductivity for second channel (Trio DFR/LS, Sanibel). Duplicate of getCND with 2 suffix |
| getCSE2 | "false" | | | | Remote-service enable for second channel (Sanibel Leak Protection Module A25) |
| getDFM | "1" | | | | MultiController device features: 1=Leak protection, 2=Connection centre, 3=All-in-One, 4=Automatic backwash (RSA), 5=Backwash filter with pressure reducer (DM) + leak protection (LS) |
| getFLF | "10" | L/h? | | | Minimum flow filter threshold (SafeTech+) |
| getFLL | "0 50000" | | | | Minimum and maximum flow limits — two values (Safe-T+) |
| getLDT | "0" | s? | | | Leak detection timeout (SafeTech, SafeTech+) |
| getLE / setLE | "4" | L | | | Leakage volume limit – present profile, in steps that depend on the firmware (getVER): below 1.29 raw × 100 L, 1–15 (100–1500 L); from 1.29 raw × 50 L, 1–30 (50–1500 L); from 1.39 raw × 50 L, 2–30 (100–1500 L). With getLE_max the highest raw value is getLE_max − 1 |
| getLWT / setLWT | "90" | % | USER | 90 | Leakage warning threshold. Range: 80–99 (LEXplus10SL, SafeTech) |
| getNET | "" = none<br>"511" = 5.11V<br>"11,86" = 11.86V<br>"ADC:950 6,16V" = 6.16V | | USER | | Mains voltage. 4 formats exists; |
| getNPS | "22" | s | SERVICE | | No turbine pulses since, 0–4294967295 (Trio DFR/LS, SafeTech, SafeTech+) |
| getPB | "true" | | | | Buzzer-pulse enable flag (SafeTech) |
| getPSE | "True" | | | | Pressure-sensor enable flag (Trio DFR/LS, Sanibel) |
| getPSE2 | "false" | | | | Pressure-sensor enable for second channel (Sanibel Leak Protection Module A25) |
| setSLD | "true" | | | | Clears self-learning phase data when set to `true` (write-only) (TrioDFR LS, SafeTech +) |
| clrSLD | "" | | SERVICE | | Clears the self-learned values (write-only) (SafeTech); possibly the SafeTech variant of setSLD |
| getSLE | "86400" | s | USER | | Self-learning phase remaining time, 0–2419200 |
| getSLF | "1200" | L/h | USER | | Maximum flow learned during the self-learning phase, 0–5000 |
| getSLO / setSLO | "10" | % | SERVICE | 10 | Self-learning offset: surplus on the learned volume and time values. Range: 5–20 |
| getSLP/setSLP | "0" | days | SERVICE | 0 | Self-learning phase duration in days; 0 ends the self-learning phase. Range: 0–28 (LEXplus10SL, SafeTech) |
| getSLP_m<br>getSLP_sd<br>getSLP_ed | "" | | | | Derived sub-attributes of getSLP — maintenance mode details (Trio DFR/LS, SafeTech +) |
| getSLT | "0" | s | USER | | Maximum time learned during the self-learning phase, 0–90000 |
| getSLV | "0" | L | USER | | Maximum volume learned during the self-learning phase, 0–9000. The learned values are reset when a new self-learning phase starts |
| getSMF / setSMF | "3500"<br>"2500" | L/h | USER | 3500 | Self-learning minimum flow: placeholder for the learned flow value. Range: 0–5000. Trio DFR/LS and SafeTech+ captures report 2500 |
| getSOF / setSOF | "20" | % | SERVICE | 20 | Self-learning offset flow: surplus on the learned maximum flow. Range: 5–50 |
| getSUP | "1" | | | | Supervision or supply status (Sanibel Leak Protection Module A25) |
| getT1 / setT1 | "1" | | | | Leakage time while present: 0 = off, 1 = 0.5h, 2 = 1.0h, 3 = 1.5h, ..., 50 = 25.0h |
| getT2 / setT2 | "1" | min | USER | 1 | Maximum flow leakage time. Range: 0–99 |
| getTMP / setTMP | "0" | seconds | USER | 0 | Deactivate leakage protection for n seconds, 0–4294967295; reading it returns the remaining time. All protection functions are off, except the monitoring by the floor sensor: a floor sensor leakage still triggers the alarm and closes the valve |
| getTN / setTN | "20" | 1/10 s | FACTORY | 1 | Motor overrun after a limit switch has been reached. Range: 0–20 (0.0–2.0 s) |
| getTTM / setTTM | "30" | days | FACTORY | 30 | Maximum time without turbine pulses (no flow); when it is exceeded, the alarm A8 (turbine blocked) is triggered. Range: 1–30 |
| getUL / setUL | "0" | L | | | Leakage volume limit – absent profile. Raw value mapped: 1=10L, 2=20L, …, 10=100L. A value > 0 switches the Safe-T+ to the absent profile, 0 back to the present profile. Mode of the Safe-T+: getTMP > 0 = deactivated, else getUL > 0 = absent, else getLE > 0 = present, else off |
| getVLV | "20" | | SERVICE | | Current valve status:<br>10 = closed<br>11 = closing<br>20 = open<br>21 = opening<br>30 = "Absence leakage" (best guess from testing, not not confirmed) |
| getVPS1 | "3360" | s | | | No turbine pulses on control head 1 since (NeoSoft 2500 / 5000). Value "" means sensor does not exist. |
| getVPS2 | "3360" | s | | | No turbine pulses on control head 2 since (NeoSoft 5000). Value "" means sensor does not exist. |
| getVTO | "False" | | USER | | Valve test ongoing: 0/False = inactive, 1/True = active |

#### Battery level

The battery level in % is getBAP when the device reports it. Without getBAP it follows from the battery voltage getBAT (only its first value) and the voltages of 0 % (getBMI) and 100 % (getBMA):

- getBAT ≥ getBMA: 100 %
- getBMI < getBAT < getBMA: (getBAT − getBMI) / (getBMA − getBMI) × 100 %
- getBAT ≤ getBMI: 0 %

There is no level if getBAT is not positive, getBMA or getBMI is missing, or getBMI is greater than getBMA. All MultiController captures report getBAP; their getBAP does not follow from this formula (e.g. getBAT 600, getBMA 585 and getBAP 56), so the device computes it differently.

### Leak protection profiles

LEXplus10SL, SafeTech, SafeTech+, Trio DFR/LS and Sanibel devices support up to 8 configurable usage profiles. Each profile independently defines active state, name, flow/time/volume thresholds, microleakage test, warning, buzzer, and return-to-present-profile timeout. The no-suffix defaults (`getPF`/`getPT`/`getPV`/`getPM`/`getPW`/`getPB`) are SafeTech-only template fields used when creating or resetting a profile.

| Property | Example | Unit | Access level | Default | Description |
| --- | --- | --- | --- | --- | --- |
| getPA1…getPA8 / setPA1…setPA8 | "false" | | USER | 1 (profiles 1–2)<br>0 (profiles 3–8) | Profile 1–8 enabled: 0/false = profile disabled, 1/true = profile enabled. There are up to 8 profiles (1–8). Profiles 1 (present) and 2 (absent) are preset and cannot be deactivated; profiles 3–8 should be activated in order |
| getPB | "true" | | | | Default buzzer alert enabled — template for getPB1…getPB8 (SafeTech only, not exposed as HA entity) |
| getPB1…getPB8 / setPB1…setPB8 | "false" | | USER | 1 | Profile 1–8 buzzer enabled (true/false) |
| getPCI | "2" | | | | Number of configured profiles (SafeTech+, Trio DFR/LS, NeoSoft, Conel) |
| getPCO | "false" | | | | Profile configuration option (SafeTech+, Trio DFR/LS, NeoSoft, Conel) |
| getPCS | "1" | | | | Profile configuration setting (SafeTech+, Trio DFR/LS, NeoSoft, Conel) |
| getPF | "3500" | L/h | | | Default flow leak threshold — template for getPF1…getPF8 (SafeTech only, not exposed as HA entity) |
| getPF1…getPF8 / setPF1…setPF8 | "0" | L/h | USER | 3500 | Profile 1–8 max. flow threshold; 0 = flow leak detection disabled. Range: 0–5000 |
| getPM | "true" | | | | Default microleakage test enabled — template for getPM1…getPM8 (SafeTech only, not exposed as HA entity) |
| getPM1…getPM8 / setPM1…setPM8 | "false" | | USER | 1 | Profile 1–8 microleakage test enabled (true/false) |
| getPN1…getPN8 / setPN1…setPN8 | "" | | USER | "PRESENT" (profile 1) | Profile 1–8 name, 1–31 characters |
| getPR1…getPR8 / setPR1…setPR8 | "0" | h | USER | 24 | Profile 1–8 return time to profile 1 (present): 0 = profile remains permanently active, 1–720 (30 days) |
| getPRF / setPRF | "1" | | USER | 1 | Currently active profile index: 1–8 (1 = present, 2 = absent on SafeTech/SafeTech+, Trio DFR/LS, Sanibel) |
| getPRN | "2" | | USER | 1 | Number of profiles available to the user: 1–8 (SafeTech, Trio DFR/LS, Sanibel) |
| getPT | "30" | min | | | Default max. leak duration — template for getPT1…getPT8 (SafeTech only, not exposed as HA entity) |
| getPT1…getPT8 / setPT1…setPT8 | "0" | min | USER | 60 | Profile 1–8 max. leak duration; 0 = time leak detection disabled. Range: 0–1500 |
| getPV | "200" | L | | | Default max. leak volume — template for getPV1…getPV8 (SafeTech only, not exposed as HA entity) |
| getPV1…getPV8 / setPV1…setPV8 | "0" | L | USER | 300 | Profile 1–8 max. leak volume; 0 = volume leak detection disabled. Range: 0–9000 |
| getPW | "true" | | | | Default leak warning enabled — template for getPW1…getPW8 (SafeTech only, not exposed as HA entity) |
| getPW1…getPW8 / setPW1…setPW8 | "false" | | USER | 1 | Profile 1–8 leak warning enabled (true/false) |

### Microleakage test

Available on Trio DFR/LS, SafeTech+, TRIO Lock and SafeTech Lock (official API) and on the SafeTech.

| Property | Example | Unit | Access level | Default | Description |
| --- | --- | --- | --- | --- | --- |
| getDBD / setDBD | "10" | 1/10 bar | SERVICE | 10 | Pressure drop that the microleakage test accepts, 0.5–3.0 bar, raw value 5–30 |
| getDBT / setDBT | "15" | s | SERVICE | 15 | Time for the pressure drop of the microleakage test. Range: 1–15 |
| getDCM / setDCM | "3" | min | SERVICE | 3 | Time the valve stays closed during the microleakage test. Range: 1–30 |
| setDEX | "true"<br>"1" | | SERVICE | | Starts the microleakage test (write-only). The valve is closed during the test, which takes about 4 minutes; drawing water during the test gives a negative result. SafeTech: value 1 |
| getDMA / setDMA | "1" | | USER | 1 | Sets whether a warning or an alarm becomes active after a microleakage is detected: 1 = Warning, 2 = Alarm, which also closes the valve (Trio DFR/LS, SafeTech +, TRIO Lock, SafeTech Lock). SafeTech also: 0 = test disabled |
| getDOM / setDOM | "60" | s | SERVICE | 60 | Time the valve stays open during the microleakage test. Range: 1–60. The Safe-T+ reports it with its unit, e.g. "1 min" = 60 s |
| getDPL / setDPL | "10" | pulses | SERVICE | 10 | Turbine pulses of the microleakage test. Range: 3–99 |
| getDRP / setDRP | "1" | | USER | 1 | Microleakage test interval: 1 = daily, 2 = weekly, 3 = monthly. SafeTech also: 0 = always |
| getDST / setDST | "180" | min | SERVICE | 180 | Time without turbine pulses (no water drawn) before the microleakage test starts: 0 = deactivated, 1–480 min |
| getDTC / setDTC | "3" | | SERVICE | 3 | Verification cycles of the microleakage test. Range: 1–20 |
| getDSV | "0" | | USER | | Microleakage test status (read-only): 0 = not active, 1 = active, 2 = aborted due to pressure drop, 3 = skipped. A scheduled test is skipped (3) when water was drawn in the 180 minutes before; on devices with a pressure sensor a water withdrawal aborts the test and opens the valve again (2) |
| getDTT / setDTT | "00:00" | | USER | 04:00 | Time of day when the microleakage test is executed (format `HH:MM`), always in UTC; the local time offset has to be taken into account |

### SafeFloor pairing

Floor sensors (SafeFloor) are paired with a leak protection device by their 9-digit serial number.

| Property | Example | Unit | Access level | Default | Description |
| --- | --- | --- | --- | --- | --- |
| getFSA / setFSA | "0" | | USER | | Setting it pairs the floor sensor with the given serial number. Reading it returns the pairing status: 0 = not paired, 1 = pairing in progress (30 s timeout), 2 = OK |
| setFSC | "" | | USER | | Unpairs all floor sensors (write-only) |
| getFSL | "[]"<br>[{&quot;SN&quot;:&quot;987654321&quot;},{&quot;SN&quot;:&quot;876543210&quot;}] | | USER | | Array (JSON) with serial numbers of the paired SafeFloor devices (Available on LEXplus10SL, Trio DFR/LS, SafeTech, SafeTech V4, TRIO Lock). The integration shows them as a sensor on the TRIO Lock |
| setFSR | "123456789" | | USER | | Unpairs the floor sensor with the given serial number (write-only) |

### SafeFloor

Properties of the SafeFloor floor sensor (dk 120, dkv 34). Settings are taken over at the next connection (getRCP); setSVP stores changed settings in non-volatile memory.

| Property | Example | Unit | Access level | Default | Description |
| --- | --- | --- | --- | --- | --- |
| getALI / setALI | "40" | s | | 40 | Duration of the quiet flood alarm after the loud alarm (getALD): siren and red LED off to save energy. Range: 10–600 |
| getAOA / setAOA | "0" | | | 0 | Turn on the access point on an alarm: 0 = only a button press turns it on, 1 = an alarm turns it on as well |
| getAPD / setAPD | "0" | | | 0 | Access point disabled: 0 = no, 1 = yes. Not stored in non-volatile memory |
| getBDE / setBDE | "0" | | | 0 | Buzzer deactivated: 0 = no, 1 = yes, only the red LED blinks on an alarm |
| getBMP / setBMP | "43200" | s | | 43200 | Battery measurement period; for the best battery life equal to getRCP. Range: 60 s–14 days |
| getECP / setECP | "15" | s | | | EnOcean connection period; EnOcean is not supported. Range: 60 s–14 days |
| getEFV | "" | | | | Firmware version of the Wi-Fi module (Espressif) |
| setEFL | "" | | | | Erases the external flash: history, parameters, non-volatile data, the overridden serial number and the certificates; the firmware is kept (write-only, admin mode only) |
| getEMR / setEMR | "50" | s | | 50 | Maximum time the Wi-Fi client tries to connect to the server. Range: 30–300 |
| getHAE / setHAE | "1" | | | 1 | Humidity alarm enabled: 0 = no, 1 = yes. Can only be disabled in the Hansgrohe firmware |
| getHBE / setHBE | "0" | | | 0 | Buzzer on a humidity alarm: 0 = no, 1 = yes |
| getICS | "1" | | | | Internet connection state: 1 = connected to the internet, 0 = otherwise |
| getISN / setISN | "0" | | | 0 | Isolated network: 0 = report to the internet server, 1 = report only to SafeTech devices via LAN, 2 = report only to SafeTech devices via Wi-Fi directly, 3 = no connection (the alarm is only signaled by sound and light) |
| getLWH | "" | | | | Last weather history: timestamp, temperature, humidity, battery state and alarms since the last server connection, at most 24 rows. The command format is not accepted yet |
| setOTA | "1" | | | | Firmware update of the Wi-Fi module (Bravo hardware version) (write-only) |
| setSAR | "123456789" | | | | Pairs the SafeTech with the given 9-digit serial number (write-only, for testing; deprecated, devices are paired from the SafeTech, see setFSA) |
| setSDA | "" | | | | Clears the list of paired SafeTech devices (write-only, for testing; deprecated) |
| setSDR | "123456789" | | | | Unpairs the SafeTech with the given 9-digit serial number (write-only, for testing; deprecated) |
| setSLP | "" | | | | Turns off the access point and goes to sleep (write-only) |
| setSVP | "" | | | | Stores changed parameters in non-volatile memory; necessary after a change (write-only) |
| getTAE / setTAE | "1" | | | 1 | Temperature alarm enabled: 0 = no, 1 = yes. Can only be disabled in the Hansgrohe firmware |
| getTBE / setTBE | "0" | | | 0 | Buzzer on a temperature alarm: 0 = no, 1 = yes |
| getWAR / setWAR | "600" | s | | 600 | Duration of the quiet weather alarm (temperature or humidity). Range: 10–3600 |
| getWTD | "0" | | | | Water (flood) detected: 0 = no, 1 = yes |

Certificates and the AWS configuration are uploaded with HTTP POST to `upload/CACERT`, `upload/DEVICECERT`, `upload/PRIVATEKEY` and `upload/AWSCFG`. A temporary history URL can be set to send the history via HTTPS on port 443 to another server instead of the web service.

#### SafeFloor alarms (getALA)

getALA reports the active alarms as bits in hex, e.g. "A0x0002" (bit 1). Several alarms can be active at the same time.

| Bit | Value | Alarm | Translation key |
| --- | --- | --- | --- |
| – | A0x0000 | No alarm | `no_alarm` |
| 1 | A0x0002 | Communication | `alarm_safefloor_communication` |
| 2 | A0x0004 | Flood | `alarm_safefloor_flood` |
| 3 | A0x0008 | Weather (temperature and humidity) sensor | `alarm_safefloor_weather` |
| 4 | A0x0010 | Low temperature | `alarm_safefloor_low_temperature` |
| 5 | A0x0020 | High temperature | `alarm_safefloor_high_temperature` |
| 6 | A0x0040 | Low humidity | `alarm_safefloor_low_humidity` |
| 7 | A0x0080 | High humidity | `alarm_safefloor_high_humidity` |
| 8 | A0x0100 | Low battery | `alarm_battery_low` |

The alarm history (getALH / setALH) names alarms by code: 1–8 = the alarm of bit 1–8 is set, 11–18 = the alarm of bit 1–8 is released.

### HygBox

Properties of the HygBox hygiene flushing box (dk 180, dkv 37), also sold as DITECH Hygiene Flush Box. No capture of a real device exists yet; the values are not confirmed. The examples are assumed, not captured, and marked "(assumed)"; they can be wrong and are to be replaced with the values of a capture.

The HygBox flushes the water pipe in three ways. Each one has its own disable flag, which reports the function as disabled: `false` means the flushing is active.

- Stagnation flushing (getFD1): flushes after the stagnation time (getSTP) without water use, with the volume getSTV.
- Temperature flushing (getFD2): flushes when the water temperature leaves the range of the water type (getWTY). Cold water is flushed when it gets warmer than the start temperature (getTTT), until it has cooled down to the stop temperature (getF2W); hot water when it gets colder than the start temperature, until it has heated up to the stop temperature. A flushing lasts at most getF2T, and at most getMTF flushings run per day.
- Periodic flushing (getFD3): flushes every getF3P, with the volume getF3V.

| Property | Example | Unit | Access level | Default | Description |
| --- | --- | --- | --- | --- | --- |
| getALA / clrALA | "FF" (assumed) | | | | Current alarm code, see [HygBox alarms (getALA)](#hygbox-alarms-getala). clrALA resets the alarm. The HygBox reports no warnings (getWRN) and no notifications (getNOT) |
| getBAP | "85" (assumed) | % | | | Battery level |
| getBAR | "4077" (assumed) | mbar | | | Water pressure; shown in bar with one decimal |
| getBUZ / setBUZ | "True" (assumed) | | | | Alarm sound: false = off, true = on |
| getCEL | "215" (assumed) | 1/10 °C | | | Water temperature, e.g. "215" = 21.5 °C |
| getF2T / setF2T | "30" (assumed) | s | | 30 | Maximum duration of a temperature flushing. Range: 30–600 in steps of 30 |
| getF2W / setF2W | "10" (assumed) | °C | | 10 (cold), 60 (hot) | Stop temperature of the temperature flushing, whole degrees. Range: cold water 10–25, hot water 50–60; at least 2 °C away from getTTT (cold water: below it, hot water: above it) |
| getF3P / setF3P | "720" (assumed) | min | | 720 | Interval of the periodic flushing. Range: 60–17280 (1 hour – 12 days) |
| getF3V / setF3V | "10" (assumed) | L | | 10 | Flushing volume of the periodic flushing. Range: 1–100 |
| getFD1 / setFD1 | "False" (assumed) | | | | Stagnation flushing disabled: false = active, true = disabled |
| getFD2 / setFD2 | "False" (assumed) | | | | Temperature flushing disabled: false = active, true = disabled |
| getFD3 / setFD3 | "False" (assumed) | | | | Periodic flushing disabled: false = active, true = disabled |
| getFLO | "320" (assumed) | L/h | | | Current flow |
| getMAC | "AA:BB:CC:DD:EE:FF" (assumed) | | | | MAC address |
| getMQT | "1" | | | | Protocol: 0 = no MQTT (HTTPS), 1 = MQTT, see getMQT / setMQT in [Network](#network) |
| getMTF / setMTF | "5" (assumed) | | | 5 | Maximum number of temperature flushings per day. Range: 1–50 |
| getRCP / setRCP | "43200" (assumed) | s | | 43200 | Synchronization interval. Range: 21600–691200 (6 hours – 8 days) in steps of 6 hours |
| getSTP / setSTP | "2880" (assumed) | min | | 2880 | Stagnation time after which the stagnation flushing starts. Range: 60–43200 (1 hour – 30 days) |
| getSTV / setSTV | "10" (assumed) | L | | 10 | Flushing volume of the stagnation flushing. Range: 1–100 |
| getTTT / setTTT | "25" (assumed) | °C | | 25 (cold), 50 (hot) | Start temperature of the temperature flushing, whole degrees. Range: cold water 10–25, hot water 50–60; at least 2 °C away from getF2W (cold water: above it, hot water: below it) |
| getWFC | "MyWiFi" (assumed) | | | | Wi-Fi SSID |
| getWGW | "192.168.1.1" (assumed) | | | | Wi-Fi gateway |
| getWIP | "192.168.1.50" (assumed) | | | | Wi-Fi IP address |
| getWTY / setWTY | "1" (assumed) | | | | Water type: 0 = undefined, 1 = cold water, 2 = hot water. A change of the water type also changes the range of getTTT and getF2W, whose defaults are 25/10 °C for cold water and 50/60 °C for hot water |

#### HygBox alarms (getALA)

"FF" = no alarm is assumed like on the other devices with the alarm codes A1–AF.

| Code | Alarm | Translation key |
| --- | --- | --- |
| A1 | Pressure sensor faulty | `alarm_pressure_sensor_faulty` |
| A2 | Temperature sensor faulty | `alarm_temperature_sensor_faulty` |
| A3 | Flow sensor (turbine) fault: no pulses for a long time | `alarm_flow_sensor_fault` |
| A4 | Solenoid valve fault: the flushing did not start | `alarm_solenoid_valve_fault` |
| A5 | Drain sensor fault: a backflow was detected in the funnel, the flushing did not start | `alarm_drain_sensor_fault` |
| A6 | Pressure too low: the flushing did not start and continues when the operating pressure is reached | `alarm_pressure_too_low` |
| A7 | Battery empty | `alarm_battery_low` |
| A8 | Flushing time of the stagnation flushing exceeded | `alarm_stagnation_flushing_time_exceeded` |
| A9 | Flushing time of the periodic flushing exceeded | `alarm_periodic_flushing_time_exceeded` |

### Dosing pump

Properties of the dosing pump (dk 190, dkv 44), probably the SYR NeoDos Connect. No capture of a real device exists yet; the values are not confirmed. The examples are assumed, not captured, and marked "(assumed)"; they can be wrong and are to be replaced with the values of a capture.

| Property | Example | Unit | Access level | Default | Description |
| --- | --- | --- | --- | --- | --- |
| getALA / clrALA | "FF" (assumed) | | | | Current alarm code, see [Dosing pump alarms (getALA)](#dosing-pump-alarms-getala). clrALA resets the alarm. The dosing pump reports no warnings (getWRN) and no notifications (getNOT) |
| getCAS / setCAS | "2" (assumed) | | | | Canister size: 0 = not defined, 1 = 5 L, 2 = 10 L |
| getDAM | "150" (assumed) | mL/m³ | | | Current dosing amount per cubic meter of water |
| getDMO / setDMO | "0" (assumed) | | | | Operating mode: 0 = automatic, 1 = running-in, 2 = disinfection, 3 = low, 255 = unknown |
| getDSL / setDSL | "1" (assumed) | | | | Dosing liquid: 0 = not set, 1 and 2 = the two dosing liquids of the pump; their names are not known |
| getFLO | "320" (assumed) | L/h | | | Current flow |
| getMAC | "AA:BB:CC:DD:EE:FF" (assumed) | | | | MAC address |
| getMQT | "1" | | | | Protocol: 0 = no MQTT (HTTPS), 1 = MQTT, see getMQT / setMQT in [Network](#network) |
| getRMR | "0" (assumed) | | | | *unknown*, an integer; possibly a remaining amount or time |
| getRMT / setRMT | "0" (assumed) | | | | *unknown*, an integer that can be set; not the maximum filling duration of the MuCo (see [Filling the Heating System](#filling-the-heating-system)) |
| getWFC | "MyWiFi" (assumed) | | | | Wi-Fi SSID |
| getWGW | "192.168.1.1" (assumed) | | | | Wi-Fi gateway |
| getWIP | "192.168.1.50" (assumed) | | | | Wi-Fi IP address |

#### Dosing pump alarms (getALA)

"FF" = no alarm is assumed like on the other devices with the alarm codes A1–AF.

| Code | Alarm | Translation key |
| --- | --- | --- |
| A1 | Communication fault: no connection between the dosing pump and the electronics box | `alarm_dosing_pump_communication` |
| A2 | Dosing liquid low: enough for about 10 m³ of treated drinking water | `alarm_dosing_liquid_low` |
| A3 | Dosing liquid empty | `alarm_dosing_liquid_empty` |

### Hygiene module

Properties of the hygiene module (dk 60–63) and of the Safe-T Hygiene module (dk 4, dkv 5, 11, 15). No capture of a real device exists yet; the values are not confirmed. The examples are assumed, not captured, and marked "(assumed)"; they can be wrong and are to be replaced with the values of a capture.

The hygiene module flushes a cold water line, a hot water line or both. The device kind tells which lines exist:

| dk | dkv | Device name | Lines |
| --- | --- | --- | --- |
| 4 | 5 | Safe-T Hygiene module (front-wall installation) | cold |
| 4 | 11 | Safe-T Hygiene module (in-wall installation) | cold and hot |
| 4 | 15 | Safe-T Hygiene module | cold and hot |
| 60 | 21 | Hygiene module cold | cold |
| 61 | 22 | Hygiene module hot | hot |
| 62 | 23 | Hygiene module hot and cold | hot and cold |
| 63 | 24 | Hygiene module cold and hot | cold and hot |

Every line has the same five settings. The keys of the cold line have a `C`, the keys of the hot line a `W`: getSCF/getSWF, getCCF/getCWF, getCCL/getWCL, getCSS/getWSS, getCSL/getWSL. getCWF is the periodic flushing of the hot line here, not the water consumption of the week as on the other devices.

The app reads only the part of a value before a `[`, for getCCF/getCWF (and for getSCF/getSWF on dk 60–63) also only the part before a space. The cloud probably adds a suffix to these values; its format is not known.

| Property | Example | Unit | Access level | Default | Description |
| --- | --- | --- | --- | --- | --- |
| getALA / clrALA | "FF" (assumed) | | | | Current alarm code. On dk 60–63 see [Hygiene module alarms (getALA)](#hygiene-module-alarms-getala); the Safe-T Hygiene module (dk 4) uses the [Safe-T alarm codes](#alarm-codes-getala--safe-t-family). clrALA resets the alarm |
| getBAT | "6,12" (assumed) | V | | | Battery voltage, two decimals |
| getCCF / setCCF | "7" (assumed) | days | | | Periodic flushing of the cold line: 0 = off, 1–30 = every n days |
| getCWF / setCWF | "7" (assumed) | days | | | Periodic flushing of the hot line: 0 = off, 1–30 = every n days |
| getCCL / setCCL | "25" (assumed) | °C | | | Maximum temperature of the cold line. Range: dk 60–63 15–25, a value below 15 = off; dk 4 2–40 |
| getWCL / setWCL | "55" (assumed) | °C | | | Minimum temperature of the hot line. Range: dk 60–63 55–65, a value below 55 = off; dk 4 50–70 |
| getCNO | "1234" (assumed) | | | | Code number |
| getCSL / setCSL | "10" (assumed) | L | | | Flushing of the cold line stops after this volume. Range: 1–100 |
| getWSL / setWSL | "10" (assumed) | L | | | Flushing of the hot line stops after this volume. Range: 1–100 |
| getCSS / setCSS | "6" (assumed) | 10 s | | | Flushing of the cold line stops after this time, e.g. "6" = 60 s. Range: 1–99 (10–990 s) |
| getWSS / setWSS | "6" (assumed) | 10 s | | | Flushing of the hot line stops after this time, e.g. "6" = 60 s. Range: 1–99 (10–990 s) |
| getMAC | "AA:BB:CC:DD:EE:FF" (assumed) | | | | MAC address |
| getSCF / setSCF | "3" (assumed) | days | | | Stagnation flushing of the cold line: flushes after n days without water use. Range: 1–7 |
| getSWF / setSWF | "3" (assumed) | days | | | Stagnation flushing of the hot line: flushes after n days without water use. Range: 1–7 |
| getVOL | "0" (assumed) | | | | The attributes `tcf` and `twf` hold the number of flushings of the cold and the hot line. On dk 4 the value holds one number per line, which the app divides by 1000 and shows as the current flow of the line |
| setMFC | | | | | dk 60–63 only: starts a manual flushing of the cold line |
| setMFW | | | | | dk 60–63 only: starts a manual flushing of the hot line |
| getVLV / setAB | "20" (assumed) | | | | dk 4 only: shut-off valve, see getVLV and getAB / setAB above |
| getNPS | "22" (assumed) | s | | | dk 4 only: no turbine pulses since |
| getTMP / setTMP | "0" (assumed) | s | | 0 | dk 4 only: deactivates the protection for n seconds, see getTMP above |

#### Hygiene module alarms (getALA)

Alarm codes of the hygiene module (dk 60–63). "FF" = no alarm is assumed like on the other devices with the alarm codes A0–AF.

| Code | Alarm |
| --- | --- |
| A0 | Battery empty |
| A1 | Shut-off valve fault: impurities, a motor damage or the end switch |
| A2 | Flow sensor (cold) sends no signals |
| A3 | Flow sensor (hot) sends no signals |
| A4 | Number of hygiene flushings (cold) exceeded: stagnation, or the limit is too low |
| A5 | Number of hygiene flushings (hot) exceeded: stagnation, or the limit is too low |
| A6 | Temperature limit (cold) exceeded: insufficient insulation, or the limit is too low |
| A7 | Temperature limit (hot) exceeded: insufficient insulation, or the limit is too low |
| A8 | The emergency switch-off stopped the flushing |
| A9 | Drain sensor reports humidity, the flushing is prevented |
| AA | Temperature sensor (cold) sends no signal |
| AB | Temperature sensor (hot) sends no signal |
| AC | No connection to the combination module |
| AD | Incorrect turbine table |

### HVA

Properties of the HVA (dk 20, dkv 19), which fills the heating system. No capture of a real device exists yet; the values are not confirmed. The examples are assumed, not captured, and marked "(assumed)"; they can be wrong. The integration does not offer these settings until a capture confirms the formats.

| Property | Example | Unit | Access level | Default | Description |
| --- | --- | --- | --- | --- | --- |
| getBAR | "1500" (assumed) | mbar | | | Pressure of the heating system |
| getCCT | "0" (assumed) | | | | Cartridge type: 0 = HWE, 1 = HVE, 2 = HVE+, 3 = EWC. With HVE and HVE+ there is no mixed water hardness (getMIX) |
| getFMO / setFMO | "2" (assumed) | | | | Filling mode: 0 = off, 1 = initial filling, 2 = refilling. The attribute `fc` holds the number of filling processes (see `getFMO_fc`) |
| getHNU | "4" (assumed) | | | | Unit of the water hardness: 0 = °dH (fixed), 1 = °e (fixed), 2 = °fH (fixed), 3 = ppm (fixed), 4 = °dH, 5 = °e, 6 = °fH, 7 = ppm, -1 = unknown |
| getMIX | "D:8 GB:10 F:14 US:140" (assumed) | | | | Mixed water hardness in every unit: `D` = °dH, `GB` = °e, `F` = °fH, `US` = ppm, separated by spaces |
| getRAW | "D:16 GB:20 F:29 US:285" (assumed) | | | | Raw water hardness in every unit, in the format of getMIX |
| getSDB / setSDB | "15 [0,1bar]" (assumed) | 1/10 bar | | | Target pressure of the heating system. Range in SYR GUI: 0.5–5.5 bar in steps of 0.1 bar (raw 5–55), the suffix " [0,1bar]" is not part of the value |
| setDHR / setDHM | | °dH | | | Raw water hardness 1–50 / mixed water hardness 0–12, in the unit °dH (getHNU 0 or 4) |
| setEHR / setEHM | | °e | | | Raw water hardness 1–65 / mixed water hardness 0–16, in the unit °e (getHNU 1 or 5) |
| setFHR / setFHM | | °fH | | | Raw water hardness 1–100 / mixed water hardness 0–20, in the unit °fH (getHNU 2 or 6) |
| setUSR / setUSM | | ppm | | | Raw water hardness 1–100 / mixed water hardness 0–20, in the unit ppm (getHNU 3 or 7) |

The hardness is written with the command of the unit of getHNU; the mixed water hardness only if the cartridge type (getCCT) is neither HVE nor HVE+.

### CONTROLICmini

Properties of the CONTROLICmini (dk 100, dkv 27). No capture of a real device exists yet; the values are not confirmed. The examples are assumed, not captured, and marked "(assumed)"; they can be wrong and are to be replaced with the values of a capture.

The CONTROLICmini reports its values with keys without the `get` prefix. Over the cloud they can only be read; the app changes the settings over Bluetooth only.

| Property | Example | Unit | Access level | Default | Description |
| --- | --- | --- | --- | --- | --- |
| CARTRIDGELITERS | "7" (assumed) | | | | Cartridge size, an index: 0 = unknown, 1–5 = normal cartridge with 4, 6, 7, 14, 30 L, 6–23 = EWC cartridge with 5, 10, 14, 18, 20, 23, 30, 40, 50, 60, 70, 80, 120, 140, 180, 250, 400, 600 L |
| CARTRIDGETYPE | "3" (assumed) | | | | Cartridge type: 0 = HWE, 1 = HVE, 2 = HVE+, 3 = resin (EWC) |
| VERSION | "1.0" (assumed) | | | | Firmware version |
| VOLCARTRIDGE | "500" (assumed) | L (assumed) | | | Volume of the cartridge |
| VOLCARTRIDGEMAX | "1000" (assumed) | L (assumed) | | | Maximum volume of the cartridge |
| VOLCURRENT | "120" (assumed) | L (assumed) | | | Current volume |
| VOLTOTAL | "5000" (assumed) | L (assumed) | | | Total volume |
| VOLWARNING | "100" (assumed) | L (assumed) | | | Volume at which a warning is shown |
| WATERHARDNESS | "20" (assumed) | | | | Water hardness of the inlet, in the unit WATERHARDNESSUNIT |
| WATERHARDNESSUNIT | "0" (assumed) | | | | Unit of WATERHARDNESS: 0 = °dH, 1 = °fH, 2 = °e, 3 = mg CaCO₃/L, 4 = ppm, 5 = mmol/L, 6 = mval/L |

### Inliner-HWA 3300

The app has no own view for the Inliner-HWA 3300 (dk 25, dkv 26). It shows the shut-off valve (getVLV), the battery voltage (getBAT), the firmware, the serial number and the code number (getCNO), like for a device kind it does not know.

### Access levels

Some commands require a higher access level. Access levels exist on the local JSON API of devices with dk < 1100 only. The local JSON API is logged in with `setADM(2)f` before `/get/all` (`GET /set/ADM/(2)f`). The TRIO Lock Connect (dk 1506, firmware `MuCo V.2.24`) has no ADM login (HTTP 404), but answers getT2 and get71 with HTTP 401.

| Property | Example | Unit | Access level | Default | Description |
| --- | --- | --- | --- | --- | --- |
| setADM | "(2)f" | | USER | | Grants SERVICE rights (write-only) |
| setADM | "(1)" | | USER | | Grants ADMIN rights (write-only) |
| clrADM | "" | | USER | | Resets the SERVICE/ADMIN rights (write-only) |

### Unknown leakage protection

These properties are only available on devices that contain leakage protection, e.g. LEX Plus 10 SL Connect.

| Property | Example | Unit | Access level | Default | Description |
| --- | --- | --- | --- | --- | --- |
| getAWY | "" | | | | *unknown* (Safe-T+) |
| getBLT | "10" | | | | *unknown* (Safe-T+) |
| getCDF | "402,9,0,..." | | | | *unknown* — comma-separated array (LEXplus10SL) |
| getCEO | "" | | | | *unknown* (Safe-T+) |
| getCES | "1" | | | | *unknown* (LEXplus10SL) |
| getCNS | "1" | | | | *unknown* (LEXplus10SL) |
| getEXI | "0" | | | | *unknown* — possibly external input status (Safe-T+) |
| getEXT | "1" | | | | *unknown* — possibly external sensor connected (Safe-T+) |
| getGLE | "" | | | | *unknown* (Safe-T+) |
| getGUL | "" | | | | *unknown* (Safe-T+) |
| getINT | "0 0 0 0 0 0 1 0" | | | | *unknown* — 8-element array, possibly interrupt input states (Safe-T+) |
| getREL | "0" | | | | *unknown* — possibly relay state (Safe-T+) |
| getSRE | "0" | | | | Regeneration state: 0 = not running, 1 = running (values 3/5 unclear) |
| getTBS | "1" | | | | *unknown* — possibly test or battery status flag (Safe-T+) |
| getTC | "30" | | | | *unknown* — possibly a timer count value (Safe-T+) |
| getTO | "30" | | | | *unknown* — possibly a timeout value (Safe-T+) |
| getTPA | "32" | | | | *unknown* (Safe-T+) |
| getVAC | "0" | | | | *unknown* |
| getVAT | "3" | | | | *unknown* |

### Unknown

| Property | Example | Unit | Description |
| --- | --- | --- | --- |
| getBTM | "1" | | *unknown constant?* |
| getBTS | "0" | | *unknown constant?* |
| getCOR | "30" | | *unknown constant?* |
| getDHC | "0" | | *unknown constant?* |
| getFWM | "1" | | *unknown constant?* |
| getFWS | "0" | | *unknown constant?* |
| getHOT | "50" | | *unknown constant?* |
| getIPH | "" | | *unknown constant?* |
| getLGO | "1" | | *unknown constant?* |
| getREV | "10" | | *unknown constant?* |
| getRPE | "30" | | *unknown constant?* |

### NeoSoft 2500/5000

The NeoSoft family measures the salt amount (getSV1) with a built-in salt level sensor, so it cannot be set (official API: GET only, 0–40 kg). Capacity of the salt container:

| Model | Salt container |
| --- | --- |
| NeoSoft 2500 | 40 kg |
| NeoSoft 5000 | 35 kg |
| Sanibel Softwater UNO A25 | 35 kg |
| Sanibel Softwater DUO A25 | 35 kg |
| CONEL CLEAR PRO SOFT | 40 kg |
| CONEL CLEAR PRO SOFT TWIN | 35 kg |
| concept, Optima, Ditech, TAKE single softening systems | 40 kg |
| concept 200, concept, Optima, Optima T2, Ditech, TAKE double softening systems | 35 kg |

| Property | Example | Unit | Description |
| --- | --- | --- | --- |
| getALL | "0" | | *unknown* |
| getBMX | "" | | *unknown* |
| getCLC | "500" | | *unknown* |
| getCLM | "370" | | *unknown* |
| getDVL | "501AAA12345" | | *unknown* possibly - serial number of connected leak protection device |
| getEVL | "0" | | *unknown* — possibly event level |
| getRFB | "1547" | | *unknown* — possibly capacity of a full bottle / guessed as "Reserve Full Bottle" ? (JSON API only) |
| getTURL | "" | | *unknown* — possibly test URL |

### Trio DFR/LS

| Property | Example | Unit | Description |
| --- | --- | --- | --- |
| getAFW | "0" | | *unknown* |
| getBAP | "99" | % | Battery as percentage. Takes precedence over the level computed from getBAT, getBMA and getBMI (see "Battery level" in "Leakage protection") |
| getCCK | "" | | *unknown* |
| getCSE | "True" | | *unknown* — possibly cloud-service enable |
| getDAP | "" | | *unknown* (JSON API only) |
| getDAV | "" | | *unknown* (JSON API only) |
| getDMO | "" | | *unknown* (JSON API only) |
| getDPP | "" | | *unknown* (JSON API only) |
| getDPV | "" | | *unknown* (JSON API only) |
| getDSP | "" | | *unknown* (JSON API only) |
| getDVS | "" | | *unknown* (JSON API only) |
| getLED | "" | | *unknown* |
| getRCE | "" | | *unknown* |
| getTSE | "False" | | *unknown* |

### SafeTech

| Property | Example | Unit | Description |
| --- | --- | --- | --- |
| getCEN | "true" | | *unknown* — possibly cloud-event notifications enable (JSON API only) |
| getMM | "2" | | *unknown* (JSON API only) |
| getSMC | "0" | | *unknown* (JSON API only) |

### SafeTech+

| Property | Example | Unit | Description |
| --- | --- | --- | --- |
| getAMA | "1" | | *unknown* (JSON API only) |
| getOLS | "0" | | *unknown* (JSON API only) |

### Sanibel Softwater UNO A25

| Property | Example | Unit | Description |
| --- | --- | --- | --- |
| getARS | "0" | | *unknown* (JSON API only) |

### Protocol Response Structure Attributes

These attributes are parsed from the raw XML or JSON API response but are not exposed as Home Assistant entities. They carry protocol-level metadata about the device, its connection state, and per-property timing.

#### `<d>` element attributes (device-level)

| Attribute | Example | Description |
| --- | --- | --- |
| dg | "f2960d43-2161-446e-bb3f-3e142a589b57" | Device UUID |
| sbt | "7" | Subtype, see deviceKinds table for reference |
| sta | "2" | Device status: 1=never been online, 2=online, 3=offline, 4=alarm triggered, 5=hint triggered, 6=standby. Maps to `dst` (0–3) and `ast`. |
| dst | "2" | Device connectivity: 0=never been online, 1=offline, 2=online, 3=standby |
| ast | "1" | Alarm status: 0=undefined, 1=no alarm, 2=alarm triggered, 3=hint triggered, 4=notification |
| so | "1" | *unknown* |
| p1883 | "0" | MQTT port 1883 enabled |
| p1883rd | "14.06.2022 03:24:57" | MQTT port 1883 last active date |
| p8883 | "0" | MQTT port 8883 enabled |
| p8883rd | "14.06.2022 03:24:57" | MQTT port 8883 last active date |

#### `<dcl>` element attributes (device collection)

| Attribute | Example | Description |
| --- | --- | --- |
| dclg | "dbb60fa9-76f0-4221-8e89-69d2214714f1" | Device collection UUID |
| clb | "1" | Collection base |
| nrdt | "06.01.2026 00:35:51" | Next regeneration date/time |
| nrs | "11" | Number of regenerations since install |

#### Per-property sub-attributes (inside `<c>` elements)

| Attribute | Example | Description |
| --- | --- | --- |
| getSRN_dt | "28.09.2026 14:55:43" | Time of the last upload of the device to the cloud (UTC). Changes with every upload of battery-powered SafeFloor sensors and is used to detect new SafeFloor measurement history. |
| getALM_acd | "" | Active alarm acknowledged timestamp |
| getALM_dt | "" | Active alarm occurrence timestamp |
| getALM_ih | "" | Active alarm inhibit flag |
| getALM_m | "LowSalt" | Active alarm message code |
| getALA_acd | "" | Last alarm acknowledged timestamp |
| getALA_dt | "" | Last alarm occurrence timestamp |
| getALA_ih | "0" | Last alarm inhibit flag |
| getALA_m | "A5" | Last alarm message codes |
| getFMO_fc | "3" | Number of filling processes (HVA) |
| getLE_max | "30" | Limit of getLE (Safe-T+): the highest raw value of the present profile is getLE_max − 1 |
| getPV2_iir | "" | Meaning unknown. SafeTech+, SafeTech V4 and Trio DFR/LS report it empty in every status |
| getRG1_iir | "1" | Meaning unknown. A CLEAR PRO SOFT (dk 1215) reports it in every answer during a regeneration (getRG1 "1") and drops it when the regeneration ends. All regenerations seen were outside the schedule (getRTM "02:00"), so it is unknown whether a scheduled regeneration carries it too. Missing in the answers of the LEX family, also during a regeneration |
| getUL_iir | "" | Meaning unknown. The Safe-T+ reports it empty in every status |
| getUL_iis | "0" | Absent profile (Safe-T+): while > 0, switching to the absent profile is not offered. A Safe-T+ capture reports `iir=""` instead |
| getUL_m | "" | Absent profile (Safe-T+): number that is sent back as attribute `m` of setUL; meaning unknown |
| getUL_uled | "" | Absent profile (Safe-T+): probably the end date of a planned absence; sent back as attribute `uled` of setUL |
| getUL_ulsd | "" | Absent profile (Safe-T+): probably the start date of a planned absence; sent back as attribute `ulsd` of setUL |
| f | "0" | *unknown* CI metadata attribute (Safe-T+, LEXplus10SL) |
| b | "0" | *unknown* CI metadata attribute (Safe-T+, LEXplus10SL) |
| m | "ff:ff:eb:XX:XX:XY" | CI metadata attribute — MAC address of device (Safe-T+) |

### MuCo devices

These properties appear in MuCo devices / Conel Clear Pro Fill / Sanibel Leak Protection Module A25 (comfort-Multicontroller) devices. Their function is undocumented; they are likely related to water treatment and filling mode configuration.

| Property | Example | Unit | Description |
| --- | --- | --- | --- |
| getAPA | "" | | *unknown* |
| getAPN | "" | | *unknown* |
| getAPW | "" | | *unknown* |
| getBAH | "" | | *unknown* |
| getBAO | "" | | *unknown* |
| getCCS | "" | | *unknown* |
| getCNF2 | "" | | *unknown* |
| getCNL2 | "" | | *unknown* |
| getDTX | "" | | *unknown* |
| getFWURL | "" | | *unknown* — possibly firmware update URL |
| getHPR | "" | | *unknown* |
| getLMD | "" | | *unknown* |
| getLMF | "" | | *unknown* |
| getLPD | "" | | *unknown* |
| getMPR | "" | | *unknown* — possibly set water pressure (excluded when empty) |
| getNPL | "" | | *unknown* |
| getPBC | "" | | *unknown* |
| getPCB | "" | | *unknown* |
| getPPL | "" | | *unknown* |
| getPRT | "" | | *unknown* |
| getPSI | "" | | *unknown* |
| getPVL | "" | | *unknown* |
| getRMP | "" | | *unknown* |
| getRP1 | "" | | *unknown* |
| getRP2 | "" | | *unknown* |
| getRP3 | "" | | *unknown* |
| getRPR | "" | | *unknown* |
| getRSI | "" | | *unknown* |

#### Filling the Heating System

These properties are documented on MuCo devices that expose water treatment (cartridge) and filling mode configuration: the connection centre (getDFM 2, e.g. AC 3200 Connect) and the filling controller (getDFM 3, e.g. AC 3228 Connect), confirmed on Conel Clear Pro Fill. The connection centre has no `getBAR` (see the per-model validity matrix).

| Property | Example | Unit | Description |
| --- | --- | --- | --- |
| getCFT | "0" | s | Filling: Duration of the current filling, 0 while no filling runs |
| getCFV | "0" | L | Filling: Volume of the current filling, 0 while no filling runs. The All-in-One+ reports mL (see [known_issues_json_api.md](known_issues_json_api.md), issue 10) |
| getCRS / setCRS | "1" | L | Water treatment: Cartridge size: 1=2.5L, 2=4L, 3=7L, 4=14L, 5=30L |
| getCRT / setCRT | "1" | | Water treatment: Cartridge type: 0=HWE, 1=HVE, 2=HVE+, ""=none installed. While getWTR is off, no cartridge is in use, whatever getCRT reports |
| getCWL / setCWL | "10" | % | Warning threshold of the remaining capacity. Default=10, Range in SYR GUI: 1–10 % in steps of 1 |
| getDFI / setDFI | "True" | | Automatic filling mode: True=Enabled / False=Disabled |
| getFMT / setFMT | "30" | min | Maximum duration of the initial filling. Default=60 on the All-in-One+, Range in SYR GUI: 1–5 min in 1 min steps, 10 min, 15 min, 30 min, 45 min, 1 h–25 h in 0.5 h steps |
| getFVT / setFVT | "100" | L | Maximum volume of the initial filling. Default=100, Range in SYR GUI: as `getRVT` |
| getIFL / setIFL | "False" | | Initial filling: True=Active / False=Inactive. Fills a new or existing heating system to the target pressure within the maximum volume (`getFVT`) and duration (`getFMT`) of the initial filling, then the device returns to automatic refilling. The SYR GUI only allows starting it while the automatic filling mode (`getDFI`) is off and the device is idle (`getSTA` 0). |
| getIWH / setIWH | "18" | °dH | Water treatment: Raw water hardness, always in °dH; `getWHU` is only the unit of the display. Range in SYR GUI: 1–50 °dH, 1–65 °e, 1–90 °fH, 10–900 ppm in steps of 10, converted to °dH and rounded. A value below the soft water hardness lowers that one too. |
| getLFT | "85" | s | Filling: Duration of the last filling |
| getLFV | "4" | L | Filling: Volume of the last filling. The All-in-One+ reports mL, e.g. "6600" = 6.6 L (see [known_issues_json_api.md](known_issues_json_api.md), issue 10) |
| getLOT / setLOT | "8" | ×10 µS/cm | Water treatment: Maximum output conductivity (e.g. `8` = 80 µS/cm). Range in SYR GUI: 0=off, 10–200 µS/cm in 10 µS/cm steps. Only visible when cartridge type is HVE or HVE+. |
| getLRC | "173" | L | Liter(s) Remaining Capacity — remaining softening capacity in liters |
| getOHW / setOHW | "0" | °dH | Water treatment: Soft water hardness, always in °dH; `getWHU` is only the unit of the display. Default=0, Range in SYR GUI: 0–12 °dH, 0–16 °e, 0–22 °fH, 0–220 ppm in steps of 10, at most the raw water hardness, converted to °dH and rounded. Only visible when cartridge type is HWE. |
| getPRC | "97" | % | Percent Remaining Capacity — remaining softening capacity in percent |
| getRCD / setRCD | "1" | | Filling mode: Filling processes period: ""=undefined, 0=hour, 1=day, 2=week, 3=month |
| getRMN / setRMN | "5" | | Filling mode: Filling processes. Range in SYR GUI: 1–10 in steps of 1 |
| getRMT / setRMT | "30" | min | Leak Protection: Maximum filling duration. Value range: 0-720, Range in SYR GUI: 1–5 min in 1 min steps, 10 min, 15 min–1 h in 15 min steps, 1 h–12 h in 0.5 h steps |
| getRVT / setRVT | "100" | L | Leak Protection: Maximum filling charges. Value range: 0-9900. Range in SYR GUI: 0=off, 10–100 in steps of 10, 100–1000 in steps of 50, 1000–9900 in steps of 100 |
| getTPR / setTPR | "18" | 1/10 bar | Water treatment: Target pressure — water pressure setpoint (e.g. `18` = 1.8 bar). Range in SYR GUI: 0.5–5.0 bar in 0.1 bar steps |
| getTRT | "130" | s | Filling: Total duration of all fillings |
| getTRV | "9" | L | Filling: Total volume of all fillings, also in L on the All-in-One+ |
| getWTR / setWTR | "True" | | Water treatment: True/1 = on, False/0 = off. Set together with the cartridge type: selecting no cartridge sends setWTR off, selecting a cartridge type sends setCRT and setWTR on. The All-in-One+ reports "1"/"0" |

The All-in-One+ (dk 160) uses the same cartridge and filling mode properties, with these differences: the soft water hardness is `getOWH` / `setOWH` instead of `getOHW` / `setOHW` (only visible when the cartridge type is HWE, reported in the unit of `getWHU` instead of °dH), and the device has no maximum output conductivity (`getLOT`). The maximum filling duration (`getRMT`) has other steps in the SYR GUI: 5–20 min in 5 min steps, 30–50 min in 10 min steps, 1 h–12 h in 0.5 h steps. The maximum duration of the initial filling (`getFMT`) has the same short steps: 5–20 min in 5 min steps, 30–50 min in 10 min steps, 1 h–25 h in 0.5 h steps.

The All-in-One+ has these additional properties:

| Property | Example | Unit | Description |
| ------ | ------ | ------ | ------ |
| getCRS / setCRS | "0" | L | Cartridge size as on MuCo, plus 0=custom size from `getFCS` |
| getFCS / setFCS | "20" | L | Custom cartridge size, used when `getCRS` is 0. Range in SYR GUI: 1–100 L |
| getIWH / setIWH | "20" | `getWHU` | Raw water hardness. Default=20, Range in SYR GUI: 1–50 °dH, 1–65 °e, 1–90 °fH, 10–900 ppm in steps of 10. A value below the soft water hardness lowers that one too |
| getOWH / setOWH | "0" | `getWHU` | Soft water hardness, only visible when the cartridge type is HWE. Range in SYR GUI: 0–12 °dH, 0–16 °e, 0–22 °fH, 0–220 ppm in steps of 10, at most the raw water hardness |
| getDFI / setDFI | "0" | | Automatic filling mode, inverted to the MuCo: 0=Enabled / 1=Disabled |
| getMFL / setMFL | "False" | | Manual filling: True=Active / False=Inactive. Fills the heating system to the target pressure within the maximum filling volume and duration, without counting the filling cycles; stays active until it is switched off. The SYR GUI only allows switching it while the automatic filling mode (`getDFI`) is off. |
| getLW1 | "0" | µS/cm | Conductivity of the inlet water |
| getLW2 | "2" | µS/cm | Conductivity of the outlet water |

#### Filling cycles

Models: Syr AC 3200, Syr AC 3228.

| Property | Example | Unit | Description |
| --- | --- | --- | --- |
| getRCC | "3" | | Number of filling cycles in the current period |
| getRCD / setRCD | "1" | | Period duration of filling cycle monitoring: 0=hour, 1=day, 2=week, 3=month |
| getRCN | "42" | | Counter of all refills |
| getRMN / setRMN | "5" | | Maximum number of filling cycles per period. Value range: 1–10 |

#### Automatic Backwash (Rückspülautomatik = RSA)

Model: Syr RSA (dkv=506, getDFM=4).

| Property | Example | Unit | Description |
| --- | --- | --- | --- |
| getCOA | "12" | | Counter of automatic backwashes (read-only) |
| getCOM | "3" | | Counter of manual backwashes (read-only) |
| getRSA / setRSA | "7" | days | Backwash interval. Value range: 1–365 |
| getRSD / setRSD | "30" | s | Backwash duration. Value range: 1–100 |
| getRSE / setRSE | "30" | days | Backwash reminder interval. Value range: 1–365 |
| getSSA / setSSA | "1" | | Enable/disable automatic backwash: 0=Disabled, 1=Enabled |
| getSSE / setSSE | "1" | | Enable/disable backwash reminder: 0=Disabled, 1=Enabled |

#### Setters confirmed on a TRIO Lock Connect

Model: SYR TRIO Lock Connect (dkv=506, getDFM=5), firmware `MuCo V.2.24`, local JSON API. Every setter marked ✓ was changed with its set command, read back with its get command and restored. The device was installed, but not yet connected to the water supply (0 bar): a command that needs water pressure may behave differently in operation. The device answers errors with an HTTP status instead of `MIMA` and `NSC`, see issue 13 in [known_issues_json_api.md](known_issues_json_api.md).

| Property | Result | Remark |
| --- | --- | --- |
| setAB | ✓ | `true` closes the valve; getVLV reports 10 within a minute (already offered) |
| setALD | ✓ | 300 and 600 s |
| setBPB | X | HTTP 404, also for getBPB: the device does not know the command |
| setBSA | ✓ | true/false |
| setDEX | ? | HTTP 400 for `true` while the device was not connected to the water supply |
| setDMA | ✓ | 1 and 2 |
| setDRP | ✓ | 1 and 2 |
| setDTT | ✓ | `HH:MM`, also a time that is no full hour ("03:30") |
| setFSA | ✓ | The serial number of a SafeFloor that was awake at that moment; the device answers `OK` and getFSL lists the serial number afterwards. getFSA answers HTTP 400 |
| setLWT | ✓ | 85 and 90 |
| setNMT | ✓ | 30 and 60 |
| setNPT | ✓ | 30 and 31 |
| setPA3 | ✓ | true/false; getPRN follows the active profiles (3 while profile 3 was active) |
| setPB2, setPM2, setPW2 | ✓ | true/false |
| setPF1 | ✓ | 0–5000; 5001 is refused (HTTP 400) |
| setPN3 | ✓ | A name; `/set/pn3/` without a value clears it |
| setPR2 | ✓ | 1 and 2 |
| setPRN | X | HTTP 400: the number of profiles cannot be set |
| setPT1 | ✓ | 0–1500; 1501 is refused (HTTP 400) |
| setPV1 | ✓ | 0–9000; 9001 is refused (HTTP 400) |
| setRSE, setSSE | ✓ | The device takes the backwash reminder (60 and 61 days, 0 and 1), although the validity matrix does not list it for the TRIO Lock |
| setSLD | ? | HTTP 400 for `true` while the device was not connected to the water supply |
| setSLP | ✓ | 1 starts the self-learning phase (getSLE counts down from 86400), 0 ends it |
| setTMP | ✓ | 120 s; getTMP then reports the remaining time, 0 reactivates the leak protection |

Only written back with their current value, which the device accepted: setAPT, setBMA, setBMI, setBUZ, setCEN, setCNF, setCNL, setDBD, setDBT, setDCM, setDOM, setDPL, setDST, setDTC, setDTX, setEMR, setETV, setIDS, setLNG, setMPR, setPRF, setRCP, setRSA, setRSD, setSMF, setSLO, setSOF, setSRO, setSSA, setTMZ, setTPR, setUNI, setWAD, setWAH, setWNS and setWTI, and setALA, setNOT and setWRN with 255.

getT2 and get71 need a higher access level (HTTP 401), which this firmware has no login for: `/set/ADM/(2)f` answers HTTP 404.

### Sensors & Status Values

#### Commands

Models: TRIO Lock Connect (dkv=506, getDFM=5), SafeTech Lock Connect (dkv=506,
getDFM=1), AC 3200 Connect (dkv=506, getDFM=2), AC 3228 Connect (dkv=506,
getDFM=3), RSA Connect (dkv=506, getDFM=4), Trio DFR/LS Connect (dkv=113),
SafeTech+ Connect (dkv=39/112 - NOT the same as Safe-T+ Connect dkv=6), NeoSoft
2500 Connect (dkv=206), NeoSoft 5000 Connect (dkv=206, ver_prefix "NSS"). The
following table lists the official validity matrix (which commands are
available per model) alongside the confirmed descriptions.

| Property | Type | Description | Value range | GET | SET |
| --- | --- | --- | --- | --- | --- |
| AVO | int | Current withdrawal volume in ml | - | ✓ | X |
| BAR | int | Inlet pressure in mbar | 0–16000 | ✓ | X |
| BAR2 | int | Outlet pressure in mbar | 0–16000 | ✓ | X |
| BAT | int | Battery voltage in 1/100 V | 0–1000 | ✓ | X |
| BUZ | bool | Buzzer on/off on alarm | true/false | ✓ | ✓ |
| CEL | int | Temperature in °C | 0–1000 | ✓ | X |
| CFT | int | Current filling duration in s | - | ✓ | X |
| CFV | int | Current filling volume in liters (All-in-One+: milliliters) | - | ✓ | X |
| CND | int | Conductivity in µS/cm | 0–5000 | ✓ | X |
| FLO | int | Current flow rate in l/h | 0–5000 | ✓ | X |
| LFT | int | Last refill duration in s | - | ✓ | X |
| LFV | int | Last refilled volume in liters (All-in-One+: milliliters) | - | ✓ | X |
| LTV | int | Last tapped volume in liters | - | ✓ | X |
| NMS | long | No valve movement since, in s | - | ✓ | X |
| NMT | int | Time in days until valve self-test becomes active | 1–61 | ✓ | ✓ |
| NPS | long | No turbine pulses since, in s | - | ✓ | X |
| NPT | int | Time in days until alarm A8 ("flow sensor fault") becomes active | 1–365 | ✓ | ✓ |
| NRT | int | No refill since, in s | - | ✓ | X |
| SRN | string | Serial number of the device | - | ✓ | X |
| TRT | int | Cumulative refill time in s | - | ✓ | X |
| TRV | int | Cumulative refilled volume in liters (All-in-One+: milliliters) | - | ✓ | X |
| VER | string | Firmware version of the device | - | ✓ | X |
| VOL | int | Cumulative volume in liters | - | ✓ | X |
| VPS1 | int | No turbine pulses on control head 1 since, in s | - | ✓ | X |
| VPS2 | int | No turbine pulses on control head 2 since, in s | - | ✓ | X |

#### Per-model validity (✓ = available, X = not available)

| Property | TRIO Lock | SafeTech Lock | AC 3200 | AC 3228 | RSA | TrioDFR LS | SafeTech+ | NeoSoft 2500 | NeoSoft 5000 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| AVO | ✓ | ✓ | X | X | X | ✓ | ✓ | ✓ | ✓ |
| BAR | X | X | X | ✓ | X | X | ✓ | X | ✓ |
| BAR2 | ✓ | X | ✓ | ✓ | X | X | X | X | X |
| BAT | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | X | X |
| BUZ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ |
| CEL | X | X | X | X | X | X | ✓ | X | ✓ |
| CFT | X | X | ✓ | ✓ | X | X | X | X | X |
| CFV | X | X | ✓ | ✓ | X | X | X | X | X |
| CND | X | X | ✓ | ✓ | X | X | ✓ | X | ✓ |
| FLO | ✓ | ✓ | ✓ | ✓ | X | ✓ | ✓ | ✓ | ✓ |
| LFT | X | X | ✓ | ✓ | X | X | X | X | X |
| LFV | X | X | ✓ | ✓ | X | X | X | X | X |
| LTV | ✓ | ✓ | X | X | X | ✓ | ✓ | ✓ | ✓ |
| NMS | ✓ | ✓ | X | X | X | X | X | X | X |
| NMT | ✓ | ✓ | X | X | X | X | X | X | X |
| NPS | ✓ | ✓ | X | X | X | ✓ | ✓ | X | X |
| NPT | ✓ | ✓ | X | X | X | X | X | X | X |
| NRT | X | X | ✓ | ✓ | X | X | X | X | X |
| SRN | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ |
| TRT | X | X | ✓ | ✓ | X | X | X | X | X |
| TRV | X | X | ✓ | ✓ | X | X | X | X | X |
| VER | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ |
| VOL | ✓ | ✓ | X | X | X | ✓ | ✓ | ✓ | ✓ |
| VPS1 | X | X | X | X | X | X | X | ✓ | ✓ |
| VPS2 | X | X | X | X | X | X | X | X | ✓ |

The BAR and BAR2 rows for SafeTech+ are corrected here: the official matrix lists BAR2, but the devices report BAR (see issue 9 in [known_issues_json_api.md](known_issues_json_api.md)).

The All-in-One+ (dk 160, not part of the matrix) reports the filling volumes CFV, LFV and TRV and the last tapped volume LTV in milliliters instead of liters, e.g. LFV "6600" for a refill of 6.6 l (see issue 10 in [known_issues_json_api.md](known_issues_json_api.md)). The MultiController filling controllers report liters.

## Statistics web services

Every device web service is a method below one path. The statistics have one method per device family:

- URL: `<api_base_url>WebServices/SyrControlWebServiceTest2.asmx/<method>` (form parameter `xml`, same session and checksum as `GetDeviceCollectionStatus`)

| Config attribute | Method |
| ------ | ------ |
| mStatisticAllInOnePlus | GetAllInOnePlusStatistics |
| mStatisticDefault | GetWaterConsumption |
| mStatisticDosingPump | GetDosingPumpStatistics |
| mStatisticHva | GetFillingVolumeConsumption |
| mStatisticHygBox | GetHygBoxStatistics |
| mStatisticHygiene | GetFlushingVolumeConsumption |
| mStatisticLexPlus | GetLexPlusStatistics |
| mStatisticMuCo | GetMuCoStatistics |
| mStatisticNeoSoft | GetNeoSoftStatistics |
| mStatisticSafeFloor | GetSafeFloorStatistics |
| mStatisticSafeTech | GetSafeTechStatistics |
| mStatisticSafeTechPlusV2 | GetSafeTechAzureStatistics |
| mStatisticTrioLs | GetTrioLsStatistics |

Which device kind uses which method has not been verified. The request attributes (`<sh t rtyp unit>`) are only known for:

- GetSafeFloorStatistics: see below
- GetLexPlusStatistics: `t="1"` with `unit="l"` (water) and `t="2"` with `unit="kg"` (salt), `rtyp="1"` (from TA2k/ioBroker.syrconnectapp, not verified)

The integration describes the series of a device family as `SyrConnectStatistic` (method, `t`, `rtyp`, `unit` and the sensor key) in `statistics` of the device profile (`devices/<name>.py`). Only SafeFloor has series so far: the other devices report their values with every status, so Home Assistant builds the history itself.

## SafeFloor measurement history (GetSafeFloorStatistics)

SafeFloor sensors are battery powered. They measure temperature and humidity every `getWMP` seconds (e.g. 21600 = 6 h) but connect to the cloud only every `getRCP` seconds (e.g. 345600 = 4 days, configurable in the app from 1 hour to 2 weeks; shorter intervals cost battery). `GetDeviceCollectionStatus` therefore only returns the latest measurement (`getCEL`, `getHMD`). The measurements in between are available from the cloud web service `GetSafeFloorStatistics`:

- URL: `<api_base_url>WebServices/SyrControlWebServiceTest2.asmx/GetSafeFloorStatistics` (form parameter `xml`, same session and checksum as `GetDeviceCollectionStatus`)
- Request:

  ```xml
  <?xml version="1.0" encoding="utf-8"?>
  <sc>
    <si v="App-3.9.7-de-DE-iOS-iPhone-27.0.0-de.consoft.syr.connect"/>
    <us ug="{session}"/>
    <col><dcl dclg="{dclg}"><sh t="1" rtyp="4" lg="de" rg="DE" unit="°C"/></dcl></col>
    <cs v="{checksum}"/>
  </sc>
  ```

| Attribute | Values | Description |
| --- | --- | --- |
| t | 1, 2 | Measurement:<br>1 = temperature<br>2 = humidity |
| unit | "°C", "%" | **Required.** Without `unit` the response is an empty `<col />`; an invalid unit (e.g. "2") returns the error message below |
| rtyp | 1–4 | Report type:<br>1 = week (6-hour buckets)<br>2 = month (per day)<br>3 = year (per week)<br>4 = raw measurements with timestamps |
| lg | "de", "en" | Language of the app; both values work |
| rg | "DE", "US" | Region of the app; both values work |
| sd | "2026-10-19 15:57:19" | Start date of the window. Ignored in requests. The response contains the start used: now − 6 days in server local time (Europe/Berlin) |
| ed | "2026-10-25 23:59:59" | End date of the window. Ignored in requests. The response contains the end used: end of today in server local time (Europe/Berlin) |
| min | "45.0" | Response only: lowest value in the window |
| max | "58.0" | Response only: highest value in the window |
| avg | "53.0" | Response only: mean value in the window |

- Response for `rtyp="4"` (raw measurements of the last 6 days, timestamps `dt` in UTC, not sorted):

  ```xml
  <sc>
    <col>
      <dcl dclg="{dclg}">
        <sh sd="2026-09-26 14:16:24" ed="2026-10-02 23:59:59" t="1" rtyp="4" lg="de" rg="DE" min="14.6" max="15.8" avg="15.1" unit="°C">
          <sths>
            <sth dt="2026-09-26 14:45:27" v="14.6" />
            <sth dt="2026-09-26 20:45:27" v="14.9" />
            ...
            <sth dt="2026-09-28 14:45:27" v="15.8" />
          </sths>
        </sh>
      </dcl>
    </col>
    <cs v="86A2" />
  </sc>
  ```

| Attribute of `<sth>` | Example | Description |
| --- | --- | --- |
| dt | "2026-09-26 14:45:27" | Time of the measurement in UTC |
| v | "14.6", "58" | Measured value in `unit`; temperature with one decimal, humidity as integer |

- An unknown `dclg` or an invalid `unit` returns `<sc><msg v="An error has occurred." hl="Error" mtid="1" /></sc>`. It has the same `mtid="1"` as a rejected session token, so the integration logs it as an expired session.
- Only the last 6 days are returned. With an upload interval (`getRCP`) above 6 days the older measurements of an upload can not be retrieved with `rtyp="4"`.
- `dt` is UTC: a sensor measuring every hour (`getWMP` = 3600) returned an hourly series without duplicate or missing hour across the change from summer to winter time on 2026-10-25. `sd` and `ed` are local time, and the server compares them with `dt` without converting: the first measurement returned is the first one whose UTC time is after the local `sd`, so the window is 1–2 hours shorter than 6 days.
- The integration fetches the raw measurements every 12 hours and at startup (`SyrConnectStatisticsCoordinator` in `coordinator.py`) and writes them as external statistics `syr_connect:<serial>_getcel_history` and `syr_connect:<serial>_gethmd_history`: one row per hour with measurements (mean, min, max). Every run overwrites the rows of the 6 days again. The sensor entities are not changed. The statistics are cleared when the device or the config entry is removed.

## Further information

- SYR Connect Protocol
  <https://github.com/Richard-Schaller/syrlex2mqtt/blob/main/doc/syrconnect-protocol.md>
- Brief description of the Webservices offered by SYR Connect:  
  <http://syrconnect.de/WebServices/SyrConnectLimexWebService.asmx>
- Githup repository of a project that simulates the SYR Connect cloud for usage in iobroker (German):  
  <https://github.com/eifel-tech/ioBroker.syrconnect>
- Analysis of the network traffic of a SYR LexPlus 10 with the SYR Connect cloud:  
  <https://www.msxfaq.de/sonst/iot/syr_lexplus_10.htm> (German)
- Analysis of the network traffic of a Syr Safe-T Connect with the SYR Connect cloud:  
  <https://www.msxfaq.de/sonst/iot/syr_safe-t_connect.htm> (German)
- SYR Device API: Introduction to JSON API
  <https://iotsyrpublicapi.z1.web.core.windows.net/> (German)
