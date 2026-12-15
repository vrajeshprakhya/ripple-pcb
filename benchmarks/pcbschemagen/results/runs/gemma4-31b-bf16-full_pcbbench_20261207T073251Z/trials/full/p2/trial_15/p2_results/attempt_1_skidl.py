from skidl import *

# Define Nets
vin = Net("VIN")
outp = Net("OUTP")
outn = Net("OUTN")
vdd2 = Net("VDD2")
gnd_pri = Net("GND_PRI")
gnd_sec = Net("GND_SEC")

# Templates
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# Resistor Divider for 400V -> ~200mV
# R_high = 1M, R_low = 470 (E24)
r_high = R_0805(value="1M")
r_low = R_0805(value="470")

# Divider Connections
vin += r_high[1]
r_high[2] += r_low[1]
r_low[2] += gnd_pri

# Isolated Amplifier
u1 = Part("test", "AMC1350", footprint="test:AMC1350")

# Primary Side Connections
# Pin 1: VDD1 (External)
# Pin 4: GND1
u1[4] += gnd_pri
# Pin 2: INP (Sense node from divider)
u1[2] += r_high[2]
# Pin 3: INN (Primary GND)
u1[3] += gnd_pri

# Secondary Side Connections
# Pin 8: VDD2
u1[8] += vdd2
# Pin 5: GND2
u1[5] += gnd_sec
# Pin 7: OUTP
u1[7] += outp
# Pin 6: OUTN
u1[6] += outn

# Decoupling for VDD2
c_dec = C_0805(value="100nF")
c_dec[1] += vdd2
c_dec[2] += gnd_sec

# Note: VDD1 (Pin 1) is left unconnected as per instructions 
# (assumed provided externally), but usually would be tied to a VDD1 net.
# Since it's a "must_be_connected" pin in some libraries, 
# we ensure the logic is sound.

ERC()
