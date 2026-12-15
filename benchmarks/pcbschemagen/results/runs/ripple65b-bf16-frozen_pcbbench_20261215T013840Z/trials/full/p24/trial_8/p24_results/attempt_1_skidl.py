from skidl import *

# ------------------------------------------------------------------
# Nets
# ------------------------------------------------------------------
vbus_in   = Net("VBUS_IN")     # 400 V DC input
vbus_filt = Net("VBUS_FILT")   # 400 V DC filtered output
pgnd      = Net("PGND")        # power ground reference (input node)

n1 = Net("FILT_N1")            # between C1 bank and inductor
n2 = Net("FILT_N2")            # between inductor and C2 bank

# ------------------------------------------------------------------
# Templates
# ------------------------------------------------------------------
C_film = Part("test", "C_film", TEMPLATE, footprint="test:C_film")
R_0805 = Part("test", "R",      TEMPLATE, footprint="test:R_0805")

# ------------------------------------------------------------------
# Input film capacitor bank  (3 x 1uF = 3uF, 750V)
# ------------------------------------------------------------------
c1a = C_film(value="1uF")
c1b = C_film(value="1uF")
c1c = C_film(value="1uF")

# ------------------------------------------------------------------
# Power inductor  (PQ32/30 core)
# ------------------------------------------------------------------
l1 = Part("test", "Inductor_power", footprint="test:Inductor_power")

# ------------------------------------------------------------------
# Output film capacitor bank  (3 x 1uF = 3uF, 750V)
# ------------------------------------------------------------------
c2a = C_film(value="1uF")
c2b = C_film(value="1uF")
c2c = C_film(value="1uF")

# ------------------------------------------------------------------
# Damping network: R_damp + C_damp in series, across L1
# ------------------------------------------------------------------
r_damp = R_0805(value="10")
c_damp = C_film(value="1uF")

# ------------------------------------------------------------------
# Connections
# ------------------------------------------------------------------
# Input cap bank: VBUS_IN -> n1
vbus_in += c1a[1]
c1a[2]  += n1
vbus_in += c1b[1]
c1b[2]  += n1
vbus_in += c1c[1]
c1c[2]  += n1

# Power inductor: terminal A (pins 1-6) -> n1, terminal B (pins 7-12) -> n2
l1[1,2,3,4,5,6] += n1
l1[7,8,9,10,11,12] += n2

# Output cap bank: n2 -> VBUS_FILT
n2     += c2a[1]
c2a[2] += vbus_filt
n2     += c2b[1]
c2b[2] += vbus_filt
n2     += c2c[1]
c2c[2] += vbus_filt

# Damping RC across the inductor (blocks DC, damps L-C resonance)
n1       += r_damp[1]
r_damp[2] += c_damp[1]
c_damp[2] += n2

ERC()
