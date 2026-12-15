from skidl import *

# ---- Nets ----
line_in  = Net("LINE_IN")     # High-current line input (50 A)
isns_iso = Net("ISNS_ISO")    # Isolated analog output
vdd_3v3  = Net("VDD_3V3")     # 3.3 V supply
gnd      = Net("GND")         # Ground
vref     = Net("VREF")        # 1.65 V mid-rail reference

# ---- Decoupling for ACS37010 (VDD <-> GND) ----
c1 = Part("test", "C", value="100nF", footprint="test:C_0805")
c1[1] += vdd_3v3
c1[2] += gnd

# ---- VREF = VDD/2 = 1.65 V resistor divider ----
r1 = Part("test", "R", value="10k", footprint="test:R_0805")
r2 = Part("test", "R", value="10k", footprint="test:R_0805")
vdd_3v3 += r1[1]
r1[2]  += vref
vref   += r2[1]
r2[2]  += gnd

# ---- ACS37010: isolated Hall current sensor with integrated current path ----
u1 = Part("test", "ACS37010", footprint="test:ACS37010")
u1[1] += line_in      # IP+ : line current in
u1[4] += gnd          # IP- : line current return (isolated)
u1[5] += gnd          # GND
u1[6] += vref         # VREF : 1.65 V (mid-rail, output centered)
u1[7] += isn_iso      # VOUT : isolated analog output  <-- FIXED
u1[8] += vdd_3v3      # VDD : 3.3 V supply

ERC()
