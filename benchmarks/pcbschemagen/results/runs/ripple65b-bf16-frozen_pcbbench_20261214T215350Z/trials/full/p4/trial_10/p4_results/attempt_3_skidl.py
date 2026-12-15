from skidl import *

# ---- Nets ----
line_in   = Net("LINE_IN")     # High-current line input
isns_iso  = Net("ISNS_ISO")    # Isolated analog output
vdd_3v3   = Net("VDD_3V3")     # 3.3 V supply for sensor
gnd       = Net("GND")         # Ground

# ---- Current sensor: Hall-effect, integrated isolated current path + amplifier ----
u1 = Part("test", "ACS37010", footprint="test:ACS37010")
u1[1] += line_in        # IP+  - line current input
u1[4] += gnd            # IP-  - current path return
u1[5] += gnd            # GND  - sensor ground
u1[6] += gnd            # VREF - reference (GND => unidirectional output)
u1[7] += isns_iso       # VOUT - isolated analog output
u1[8] += vdd_3v3        # VDD  - 3.3 V supply

# ---- 100nF decoupling between VDD and GND ----
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")
c1 = C_0805(value="100nF")
c1[1] += vdd_3v3
c1[2] += gnd

ERC()
