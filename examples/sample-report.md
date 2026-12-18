# Sanitization report: DEMO-001

- Serial number: `FICTIONAL-00001` (fictional)
- Disposition: **PASSED**

## Facts

- fans: healthy
- firmware: 1.0.0
- model: DEMO-SWITCH-48
- ports_down: 2
- ports_total: 48
- ports_up: 46
- power: healthy
- temperature: normal

## Events

- `identify` — completed: model=DEMO-SWITCH-48 firmware=1.0.0
- `prepare` — completed: device ready for sanitization
- `clear-prior-owner-data` — completed: prior-owner data cleared; system image retained
- `validate-ports` — completed: ports_total=48 ports_up=46 ports_down=2
- `collect-properties` — completed: power=healthy fans=healthy temperature=normal
- `final-reset` — completed: device returned to first-boot state
