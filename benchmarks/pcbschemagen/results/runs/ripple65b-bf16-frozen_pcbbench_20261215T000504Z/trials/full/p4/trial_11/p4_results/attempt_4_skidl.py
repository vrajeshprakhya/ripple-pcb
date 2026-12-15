from skidl import *

# ------------------------------------------------------------------
# Nets
# ------------------------------------------------------------------
line_in  = Net("LINE_IN")     # High-current input terminal
isns_iso = Net("ISNS_ISO")    # Isolated analog output
vdd      = Net("VDD")         # 3.3V supply
gnd      = Net("GND")         # Low-voltage (isolated/secondary) ground
vref     = Net("VREF")        # Mid-scale reference for bidirectional sensing

# ------------------------------------------------------------------
# Hall-effect current sensor with integrated isolated current path
# and internal amplifier (isolation barrier provided on-chip)
# ------------------------------------------------------------------
u1 = Part("test", "ACS37010", footprint="test:ACS37010")
u1[1] += line_in      # IP+  - current path input (high-current terminal)
u1[4] += gnd          # IP-  - current path return (primary domain)
u1[5] += gnd          # GND  - secondary ground
u1[6] += vref         # VREF - output zero-point / mid-scale reference
u1[7] += isn_s_iso    # VOUT - isolated analog output  <-- ISNS_ISO
u1[8] += vdd          # VDD  - 3.3V supply

# ------------------------------------------------------------------
# Mandatory 100nF decoupling between VDD and GND for the IC
# ------------------------------------------------------------------
c1 = Part("test", "C", value="100nF", footprint="test:C_0805")
c1[1] += vdd
c1[2] += gnd

# ------------------------------------------------------------------
# VREF = VDD/2 divider (10k / 10k) for bidirectional line-current
# sensing.  Output sits at midscale (1.65V) at zero current.
# ------------------------------------------------------------------
r1 = Part("test", "R", value="10k", footprint="test:R_0805")
r2 = Part("test", "R", value="10k", footprint="test:R_0805")
c2 = Part("test", "C", value="100nF", footprint="test:C_0805")

vdd   += r1[1]
r1[2] += vref
r2[1] += vref
r2[2] += gnd
vref  += c2[1]
c2[2] += gnd

# ------------------------------------------------------------------
# Output RC low-pass filter (1k + 100nF -> ~1.6 kHz) to clean the
# isolated analog signal presented on ISNS_ISO
# ------------------------------------------------------------------
r3 = Part("test", "R", value="1k", footprint="test:R_0805")
c3 = Part("test", "C", value="100nF", footprint="test:C_0805")

u1[7] += r3[1]
r3[2] += isn_s_iso
isns_iso += c3[1]
c3[2] += gnd

ERC()
