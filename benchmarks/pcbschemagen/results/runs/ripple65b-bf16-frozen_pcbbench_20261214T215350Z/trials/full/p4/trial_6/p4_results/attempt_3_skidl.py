from skidl import *

# ============================================================
#  Hall-Effect Isolated Current Sensing Circuit (ACS37010)
#  Input : LINE_IN   (50 V line, current path)
#  Output: ISNS_ISO  (isolated analog, 3.3 V domain)
# ============================================================

# ---------------- Nets ----------------
line_in  = Net("LINE_IN")     # 50 V line / current path input
isns_iso = Net("ISNS_ISO")    # Isolated analog output (3.3 V domain)
vdd_3v3  = Net("VDD_3V3")     # 3.3 V supply (isolated domain)
gnd      = Net("GND")         # Ground (isolated domain)
vref     = Net("VREF")        # VDD/2 reference for bidirectional sensing

# ---------------- Templates ----------------
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# ---------------- Components ----------------
# u1: ACS37010 Hall-effect isolated current sensor
u1 = Part("test", "ACS37010", footprint="test:ACS37010")
# IP+ (pin 1) carries the line current into the sensor
u1[1] += line_in
# IP- (pin 4) returns the current out of the sensor
u1[4] += gnd
# GND (pin 5) -> isolated domain ground
u1[5] += gnd
# VREF (pin 6) -> VDD/2 for bidirectional (signed) current output
u1[6] += vref
# VOUT (pin 7) -> isolated analog output
u1[7] += isn
# VDD (pin 8) -> 3.3 V supply
u1[8] += vdd_3v3

# 100 nF decoupling between VDD and GND (required for every IC)
c1 = C_0805(value="100nF")
c1[1] += vdd_3v3
c1[2] += gnd

# ---------------- VREF = VDD/2 divider (10k / 10k) ----------------
r1 = R_0805(value="10k")
r2 = R_0805(value="10k")
vdd_3v3 += r1[1]
r1[2] += r2[1]
r2[2] += gnd
r2[1] += vref
r1[2] += vref

# ---------------- ERC ----------------
ERC()
