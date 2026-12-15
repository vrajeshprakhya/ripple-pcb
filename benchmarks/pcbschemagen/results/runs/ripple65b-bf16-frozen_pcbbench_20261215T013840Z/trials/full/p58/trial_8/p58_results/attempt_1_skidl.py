from skidl import *

# Define nets
vdd   = Net("VDD")
gnd   = Net("GND")
sense = Net("SENSE")
reset = Net("RESET")

# Instantiate TPS3808
u1 = Part("test", "TPS3808", footprint="test:TPS3808")

# Passive templates
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# Resistors
r1 = R_0805(value="15k")   # VDD to SENSE (threshold divider)
r2 = R_0805(value="10k")   # SENSE to GND (threshold divider)
r3 = R_0805(value="10k")   # RESET pull-up

# Capacitors
c1 = C_0805(value="100nF") # Decoupling
c2 = C_0805(value="10uF")  # Delay programming

# Connect threshold divider
vdd   += r1[1]
r1[2] += sense
sense += r2[1]
r2[2] += gnd

# Connect RESET pull-up
reset += r3[1]
r3[2] += vdd

# Connect decoupling capacitor
c1[1] += vdd
c1[2] += gnd

# Connect delay capacitor
c2[1] += u1[4]
c2[2] += gnd

# Connect TPS3808 pins
u1[6] += vdd        # VDD
u1[2] += gnd        # GND
u1[5] += sense      # SENSE
u1[1] += reset      # RESET (open-drain)
u1[3] += NC         # MR (unused, internally pulled to VDD)

ERC()
