from skidl import *

# ------------------------------------------------------------------
# Nets
# ------------------------------------------------------------------
LINE_IN  = Net("LINE_IN")     # High-voltage line current input (50 A path)
ISNS_ISO = Net("ISNS_ISO")    # Isolated analog output (0-3.3 V)
VDD_3V3  = Net("VDD_3V3")     # 3.3 V supply for the sensor
GND      = Net("GND")         # Sensor-side ground
VREF     = Net("VREF")        # VDD/2 reference for bidirectional sensing

# ------------------------------------------------------------------
# Passive templates
# ------------------------------------------------------------------
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# ------------------------------------------------------------------
# Hall-effect isolated current sensor (integrated isolation + amplifier)
# ------------------------------------------------------------------
u1 = Part("test", "ACS37010", footprint="test:ACS37010")
u1[1] += LINE_IN      # IP+  - line current in
u1[4] += GND          # IP-  - current return
u1[5] += GND          # GND
u1[6] += VREF         # VREF - mid-supply reference (bidirectional)
u1[7] += ISNS_ISO     # VOUT - isolated analog output
u1[8] += VDD_3V3      # VDD

# ------------------------------------------------------------------
# 100 nF decoupling for the sensor (VDD <-> GND)
# ------------------------------------------------------------------
c1 = C_0805(value="100nF")
c1[1] += VDD_3V3
c1[2] += GND

# ------------------------------------------------------------------
# VREF = VDD_3V3 / 2 divider (10k / 10k)
# ------------------------------------------------------------------
r1 = R_0805(value="10k")
r2 = R_0805(value="10k")
VDD_3V3 += r1[1]
r1[2]    += VREF
VREF    += r2[1]
r2[2]    += GND

ERC()
