from skidl import *

# ---------------------------------------------------------------
# Nets
# ---------------------------------------------------------------
vdd      = Net("VDD")        # 3.3 V supply for the current sensor
gnd      = Net("GND")        # Isolated logic ground of the sensor

line_in  = Net("LINE_IN")    # High-current input line (up to 50 A)
isns_iso = Net("ISNS_ISO")   # Isolated analog output referenced to 3.3 V

# ---------------------------------------------------------------
# Hall-effect isolated current sensor
# ACS37010 integrates:
#   - isolated current path (1 mOhm sense FETs)
#   - galvanic isolation barrier
#   - amplifier producing a ratiometric analog output
# ---------------------------------------------------------------
u1 = Part("test", "ACS37010", footprint="test:ACS37010")
u1[1] += line_in      # IP+  current path input
u1[4] += gnd          # IP-  current path return
u1[5] += gnd          # GND  isolated logic ground
u1[6] += NC           # VREF not used
u1[7] += isn_s_iso    # VOUT isolated analog output  <-- FIXED
u1[8] += vdd          # VDD  3.3 V supply

# ---------------------------------------------------------------
# 100 nF decoupling for the ACS37010 (mandatory)
# ---------------------------------------------------------------
c1 = Part("test", "C", value="100nF", footprint="test:C_0805")
c1[1] += vdd
c1[2] += gnd

ERC()
