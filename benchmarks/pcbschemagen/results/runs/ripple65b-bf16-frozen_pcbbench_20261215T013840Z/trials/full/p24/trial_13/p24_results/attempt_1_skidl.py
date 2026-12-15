from skidl import *

# ---------------------------------------------------------------
# Nets
# ---------------------------------------------------------------
vbus_in   = Net("VBUS_IN")     # 400 V DC bus input
vbus_filt = Net("VBUS_FILT")   # 400 V filtered output
pgnd      = Net("PGND")        # Power ground
vbus_damp = Net("VBUS_DAMP")   # Intermediate node of RC damping network

# ---------------------------------------------------------------
# Templates
# ---------------------------------------------------------------
R_0805   = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_film   = Part("test", "C_film", TEMPLATE, footprint="test:C_film")
L_power  = Part("test", "Inductor_power", TEMPLATE, footprint="test:Inductor_power")

# ---------------------------------------------------------------
# C1 - input film capacitor (VBUS_IN to PGND)
# ---------------------------------------------------------------
c1 = C_film(value="1uF")
c1[1] += vbus_in
c1[2] += pgnd

# ---------------------------------------------------------------
# L1 - power inductor (VBUS_IN to VBUS_FILT)
# Pins 1-6 = Terminal A, pins 7-12 = Terminal B
# ---------------------------------------------------------------
l1 = L_power()
l1[1,2,3,4,5,6] += vbus_in
l1[7,8,9,10,11,12] += vbus_filt

# ---------------------------------------------------------------
# R1 - damping resistor (VBUS_FILT to VBUS_DAMP)
# ---------------------------------------------------------------
r1 = R_0805(value="100")
r1[1] += vbus_filt
r1[2] += vbus_damp

# ---------------------------------------------------------------
# C2 - output film capacitor (VBUS_DAMP to PGND)
# ---------------------------------------------------------------
c2 = C_film(value="1uF")
c2[1] += vbus_damp
c2[2] += pgnd

ERC()
