from skidl import *

# ------------------------------------------------------------------
# Nets
# ------------------------------------------------------------------
vbus_in   = Net("VBUS_IN")     # 400 V DC input (positive)
pgnd      = Net("PGND")        # power ground / common reference (input node)
vbus_filt = Net("VBUS_FILT")   # 400 V DC filtered output
n2        = Net("FILT_N2")     # intermediate node between L1 and C2 bank

# ------------------------------------------------------------------
# Templates
# ------------------------------------------------------------------
C_film = Part("test", "C_film", TEMPLATE, footprint="test:C_film")
R_0805 = Part("test", "R",      TEMPLATE, footprint="test:R_0805")

# ------------------------------------------------------------------
# Input film capacitor bank  (3 x 1uF = 3uF, 750V)  VBUS_IN -> PGND
# ------------------------------------------------------------------
c1a = C_film(value="1uF")
c1b = C_film(value="1uF")
c1c = C_film(value="1uF")

# ------------------------------------------------------------------
# Power inductor  (PQ32/30 core)  PGND -> n2
# ------------------------------------------------------------------
l1 = Part("test", "Inductor_power", footprint="test:Inductor_power")

# ------------------------------------------------------------------
# Output film capacitor bank  (3 x 1uF = 3uF, 750V)  n2 -> PGND
# ------------------------------------------------------------------
c2a = C_film(value="1uF")
c2b = C_film(value="1uF")
c2c = C_film(value="1uF")

# ------------------------------------------------------------------
# Damping network: R_damp + C_damp in series, across L1 (PGND -> n2)
# ------------------------------------------------------------------
r_damp = R_0805(value="10")
c_damp = C_film(value="1uF")

# ------------------------------------------------------------------
# Connections
# ------------------------------------------------------------------
# Input cap bank: VBUS_IN -> PGND
vbus_in += c1a[1]
c1a[2]  += pgnd
vbus_in += c1b[1]
c1b[2]  += pgnd
vbus_in += c1c[1]
c1c[2]  += pgnd

# Power inductor: terminal A (pins 1-6) -> PGND, terminal B (pins 7-12) -> n2
l1[1,2,3,4,5,6] += pgnd
l1[7,8,9,10,11,12] += n2

# Output cap bank: n2 -> PGND
n2     += c2a[1]
c2a[2] += pgnd
n2     += c2b[1]
c2b[2] += pgnd
n2     += c2c[1]
c2c[2] += pgnd

# Filtered output
vbus_filt += n2

# Damping RC across the inductor (blocks DC, damps L-C resonance)
pgnd     += r_damp[1]
r_damp[2] += c_damp[1]
c_damp[2] += n2

ERC()
