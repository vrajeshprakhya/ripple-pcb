from skidl import *

# ============================================================
#  Isolated Hall-Effect Line Current Sensor (ACS37010)
#  Input : LINE_IN  (50 A line current through integrated path)
#  Output: ISNS_ISO (isolated 3.3 V analog signal)
# ============================================================

# ---------------- Nets ----------------
line_in  = Net("LINE_IN")     # High-current input line (50 A)
isns_iso = Net("ISNS_ISO")    # Isolated analog output (3.3 V domain)
vdd_33   = Net("VDD_33")      # 3.3 V supply for sensor
gnd      = Net("GND")         # Isolated-side ground (sensor supply/output ref)
vref     = Net("VREF")        # Midscale reference (VDD/2)

# ---------------- ACS37010 : Hall-effect isolated current sensor ----------------
# Integrated current path (IP+/IP-) + integrated isolation barrier + amplifier.
u1 = Part("test", "ACS37010", footprint="test:ACS37010")
u1[1] += line_in    # IP+ : current path input
u1[4] += gnd        # IP- : current path return (primary side of internal isolation)
u1[5] += gnd        # GND : isolated-side ground
u1[8] += vdd_33     # VDD : 3.3 V supply
u1[6] += vref       # VREF: midscale reference (VDD/2 for bidirectional)
u1[7] += isns_iso   # VOUT: isolated analog output

# ---------------- VREF = VDD/2 divider (bidirectional zero point) ----------------
r1 = Part("test", "R", value="10k", footprint="test:R_0805")
r2 = Part("test", "R", value="10k", footprint="test:R_0805")
vdd_33 += r1[1]
r1[2]  += r2[1]
r2[2]  += gnd
r1[2]  += vref

# ---------------- VDD decoupling (100nF, mandatory) ----------------
c1 = Part("test", "C", value="100nF", footprint="test:C_0805")
c1[1] += vdd_33
c1[2] += gnd

# ---------------- Output RC filter for isolated analog signal ----------------
c2 = Part("test", "C", value="100nF", footprint="test:C_0805")
c2[1] += isns_iso
c2[2] += gnd

ERC()
