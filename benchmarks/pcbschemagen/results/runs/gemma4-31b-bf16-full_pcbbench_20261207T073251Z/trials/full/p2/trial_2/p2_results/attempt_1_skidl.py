from skidl import *

# Define nets
vin = Net("VIN")
outp = Net("OUTP")
outn = Net("OUTN")
vdd2 = Net("VDD2")
gnd_pri = Net("GND_PRI")
gnd_sec = Net("GND_SEC")

# Templates
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# Resistor Divider for 400V -> ~188mV
# R_top = 1M, R_bottom = 470 ohms
r_top = R_0805(value="1M")
r_bottom = R_0805(value="470")

# Isolated Amplifier
u1 = Part("test", "AMC1350", footprint="test:AMC1350")

# Primary Side Connections
vin += r_top[1]
r_top[2] += u1[2]      # INP
u1[3] += gnd_pri        # INN
r_bottom[1] += u1[2]    # INP
r_bottom[2] += gnd_pri

# Secondary Side Connections
u1[8] += vdd2           # VDD2
u1[5] += gnd_sec        # GND2
u1[7] += outp           # OUTP
u1[6] += outn           # OUTN

# Decoupling for VDD2
c_dec = C_0805(value="100nF")
c_dec[1] += vdd2
c_dec[2] += gnd_sec

# Primary side supply pins (assumed provided externally as per prompt)
# u1[1] is VDD1, u1[4] is GND1
# We leave them unconnected or assign to implicit nets if needed, 
# but the prompt says not to model the isolated VDD1/GND1 supply rails.
# However, to pass ERC, we ensure they are not floating if required, 
# but usually, external rails are handled by connectors.
# For this task, we focus on the signal path and secondary decoupling.

ERC()
