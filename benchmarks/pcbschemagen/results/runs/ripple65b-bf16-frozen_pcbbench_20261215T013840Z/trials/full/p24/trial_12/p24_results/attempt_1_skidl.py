from skidl import *

# Nets
vin  = Net("VBUS_IN")
vout = Net("VBUS_FILT")
pgnd = Net("PGND")

# Film capacitors (1uF 750V MKP) - input and output shunt elements
C_film = Part("test", "C_film", TEMPLATE, footprint="test:C_film")
c1 = C_film(value="1uF")   # input cap
c2 = C_film(value="1uF")   # output cap

# Power inductor (PQ32/30 core, 12 terminals)
l1 = Part("test", "Inductor_power", footprint="test:Inductor_power")

# Damping resistor across the inductor
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
r1 = R_0805(value="100")

# --- Connections ---

# Input shunt capacitor: VBUS_IN -> PGND
c1[1] += vin
c1[2] += pgnd

# Series power inductor: terminal A -> VBUS_IN, terminal B -> VBUS_FILT
l1[1, 2, 3, 4, 5, 6] += vin
l1[7, 8, 9, 10, 11, 12] += vout

# Output shunt capacitor: VBUS_FILT -> PGND
c2[1] += vout
c2[2] += pgnd

# Damping resistor across the inductor (R || L)
r1[1] += vin
r1[2] += vout

ERC()
