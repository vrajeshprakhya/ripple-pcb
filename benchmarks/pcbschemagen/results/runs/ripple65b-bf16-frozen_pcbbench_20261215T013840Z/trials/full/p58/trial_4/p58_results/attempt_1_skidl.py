from skidl import *

# Nets
vdd   = Net("VDD")
gnd   = Net("GND")
sense = Net("SENSE")
reset = Net("RESET")

# IC: TPS3808 voltage supervisor
u1 = Part("test", "TPS3808", footprint="test:TPS3808")

# Passives
c1 = Part("test", "C", value="100nF", footprint="test:C_0805")  # VDD decoupling
c2 = Part("test", "C", value="100nF", footprint="test:C_0805")  # CT delay capacitor
r1 = Part("test", "R", value="10k",   footprint="test:R_0805")  # RESET pull-up
r2 = Part("test", "R", value="1.6k",  footprint="test:R_0805")  # Threshold divider (top)
r3 = Part("test", "R", value="10k",   footprint="test:R_0805")  # Threshold divider (bottom)
r4 = Part("test", "R", value="10k",   footprint="test:R_0805")  # MR pull-up

# IC connections
u1[1] += reset      # RESET output (open-drain)
u1[2] += gnd        # GND
u1[3] += r4[2]      # MR (manual reset, active low)
u1[4] += c2[1]      # CT (delay programming)
u1[5] += sense      # SENSE (voltage monitor input)
u1[6] += vdd        # VDD supply

# Decoupling capacitor
c1[1] += vdd
c1[2] += gnd

# Delay capacitor
c2[2] += gnd

# Reset pull-up
r1[1] += vdd
r1[2] += reset

# Threshold divider: VDD -> R2 -> SENSE -> R3 -> GND
r2[1] += vdd
r2[2] += sense
r3[1] += sense
r3[2] += gnd

# MR pull-up
r4[1] += vdd

ERC()
