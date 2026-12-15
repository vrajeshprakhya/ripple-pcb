USB 5V ──► [TPD4E05U06 ESD] ──► D+/D- ──┐
   │                                     ├──► BQ25895 ──► BAT (4.2V)
   │                                     │         │
   │                                     │         ├──► SYS output
   │                                     │         │
   │                                     │         └── SW ──► L ──► GND (buck)
   │                                     │
   └─────────────────────────────────────┘
                                   │
VBUS ──► TLV1117-33 ──► 3.3V ──► INA226 ──► monitors BAT voltage via I²C
