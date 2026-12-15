from skidl import *

# ---------------- Nets ----------------
tc_p   = Net("TC+")        # Thermocouple positive input
tc_n   = Net("TC-")        # Thermocouple negative input
vdd    = Net("VDD")        # 5V supply
gnd    = Net("GND")        # Ground
vout   = Net("VOUT")       # Amplified output (5 mV/degC)
tc_p_f = Net("TC+_FILT")   # Filtered + input to AD8495
tc_n_f = Net("TC-_FILT")   # Filtered - input to AD8495

# ---------------- AD8495: K-type thermocouple amplifier with CJC ----------------
u1 = Part("test", "AD8495", footprint="test:AD8495")
u1[1] += tc_n_f            # -IN  : thermocouple negative
u1[2] += gnd               # REF  : offset adjust reference -> GND
u1[3] += gnd               # -Vs  : negative supply
u1[4] += NC                # NC   : no connect
u1[5] += u1[6]             # SENSE tied to OUT (normal single-ended operation)
u1[6] += vout              # OUT  : amplified output
u1[7] += vdd               # +Vs  : positive supply (5V)
u1[8] += tc_p_f            # +IN  : thermocouple positive

# ---------------- Input protection / filtering ----------------
r1 = Part("test", "R", value="1k", footprint="test:R_0805")
r2 = Part("test", "R", value="1k", footprint="test:R_0805")
c2 = Part("test", "C", value="100nF", footprint="test:C_0805")
c3 = Part("test", "C", value="100nF", footprint="test:C_0805")

# TC+ path: series resistor + RC filter to ground
tc_p   += r1[1]
r1[2]  += tc_p_f
tc_p_f += c2[1]
c2[2]  += gnd

# TC- path: series resistor + RC filter to ground
tc_n   += r2[1]
r2[2]  += tc_n_f
tc_n_f += c3[1]
c3[2]  += gnd

# ---------------- Power decoupling (100nF on every IC supply) ----------------
c1 = Part("test", "C", value="100nF", footprint="test:C_0805")
c1[1] += vdd
c1[2] += gnd

ERC()
