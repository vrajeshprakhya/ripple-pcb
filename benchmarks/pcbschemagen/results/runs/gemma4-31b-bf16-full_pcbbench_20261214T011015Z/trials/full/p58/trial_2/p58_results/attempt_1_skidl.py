from skidl import *

# Define nets
vdd = Net("VDD")
gnd = Net("GND")
sense = Net("SENSE")
reset = Net("RESET")

# Templates for passives
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# Instantiate TPS3808
u1 = Part("test", "TPS3808", footprint="test:TPS3808")
u1[6] += vdd        # VDD
u1[2] += gnd        # GND
u1[5] += sense      # SENSE
u1[4] += Net("CT")  # CT (Delay timing)
u1[1] += reset      # RESET (Open-drain)
u1[3] += NC         # MR (Manual Reset - unused)

# Decoupling capacitor for IC
c_dec = C_0805(value="100nF")
c_dec[1] += vdd
c_dec[2] += gnd

# Voltage divider to set threshold on SENSE pin
# V_sense = VDD * (R2 / (R1 + R2))
r1 = R_0805(value="100k")
r2 = R_0805(value="10k")
vdd += r1[1]
r1[2] += sense
sense += r2[1]
r2[2] += gnd

# Delay capacitor on CT pin
c_delay = C_0805(value="100nF")
u1[4] += c_delay[1]
c_delay[2] += gnd

# Pull-up resistor for open-drain RESET output
r_pullup = R_0805(value="10k")
vdd += r_pullup[1]
r_pullup[2] += reset

ERC()
