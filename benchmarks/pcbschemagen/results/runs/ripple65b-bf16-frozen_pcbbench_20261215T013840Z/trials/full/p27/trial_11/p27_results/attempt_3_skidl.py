from skidl import *

# ------------------------------------------------------------------
# Nets
# ------------------------------------------------------------------
vdd    = Net("VDD")
gnd    = Net("GND")
vref   = Net("VREF")
ip_pos = Net("IP+")
ip_neg = Net("IP-")
isense = Net("ISENSE")

# Internal filtered input nodes
filt_pos = Net("FILT_POS")
filt_neg = Net("FILT_NEG")

# ------------------------------------------------------------------
# INA240A1 current sense amplifier
#   Pin 1: IN-   (load side of shunt)
#   Pin 2: GND
#   Pin 3: REF2
#   Pin 4: GND
#   Pin 5: OUT
#   Pin 6: V+
#   Pin 7: REF1
#   Pin 8: IN+   (supply side of shunt)
# ------------------------------------------------------------------
u1 = Part("test", "INA240A1", footprint="test:INA240A1")
u1[1] += filt_neg   # IN-
u1[2] += gnd        # GND
u1[3] += vref       # REF2
u1[4] += gnd        # GND
u1[5] += isense     # OUT
u1[6] += vdd        # V+
u1[7] += vref       # REF1
u1[8] += filt_pos   # IN+

# ------------------------------------------------------------------
# Passives
# ------------------------------------------------------------------
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# Shunt resistor between IP+ and IP- (sense_plus / sense_minus)
r3 = R_0805(value="1")

# Input filter series resistors (10 ohm E24)
r1 = R_0805(value="10")
r2 = R_0805(value="10")

# Input filter capacitors to ground (100 nF)
c1 = C_0805(value="100nF")
c2 = C_0805(value="100nF")

# Decoupling capacitor for the IC (100 nF)
c3 = C_0805(value="100nF")

# ------------------------------------------------------------------
# Shunt resistor: IP+ -> R3 -> IP-
# ------------------------------------------------------------------
ip_pos += r3[1]
r3[2]  += ip_neg

# ------------------------------------------------------------------
# Input filter connections
# ------------------------------------------------------------------
ip_pos += r1[1]
r1[2]  += filt_pos
filt_pos += c1[1]
c1[2]  += gnd

ip_neg += r2[1]
r2[2]  += filt_neg
filt_neg += c2[1]
c2[2]  += gnd

# ------------------------------------------------------------------
# Decoupling: VDD to GND at the IC
# ------------------------------------------------------------------
c3[1] += vdd
c3[2] += gnd

ERC()
