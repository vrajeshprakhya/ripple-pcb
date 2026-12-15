from skidl import *

# ------------------------------------------------------------------
# Nets
# ------------------------------------------------------------------
LINE_IN  = Net("LINE_IN")     # Line current input (high side of sensed path)
ISNS_ISO = Net("ISNS_ISO")    # Isolated analog output
vdd      = Net("VDD")         # 3.3 V supply
gnd      = Net("GND")         # Ground
vref     = Net("VREF")        # VDD/2 reference for the Hall sensor

# ------------------------------------------------------------------
# Passive templates
# ------------------------------------------------------------------
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# ------------------------------------------------------------------
# ACS37010 - Hall-effect current sensor (integrated isolated path
# and amplifier).  Pins: 1=IP+, 4=IP-, 5=GND, 6=VREF, 7=VOUT, 8=VDD
# ------------------------------------------------------------------
acs = Part("test", "ACS37010", footprint="test:ACS37010")
acs[1] += LINE_IN        # IP+  -> line input (high side of current path)
acs[4] += gnd            # IP-  -> current return
acs[5] += gnd            # GND
acs[6] += vref           # VREF -> VDD/2 reference
acs[7] += ISNS_ISO       # VOUT -> isolated analog output
acs[8] += vdd            # VDD  -> 3.3 V supply

# ------------------------------------------------------------------
# VREF = VDD/2 reference divider (10k / 10k)
# ------------------------------------------------------------------
r1 = R_0805(value="10k")
r2 = R_0805(value="10k")
vdd  += r1[1]
r1[2] += r2[1]
r2[2] += gnd
r1[2] += vref            # divider midpoint -> VREF

# ------------------------------------------------------------------
# 100 nF decoupling between VDD and GND (required for every IC)
# ------------------------------------------------------------------
c1 = C_0805(value="100nF")
vdd += c1[1]
gnd += c1[2]

ERC()
