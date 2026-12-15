from skidl import *

# Define nets
vdd = Net("VDD")
gnd = Net("GND")
sense = Net("SENSE")
reset = Net("RESET")
div_node = Net("DIV_NODE")

# Define templates
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# Instantiate IC
u1 = Part("test", "TPS3808", footprint="test:TPS3808")

# Instantiate resistors
r1 = R_0805(value="10k")   # top divider
r2 = R_0805(value="6.8k")  # bottom divider
r3 = R_0805(value="10k")   # pull-up on RESET

# Instantiate capacitors
c1 = C_0805(value="100nF") # delay cap
c2 = C_0805(value="100nF") # decoupling cap

# Connect IC pins
u1[1] += reset          # RESET output
u1[2] += gnd            # GND
u1[3] += NC             # MR unused
u1[4] += c1[1]          # CT to delay cap
u1[5] += div_node       # SENSE to divider midpoint
u1[6] += vdd            # VDD supply

# Connect divider
sense += r1[1]
r1[2] += div_node
r2[1] += div_node
r2[2] += gnd

# Connect pull-up
reset += r3[1]
r3[2] += vdd

# Connect delay cap
c1[2] += gnd

# Connect decoupling cap
c2[1] += vdd
c2[2] += gnd

ERC()
