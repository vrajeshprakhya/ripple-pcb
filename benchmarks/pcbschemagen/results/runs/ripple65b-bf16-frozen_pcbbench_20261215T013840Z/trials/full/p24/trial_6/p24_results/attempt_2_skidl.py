from skidl import *

# ===== Nets =====
vbus_in   = Net("VBUS_IN")
vbus_filt = Net("VBUS_FILT")
pgnd      = Net("PGND")

# ===== Templates =====
C_FILM = Part("test", "C_film", TEMPLATE, footprint="test:C_film")
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")

# ===== Input stage: 2x 1uF 750V film caps in parallel (VBUS_IN -> PGND) =====
cin1 = C_FILM(value="1uF")
cin2 = C_FILM(value="1uF")
cin1[1] += vbus_in
cin1[2] += pgnd
cin2[1] += vbus_in
cin2[2] += pgnd

# ===== Series power inductor: Terminal A (pins 1-6) -> VBUS_IN,
#     Terminal B (pins 7-12) -> VBUS_FILT =====
L1 = Part("test", "Inductor_power", footprint="test:Inductor_power")
L1[1, 2, 3, 4, 5, 6] += vbus_in
L1[7, 8, 9, 10, 11, 12] += vbus_filt

# ===== Output stage: 2x 1uF 750V film caps in parallel (VBUS_FILT -> PGND) =====
cout1 = C_FILM(value="1uF")
cout2 = C_FILM(value="1uF")
cout1[1] += vbus_filt
cout1[2] += pgnd
cout2[1] += vbus_filt
cout2[2] += pgnd

# ===== Damping / bleeder resistor across output capacitor =====
rdamp = R_0805(value="100k")
rdamp[1] += vbus_filt
rdamp[2] += pgnd

ERC()
