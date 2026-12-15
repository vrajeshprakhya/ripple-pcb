from skidl import *

# ------------------------------------------------------------------
# Nets
# ------------------------------------------------------------------
vdd   = Net("VDD")     # 3.3V supply input
gnd   = Net("GND")     # Ground
sense = Net("SENSE")   # Monitored supply rail input
reset = Net("RESET")   # Open-drain active-low reset output
mr    = Net("MR")      # Manual reset input (active low)
ct    = Net("CT")      # Delay programming node

# ------------------------------------------------------------------
# TPS3808 voltage supervisor / watchdog
# ------------------------------------------------------------------
u1 = Part("test", "TPS3808", footprint="test:TPS3808")
u1[1] += reset   # RESET: open-drain active-low output
u1[2] += gnd     # GND
u1[3] += mr      # MR: manual reset input (active low, internal pull-up)
u1[4] += ct      # CT: delay time programming
u1[5] += sense   # SENSE: voltage sense input (monitors supply rail)
u1[6] += vdd     # VDD: supply voltage (0.4V to 6.5V)

# ------------------------------------------------------------------
# Passive templates
# ------------------------------------------------------------------
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# ------------------------------------------------------------------
# 100nF decoupling capacitor between VDD and GND
# ------------------------------------------------------------------
c1 = C_0805(value="100nF")
c1[1] += vdd
c1[2] += gnd

# ------------------------------------------------------------------
# RESET pull-up (open-drain output -> 3.3V logic level)
# ------------------------------------------------------------------
r1 = R_0805(value="10k")
r1[1] += reset
r1[2] += vdd

# ------------------------------------------------------------------
# MR pull-up to VDD (allows future external manual reset button)
# ------------------------------------------------------------------
r2 = R_0805(value="10k")
r2[1] += mr
r2[2] += vdd

# ------------------------------------------------------------------
# CT delay programming capacitor (~1.25s delay)
# ------------------------------------------------------------------
c2 = C_0805(value="100nF")
c2[1] += ct
c2[2] += gnd

ERC()
