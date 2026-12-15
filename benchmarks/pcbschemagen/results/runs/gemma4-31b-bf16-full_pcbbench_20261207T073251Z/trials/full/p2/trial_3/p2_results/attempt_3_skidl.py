from skidl import *

# Define Nets
vin = Net("VIN")
outp = Net("OUTP")
outn = Net("OUTN")
vdd1 = Net("VDD1")      # Primary side supply
vdd2 = Net("VDD2")      # Secondary side supply
gnd_pri = Net("GND_PRI") # Primary side ground
gnd_sec = Net("GND_SEC") # Secondary side ground

# Templates
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# Resistor Divider to scale 400V -> ~188mV
r_top = R_0805(value="1M")
r_bottom = R_0805(value="470")

# Divider connections
vin += r_top[1]
r_top[2] += r_bottom[1]
r_bottom[2] += gnd_pri

# Sense node
v_sense = Net("V_SENSE")
v_sense += r_top[2]

# Isolated Amplifier
u1 = Part("test", "AMC1350", footprint="test:AMC1350")

# Primary Side Connections
u1[1] += vdd1        # VDD1
u1[4] += gnd_pri     # GND1
u1[2] += v_sense     # INP
u1[3] += gnd_pri     # INN

# Secondary Side Connections
u1[8] += vdd2        # VDD2
u1[5] += gnd_sec     # GND2
u1[7] += outp        # OUTP
u1[6] += outn        # OUTN

# Decoupling for VDD1 (Primary)
c_dec1 = C_0805(value="100nF")
c_dec1[1] += vdd1
c_dec1[2] += gnd_pri

# Decoupling for VDD2 (Secondary)
c_dec2 = C_0805(value="100nF")
c_dec2[1] += vdd2
c_dec2[2] += gnd_sec

ERC()
