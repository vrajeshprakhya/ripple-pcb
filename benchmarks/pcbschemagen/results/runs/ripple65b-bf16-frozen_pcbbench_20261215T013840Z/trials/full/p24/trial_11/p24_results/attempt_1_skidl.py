from skidl import *

# Define nets
VBUS_IN = Net("VBUS_IN")
PGND = Net("PGND")
VBUS_FILT = Net("VBUS_FILT")

# Templates for repeated passives
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_FILM = Part("test", "C_film", TEMPLATE, footprint="test:C_film")
L_PWR = Part("test", "Inductor_power", TEMPLATE, footprint="test:Inductor_power")

# Instantiate components
c1 = C_FILM()                     # Input film capacitor
c2 = C_FILM()                     # Output film capacitor
l1 = L_PWR()                      # Power inductor
r1 = R_0805(value="1k")           # Damping resistor

# Connections
# Input capacitor: VBUS_IN to PGND
c1[1] += VBUS_IN
c1[2] += PGND

# Output capacitor: VBUS_FILT to PGND
c2[1] += VBUS_FILT
c2[2] += PGND

# Inductor: Terminal A (pins 1-6) to VBUS_IN, Terminal B (pins 7-12) to VBUS_FILT
l1[1,2,3,4,5,6] += VBUS_IN
l1[7,8,9,10,11,12] += VBUS_FILT

# Damping resistor across inductor: VBUS_IN to VBUS_FILT
r1[1] += VBUS_IN
r1[2] += VBUS_FILT

ERC()
