from skidl import *

# ---------- Nets ----------
LINE_IN  = Net("LINE_IN")     # Line current input
ISNS_ISO = Net("ISNS_ISO")    # Isolated analog output
vdd      = Net("VDD")         # 3.3 V supply
gnd      = Net("GND")         # Ground
vref     = Net("VREF")        # Internal reference (VDD/2)

# ---------- IC: Hall-effect isolated current sensor ----------
u1 = Part("test", "ACS37010", footprint="test:ACS37010")
u1[1] += LINE_IN      # IP+  - line current in
u1[4] += gnd          # IP-  - current return
u1[5] += gnd          # GND  - logic ground
u1[6] += vref         # VREF - internal reference output
u1[7] += ISNS_ISO     # VOUT - isolated analog output
u1[8] += vdd          # VDD  - 3.3 V supply

# ---------- Passives ----------
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# Decoupling capacitor: VDD <-> GND (required for every IC)
c1 = C_0805(value="100nF")
c1[1] += vdd
c1[2] += gnd

# Reference stabilizing capacitor: VREF <-> GND
c2 = C_0805(value="100nF")
c2[1] += vref
c2[2] += gnd

ERC()
