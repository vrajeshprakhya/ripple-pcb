from skidl import *

# Nets
vin  = Net("VBUS_IN")
vout = Net("VBUS_FILT")
pgnd = Net("PGND")

# Templates for passives and power components
C_film = Part("test", "C_film", TEMPLATE, footprint="test:C_film")
Inductor_power = Part("test", "Inductor_power", TEMPLATE, footprint="test:Inductor_power")
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")

# Instantiate components
c1 = C_film()          # Input film capacitor
c2 = C_film()          # Output film capacitor
l1 = Inductor_power()  # Power inductor
r1 = R_0805(value="4.7")  # Damping resistor

# Connections
# Input capacitor: VBUS_IN to PGND
c1[1] += vin
c1[2] += pgnd

# Output capacitor: VBUS_FILT to PGND
c2[1] += vout
c2[2] += pgnd

# Power inductor: Terminal A (pins 1-6) to VBUS_IN, Terminal B (pins 7-12) to VBUS_FILT
l1[1,2,3,4,5,6] += vin
l1[7,8,9,10,11,12] += vout

# Damping resistor in parallel with inductor: VBUS_IN to VBUS_FILT
r1[1] += vin
r1[2] += vout

ERC()
