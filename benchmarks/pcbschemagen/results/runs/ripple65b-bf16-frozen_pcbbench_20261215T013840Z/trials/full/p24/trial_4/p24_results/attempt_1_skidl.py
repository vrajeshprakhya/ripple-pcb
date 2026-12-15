from skidl import *

# ---------------------------------------------------------------
# Nets
# ---------------------------------------------------------------
vbus_in  = Net("VBUS_IN")     # 400 V DC input bus
vbus_filt = Net("VBUS_FILT")  # 400 V DC filtered output bus
pgnd     = Net("PGND")        # Power ground reference

# ---------------------------------------------------------------
# Part templates
# ---------------------------------------------------------------
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_film = Part("test", "C_film", TEMPLATE, footprint="test:C_film")
Inductor_power = Part("test", "Inductor_power", TEMPLATE, footprint="test:Inductor_power")

# ---------------------------------------------------------------
# Input shunt capacitor: VBUS_IN -> PGND
# ---------------------------------------------------------------
c1 = C_film(value="1uF")
c1[1] += vbus_in
c1[2] += pgnd

# ---------------------------------------------------------------
# Output shunt capacitor: VBUS_FILT -> PGND
# ---------------------------------------------------------------
c2 = C_film(value="1uF")
c2[1] += vbus_filt
c2[2] += pgnd

# ---------------------------------------------------------------
# Series power inductor: VBUS_IN -> VBUS_FILT
# Pins 1-6 = Terminal A, pins 7-12 = Terminal B
# ---------------------------------------------------------------
l1 = Inductor_power()
l1[1, 2, 3, 4, 5, 6] += vbus_in
l1[7, 8, 9, 10, 11, 12] += vbus_filt

# ---------------------------------------------------------------
# Damping resistor across the series inductor (anti-resonance)
# ---------------------------------------------------------------
rd = R_0805(value="10")
rd[1] += vbus_in
rd[2] += vbus_filt

ERC()
