from skidl import *

# ---------- Nets ----------
tc_p  = Net("TC+")     # Thermocouple positive input
tc_n  = Net("TC-")     # Thermocouple negative input
vdd   = Net("VDD")     # +5V supply
gnd   = Net("GND")     # Ground
vout  = Net("VOUT")    # Amplified output

# ---------- IC: AD8495 thermocouple amplifier ----------
u1 = Part("test", "AD8495", footprint="test:AD8495")
u1[1] += tc_n          # -IN  -> thermocouple negative
u1[2] += gnd           # REF  -> tied to GND (offset null reference)
u1[3] += gnd           # -Vs  -> negative supply (GND for single supply)
u1[4] += NC            # NC   -> not connected
u1[5] += u1[6]         # SENSE -> OUT (normal operation)
u1[6] += vout          # OUT  -> VOUT
u1[7] += vdd           # +Vs  -> +5V supply
u1[8] += tc_p          # +IN  -> thermocouple positive

# ---------- Decoupling capacitor (100nF between VDD and GND) ----------
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")
c1 = C_0805(value="100nF")
c1[1] += vdd
c1[2] += gnd

ERC()
