from skidl import *

# ------------------------------------------------------------------
# Nets
# ------------------------------------------------------------------
line_in    = Net("LINE_IN")      # Input: line current to be measured
isns_iso   = Net("ISNS_ISO")     # Output: isolated analog signal
vdd        = Net("VDD")          # 3.3 V supply for the sensor
gnd        = Net("GND")          # Isolated logic ground
vref       = Net("VREF")         # Reference voltage for sensor midscale
vref_bias  = Net("VREF_BIAS")    # Divider output (VDD/2)
vout_filt  = Net("VOUT_FILT")    # Filtered sensor output

# ------------------------------------------------------------------
# IC: ACS37010 Hall-effect isolated current sensor
# ------------------------------------------------------------------
u1 = Part("test", "ACS37010", footprint="test:ACS37010")
u1[1] += line_in     # IP+  - current path positive input
u1[4] += gnd         # IP-  - current path return
u1[5] += gnd         # GND  - isolated logic ground
u1[6] += vref        # VREF - output reference (midscale = VDD/2)
u1[7] += vout_filt   # VOUT - isolated analog output
u1[8] += vdd         # VDD  - 3.3 V supply

# ------------------------------------------------------------------
# Decoupling: 100 nF between VDD and GND (mandatory for every IC)
# ------------------------------------------------------------------
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")
c1 = C_0805(value="100nF")
c1[1] += vdd
c1[2] += gnd

# ------------------------------------------------------------------
# VREF = VDD/2 via 10k / 10k divider (bidirectional sensing)
# ------------------------------------------------------------------
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
r1 = R_0805(value="10k")
r2 = R_0805(value="10k")
vdd       += r1[1]
r1[2]     += vref_bias
r2[1]     += vref_bias
r2[2]     += gnd
vref_bias += vref

# ------------------------------------------------------------------
# Output RC filter: 1k series + 100nF to GND
# ------------------------------------------------------------------
r3 = R_0805(value="1k")
c2 = C_0805(value="100nF")
vout_filt += r3[1]
r3[2]     += isn_s_iso
c2[1]     += isn_s_iso
c2[2]     += gnd

ERC()
