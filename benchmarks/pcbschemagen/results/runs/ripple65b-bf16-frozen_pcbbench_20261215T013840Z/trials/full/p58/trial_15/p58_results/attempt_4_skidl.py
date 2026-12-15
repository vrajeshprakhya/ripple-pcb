from skidl import *

# Nets
vdd    = Net("VDD")
gnd    = Net("GND")
sense  = Net("SENSE")
reset  = Net("RESET")

# Supervisor IC
u1 = Part("test", "TPS3808", footprint="test:TPS3808")
u1[1] += reset          # RESET: open-drain output (active low)
u1[2] += gnd            # GND
u1[3] += vdd            # MR: tied high (internal pull-up also present)
u1[4] += c_delay[1]     # CT: delay programming
u1[5] += sense          # SENSE: monitored rail
u1[6] += vdd            # VDD: supply

# Open-drain RESET pull-up
r1 = Part("test", "R", value="10k", footprint="test:R_0805")
r1[1] += reset
r1[2] += vdd

# Delay-programming capacitor on CT
c_delay = Part("test", "C", value="100nF", footprint="test:C_0805")
c_delay[2] += gnd

# 100nF decoupling for the IC (VDD to GND)
c1 = Part("test", "C", value="100nF", footprint="test:C_0805")
c1[1] += vdd
c1[2] += gnd

ERC()
