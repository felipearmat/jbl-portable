# JBL Portable for Home Assistant

Battery, charging state and connectivity of **JBL portable speakers** in Home Assistant, over Bluetooth Low
Energy (directly or through an ESPHome-compatible Bluetooth proxy). Local only: no cloud, no account.
Not affiliated with JBL or Harman.

This is a fork of [hudsonbrendon/jbl-charge5](https://github.com/hudsonbrendon/jbl-charge5) (MIT), extended
from the Charge 5 to other models that speak the same BLE control protocol (the "JBL Portable" app protocol:
GATT service `65786365-6c70-6f69-6e74-2e636f6d0000`, `0xAA` frames).

## Tested models

| Model | Status | Notes |
|---|---|---|
| JBL Charge 5 | tested by the original project | full feature set (EQ, feedback tones, channel, play sound, counters) |
| JBL Flip 6 | tested | battery, charging (validated: 60 → 100 % while charging, in 1 h 30), source, model, MAC, counters |
| JBL Flip 4 | tested | battery, charging, source, model, MAC only; needs acknowledged writes and sends all info in one frame. Battery validated against the LEDs (70 % = 4 of 5). It answers slowly and is easily out of range of a proxy; old values are now hidden after 3 h without an answer |
| Other JBL speakers | **untested** | any speaker whose name starts with `JBL` or that advertises the service above is offered in the setup; it may or may not answer |

Only these three models were tested. Other JBL models are offered for setup but may behave differently;
newer generations may use a different protocol. Reports are welcome.

Notes from testing:
- The battery level (token `0x44`, bit 7 = charging) can jump while the speaker charges on a weak or shared
  charger; on a dedicated charger it rises steadily.
- A reading not refreshed for 3 hours is shown as unavailable instead of the last value.
- Each poll is a short BLE connection. The default interval is 10 minutes, to stay light next to an A2DP audio
  stream on the same phone/proxy.

## Install

Copy `custom_components/jbl_portable` into your Home Assistant `custom_components` folder, restart, then add
**JBL Portable** under Settings → Devices & services (the speaker must be on and in range of a Bluetooth adapter
or proxy with active connections).

## Protocol notes

See [docs/PROTOCOL.md](docs/PROTOCOL.md) and [docs/APK_PROTOCOL.md](docs/APK_PROTOCOL.md) (from the original
project). Differences found here:
- Flip 6 (model `0x204F`): same tokens as the Charge 5, one token per `0x12` frame.
- Flip 4 (model `0x1ED1`): a single `0x12` frame with all tokens (`00 C1 <len> <name> 42 <2> 43 <1> 44 <1> 46 <1>
  47 <1> 48 <6>`); it ignores writes without response, and only Speaker-Info (`AA 11`) is polled.

## License

MIT. Original work © Hudson Brendon; changes in this fork under the same license.
