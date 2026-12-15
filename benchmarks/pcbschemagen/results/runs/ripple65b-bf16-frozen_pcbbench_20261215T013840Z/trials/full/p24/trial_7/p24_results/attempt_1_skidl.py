from skidl import *

# ------------------------------------------------------------------
# Nets
# ------------------------------------------------------------------
vbus_in   = Net("VBUS_IN")
vbus_filt = Net("VBUS_FILT")
pgnd      = Net("PGND")

# ------------------------------------------------------------------
# Templates
# ------------------------------------------------------------------
C_film_1uF = Part("test", "C_film", TEMPLATE, footprint="test:C_film")
R_0805     = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805     = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# ------------------------------------------------------------------
# Components
# ------------------------------------------------------------------
# Input and output film capacitors (1uF, 750V MKP)
c1 = C_film_1uF(value="1uF")
c2 = C_film_1uF(value="1uF")

# Power inductor on PQ32/30 core
l1 = Part("test", "Inductor_power", footprint="test:Inductor_power")

# Damping network across the inductor
r_damp  = R_0805(value="100")
c_damp  = C_0805(value="100nF")

# ------------------------------------------------------------------
# Connections
# ------------------------------------------------------------------
# Input capacitor: VBUS_IN -> C1 -> PGND
c1[1] += vbus_in
c1[2] += pgnd

# Power inductor: Terminal A (pins 1-6) to VBUS_IN,
#                 Terminal B (pins 7-12) to VBUS_FILT
l1[1,2,3,4,5,6] += vbus_in
l1[7,8,9,10,11,12] += vbus_filt

# Output capacitor: VBUS_FILT -> C2 -> PGND
c2[1] += vbus_filt
c2[2] += pgnd

# Damping network across the inductor (VBUS_IN <-> VBUS_FILT)
r_damp[1] += vbus_in
r_damp[2] += c_damp[1]
c_damp[2] += vbus_filt

ERC()
