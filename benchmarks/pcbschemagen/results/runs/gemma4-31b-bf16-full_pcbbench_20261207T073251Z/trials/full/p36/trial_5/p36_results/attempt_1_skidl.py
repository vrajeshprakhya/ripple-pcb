from skidl import *

# Define nets
xin  = Net("XIN")
xout = Net("XOUT")
gnd  = Net("GND")

# Templates for passives
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# Instantiate components
# Crystal: Pin 1 and 2 are the quartz terminals
xtal = Part("test", "Crystal", value="8MHz", footprint="test:Crystal")
r_damping = R_0805(value="1k")
c_load1 = C_0805(value="22pF")
c_load2 = C_0805(value="22pF")

# Connections
# Pierce Oscillator loop: XOUT -> Crystal -> R_damping -> XIN
xout += xtal[1]
xtal[2] += r_damping[1]
r_damping[2] += xin

# Load capacitors to ground
xin  += c_load1[1]
c_load1[2] += gnd

xout += c_load2[1]
c_load2[2] += gnd

ERC()
