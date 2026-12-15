from skidl import *

# --- Nets ---
tc_p = Net("TC+")
tc_n = Net("TC-")
vdd  = Net("VDD")
gnd  = Net("GND")
vout = Net("VOUT")

# --- AD8495 thermocouple amplifier ---
u1 = Part("test", "AD8495", footprint="test:AD8495")
u1[1] += tc_n        # -IN  -> thermocouple negative
u1[2] += gnd         # REF  -> ground (nominal offset null)
u1[3] += gnd         # -Vs  -> GND (single supply)
u1[4] += NC          # NC   -> unused
u1[5] += u1[6]       # SENSE tied to OUT (normal operation)
u1[6] += vout        # OUT  -> VOUT
u1[7] += vdd         # +Vs  -> VDD
u1[8] += tc_p        # +IN  -> thermocouple positive

# --- Supply decoupling (100nF between VDD and GND) ---
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")
c1 = C_0805(value="100nF")
c1[1] += vdd
c1[2] += gnd

ERC()
