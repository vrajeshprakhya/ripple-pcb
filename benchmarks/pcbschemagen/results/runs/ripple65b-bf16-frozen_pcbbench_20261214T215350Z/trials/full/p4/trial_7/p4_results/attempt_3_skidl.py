from skidl import *

# ------------------------------------------------------------------
# Nets
# ------------------------------------------------------------------
line_in  = Net("LINE_IN")      # Input current path (50 A line current)
isns_iso = Net("ISNS_ISO")     # Isolated analog output (0-3.3 V)
vdd      = Net("VDD")          # 3.3 V supply rail
gnd      = Net("GND")          # Ground

# ------------------------------------------------------------------
# Hall-effect isolated current sensor
# ACS37010 integrates: isolated current path (IP+/IP-), Hall element,
# isolation barrier, and analog amplifier (all on-chip).
# ------------------------------------------------------------------
u1 = Part("test", "ACS37010", footprint="test:ACS37010")

u1[1] += line_in     # IP+  : current path input  (LINE_IN)
u1[4] += gnd         # IP-  : current path return
u1[5] += gnd         # GND  : sensor ground
u1[6] += NC          # VREF : unused reference output
u1[7] += isns_iso    # VOUT : isolated analog output
u1[8] += vdd         # VDD  : 3.3 V supply

# ------------------------------------------------------------------
# 100 nF decoupling between VDD and GND (required for every IC)
# ------------------------------------------------------------------
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")
c1 = C_0805(value="100nF")
c1[1] += vdd
c1[2] += gnd

ERC()
