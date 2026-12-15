from skidl import *

# ---------- Nets ----------
vin    = Net("VIN")
vout   = Net("VOUT")
vdd    = Net("VDD")
gnd    = Net("GND")
vref   = Net("VREF")

# Internal filter network nodes
node1  = Net("FILTER_NODE1")   # junction of R1 and C1
node2  = Net("FILTER_NODE2")   # junction of R2 and C2 (to -IN)

# ---------- Templates ----------
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# ---------- Op-amp (Sallen-Key filter stage) ----------
u1 = Part("test", "OPA328", footprint="test:OPA328")
u1[1] += vout          # OUT  -> VOUT
u1[2] += gnd           # V-   -> GND
u1[3] += vref          # +IN  -> VREF (DC bias at midsupply)
u1[4] += node2         # -IN  -> filter network
u1[5] += vdd           # V+   -> VDD

# ---------- VREF generation: 10k/10k divider + bypass ----------
r3 = R_0805(value="10k")
r4 = R_0805(value="10k")
r3[1] += vdd           # top of divider
r3[2] += vref
r4[1] += vref          # bottom of divider
r4[2] += gnd

c3 = C_0805(value="100nF")   # VREF AC bypass to GND
c3[1] += vref
c3[2] += gnd

# ---------- Sallen-Key filter network ----------
# Stage 1: VIN -> R1 -> node1, C1 from node1 to VREF (AC ground)
r1 = R_0805(value="10k")
r1[1] += vin
r1[2] += node1

c1 = C_0805(value="1nF")
c1[1] += node1
c1[2] += vref

# Stage 2: node1 -> R2 -> node2 (-IN), C2 from node2 to VREF
r2 = R_0805(value="10k")
r2[1] += node1
r2[2] += node2

c2 = C_0805(value="2.2nF")
c2[1] += node2
c2[2] += vref

# ---------- Decoupling ----------
c4 = C_0805(value="100nF")   # 100nF decoupling: VDD <-> GND
c4[1] += u1[5]             # V+ pin
c4[2] += gnd

ERC()
