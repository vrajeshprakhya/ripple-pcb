from skidl import *

# ---------- Nets ----------
tc_p      = Net("TC+")
tc_n      = Net("TC-")
vdd       = Net("VDD")
gnd       = Net("GND")
vout      = Net("VOUT")
ref       = Net("REF")
vdd_half  = Net("VDD_HALF")

# ---------- IC: AD8495 (K-type thermocouple amplifier with CJC) ----------
u1 = Part("test", "AD8495", footprint="test:AD8495")
u1[1] += tc_n        # -IN  -> thermocouple negative
u1[2] += ref         # REF  -> offset null reference (biased at VDD/2)
u1[3] += gnd         # -Vs  -> negative supply (GND for single supply)
u1[4] += NC          # NC   -> no connect
u1[5] += vout        # SENSE-> tied to OUT for normal operation
u1[6] += vout        # OUT  -> amplifier output
u1[7] += vdd         # +Vs  -> positive supply (5V)
u1[8] += tc_p        # +IN  -> thermocouple positive

# ---------- Decoupling capacitor (100nF between VDD and GND) ----------
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")
c1 = C_0805(value="100nF")
c1[1] += vdd
c1[2] += gnd

# ---------- REF bias divider: VDD -> 10k -> VDD/2 -> 10k -> GND ----------
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
r1 = R_0805(value="10k")
r2 = R_0805(value="10k")

vdd     += r1[1]
r1[2]   += vdd_half
r2[1]   += vdd_half
r2[2]   += gnd
ref     += vdd_half

ERC()
