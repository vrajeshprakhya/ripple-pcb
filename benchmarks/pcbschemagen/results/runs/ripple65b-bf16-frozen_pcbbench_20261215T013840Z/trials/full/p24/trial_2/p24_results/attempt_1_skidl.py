from skidl import *

# ---------------------------------------------------------------
# Nets
# ---------------------------------------------------------------
vbus_in  = Net("VBUS_IN")     # 400 V DC input
vbus_filt = Net("VBUS_FILT")  # 400 V DC filtered output
pgnd     = Net("PGND")        # Power ground

# ---------------------------------------------------------------
# Part templates
# ---------------------------------------------------------------
R_0805   = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_film   = Part("test", "C_film", TEMPLATE, footprint="test:C_film")
L_power  = Part("test", "Inductor_power", TEMPLATE, footprint="test:Inductor_power")

# ---------------------------------------------------------------
# C1 : input shunt film capacitor  (VBUS_IN -> PGND)
# ---------------------------------------------------------------
c1 = C_film(value="1uF")
c1[1] += vbus_in
c1[2] += pgnd

# ---------------------------------------------------------------
# C2 : output shunt film capacitor (VBUS_FILT -> PGND)
# ---------------------------------------------------------------
c2 = C_film(value="1uF")
c2[1] += vbus_filt
c2[2] += pgnd

# ---------------------------------------------------------------
# L1 : series power inductor
#   Pins 1-6  = Terminal A  -> VBUS_IN
#   Pins 7-12 = Terminal B  -> VBUS_FILT
# ---------------------------------------------------------------
l1 = L_power()
l1[1, 2, 3, 4, 5, 6]  += vbus_in
l1[7, 8, 9, 10, 11, 12] += vbus_filt

# ---------------------------------------------------------------
# R_damp : damping resistor across the inductor (VBUS_IN -> VBUS_FILT)
#   At DC the inductor is a short -> 0 V across R -> 0 W dissipated.
# ---------------------------------------------------------------
r_damp = R_0805(value="100k")
r_damp[1] += vbus_in
r_damp[2] += vbus_filt

ERC()
