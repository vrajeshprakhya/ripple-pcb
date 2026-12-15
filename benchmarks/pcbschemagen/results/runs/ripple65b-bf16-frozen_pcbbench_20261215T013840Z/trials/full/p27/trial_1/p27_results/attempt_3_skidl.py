from skidl import *

# Nets
ip_plus  = Net("IP+")
ip_minus = Net("IP-")
vdd      = Net("VDD")
gnd      = Net("GND")
vref     = Net("VREF")
isense   = Net("ISENSE")

# Templates for passives
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# INA240A1 bidirectional current sense amplifier
u1 = Part("test", "INA240A1", footprint="test:INA240A1")

# Shunt resistor between the two analog sense inputs (pin 8 = IN+, pin 1 = IN-)
r_shunt = R_0805(value="1")

# Input filtering series resistors
r1 = R_0805(value="10")
r2 = R_0805(value="10")

# Input filtering capacitors
c1 = C_0805(value="100nF")
c2 = C_0805(value="100nF")

# Decoupling capacitor
c3 = C_0805(value="100nF")

# --- INA240A1 pin connections ---
u1[1] += r2[2]      # IN- (pin 1) -> series resistor r2
u1[2] += gnd        # GND
u1[3] += gnd        # REF2 -> GND
u1[4] += gnd        # GND
u1[5] += isense     # OUT (pin 5) -> ISENSE
u1[6] += vdd        # V+ (pin 6) -> VDD
u1[7] += vref       # REF1 (pin 7) -> VREF
u1[8] += r1[2]      # IN+ (pin 8) -> series resistor r1

# --- Shunt resistor between sense_plus (pin 8) and sense_minus (pin 1) ---
r_shunt[1] += u1[8]
r_shunt[2] += u1[1]

# --- External shunt terminals IP+ / IP- ---
ip_plus  += r1[1]
ip_minus += r2[1]

# --- Input filter capacitors to GND ---
c1[1] += u1[8]
c1[2] += gnd
c2[1] += u1[1]
c2[2] += gnd

# --- Decoupling capacitor ---
c3[1] += vdd
c3[2] += gnd

ERC()
