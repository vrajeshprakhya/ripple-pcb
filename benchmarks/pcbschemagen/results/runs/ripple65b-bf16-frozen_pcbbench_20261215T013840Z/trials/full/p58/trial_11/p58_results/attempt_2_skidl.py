from skidl import *

# Define nets
vdd = Net("VDD")
gnd = Net("GND")
sense = Net("SENSE")
reset = Net("RESET")
sense_div_mid = Net("SENSE_DIV_MID")

# Define passive templates
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# Instantiate passives
r1 = R_0805(value="10k")   # Upper divider resistor
r2 = R_0805(value="10k")   # Lower divider resistor
r3 = R_0805(value="10k")   # RESET pull-up
c1 = C_0805(value="100nF") # VDD decoupling
c2 = C_0805(value="10nF")  # CT delay programming

# Instantiate TPS3808
u1 = Part("test", "TPS3808", footprint="test:TPS3808")

# Connect TPS3808 pins
u1[1] += reset          # RESET output (open-drain)
u1[2] += gnd            # GND
u1[3] += vdd            # MR (manual reset, active low, tied to VDD)
u1[4] += c2[1]          # CT to delay capacitor
u1[5] += sense_div_mid  # SENSE to divider midpoint
u1[6] += vdd            # VDD supply

# Threshold divider: SENSE -> R1 -> sense_div_mid -> R2 -> GND
sense += r1[1]
r1[2] += sense_div_mid
sense_div_mid += r2[1]
r2[2] += gnd

# RESET pull-up to VDD
reset += r3[1]
r3[2] += vdd

# VDD decoupling capacitor
c1[1] += vdd
c1[2] += gnd

# CT delay capacitor to GND
c2[2] += gnd

ERC()
