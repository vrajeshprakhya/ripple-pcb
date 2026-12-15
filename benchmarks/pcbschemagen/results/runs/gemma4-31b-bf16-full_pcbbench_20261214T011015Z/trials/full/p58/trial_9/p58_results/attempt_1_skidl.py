from skidl import *

# Define nets
vdd = Net("VDD")
gnd = Net("GND")
sense = Net("SENSE")
reset = Net("RESET")

# Templates for passives
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# Instantiate IC
u1 = Part("test", "TPS3808", footprint="test:TPS3808")

# Power and Ground
u1[6] += vdd    # VDD
u1[2] += gnd    # GND

# Decoupling capacitor
c_dec = C_0805(value="100nF")
c_dec[1] += vdd
c_dec[2] += gnd

# Sense circuit: Voltage divider to monitor VDD
# VDD -> R_top -> SENSE -> R_bottom -> GND
r_top = R_0805(value="100k")
r_bottom = R_0805(value="10k")

vdd += r_top[1]
r_top[2] += sense
sense += u1[5]    # Connect SENSE net to IC pin 5
sense += r_bottom[1]
r_bottom[2] += gnd

# Delay timing capacitor
c_delay = C_0805(value="100nF")
u1[4] += c_delay[1] # CT pin
c_delay[2] += gnd

# Manual Reset (MR) - internally pulled to VDD, can be left open or tied to VDD
u1[3] += vdd

# Reset output with pull-up
r_pullup = R_0805(value="10k")
vdd += r_pullup[1]
r_pullup[2] += reset
reset += u1[1]    # RESET pin

ERC()
