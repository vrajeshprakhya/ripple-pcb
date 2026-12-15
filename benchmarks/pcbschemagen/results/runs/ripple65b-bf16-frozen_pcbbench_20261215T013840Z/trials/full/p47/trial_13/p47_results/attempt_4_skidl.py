from skidl import *

# ============================================================
#  Nets
# ============================================================
cell0 = Net("CELL0")
cell1 = Net("CELL1")
cell2 = Net("CELL2")
cell3 = Net("CELL3")
cell4 = Net("CELL4")
cell5 = Net("CELL5")

pack_p = Net("PACK+")
pack_n = Net("PACK-")

sda    = Net("SDA")
scl    = Net("SCL")
alert  = Net("ALERT")
chg    = Net("CHG")
dsg    = Net("DSG")

vdd_33 = Net("VDD_33")   # BQ76920 REGOUT (3.3V)
vss    = Net("VSS")      # BQ76920 VSS (lowest cell negative)
regsrc = Net("REGSRC")   # LDO input (battery stack)

# ============================================================
#  External pack connections
# ============================================================
pack_p += cell5          # PACK+ = top of stack (CELL5)
pack_n += cell0          # PACK- = bottom of stack (CELL0)

# ============================================================
#  Templates
# ============================================================
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# ============================================================
#  BQ76920 AFE
# ============================================================
u1 = Part("test", "BQ76920", footprint="test:BQ76920")

# --- Digital outputs ---
u1[1]  += dsg            # Discharge FET driver
u1[2]  += chg            # Charge FET driver
u1[20] += alert          # Alert output

# --- Power ---
u1[3]  += vss            # Chip ground (lowest cell neg)
u1[18] += vdd_33         # REGOUT (3.3V LDO output)
u1[19] += regsrc         # REGSRC (LDO input)

# --- I2C ---
u1[4] += sda
u1[5] += scl

# --- Cell voltage sense inputs (RC filtered) ---
vc0 = Net("VC0")
vc1 = Net("VC1")
vc2 = Net("VC2")
vc3 = Net("VC3")
vc4 = Net("VC4")
vc5 = Net("VC5")

u1[17] += vc0            # VC0
u1[16] += vc1            # VC1
u1[15] += vc2            # VC2
u1[14] += vc3            # VC3
u1[13] += vc4            # VC4
u1[12] += vc5            # VC5

# --- Current sense (tie to VSS, no external shunt) ---
u1[8] += vss             # SRP
u1[9] += vss             # SRN

# --- BAT: battery top-most terminal -> PACK+ ---
u1[10] += pack_p         # BAT (pin 10)

# --- Internal cap ---
c_cap1 = C_0805(value="1uF")
u1[7] += c_cap1[1]       # CAP1
c_cap1[2] += vss

# --- NC pin ---
u1[11] += NC

# ============================================================
#  RC cell sampling network + cell balancing resistors
#  (10k series = balancing resistor, 100nF = sampling cap)
# ============================================================
cell_nodes = [cell0, cell1, cell2, cell3, cell4, cell5]
vc_nodes   = [vc0,   vc1,   vc2,   vc3,   vc4,   vc5]

for i in range(6):
    r_cell = R_0805(value="10k")
    c_cell = C_0805(value="100nF")

    cell_nodes[i] += r_cell[1]
    r_cell[2]     += vc_nodes[i]
    vc_nodes[i]   += c_cell[1]
    c_cell[2]     += vss

# ============================================================
#  NTC temperature sensing (TS1)
# ============================================================
r_ntc = R_0805(value="10k")
u1[6] += r_ntc[1]        # TS1
r_ntc[2] += vss

# ============================================================
#  Decoupling (100nF on every supply pin)
# ============================================================
c_dec_regsrc = C_0805(value="100nF")
c_dec_regsrc[1] += regsrc
c_dec_regsrc[2] += vss

c_dec_regout = C_0805(value="100nF")
c_dec_regout[1] += vdd_33
c_dec_regout[2] += vss

# ============================================================
#  I2C pull-ups (4.7k to 3.3V)
# ============================================================
r_sda = R_0805(value="4.7k")
r_scl = R_0805(value="4.7k")

vdd_33 += r_sda[1], r_scl[1]
sda    += r_sda[2]
scl    += r_scl[2]

ERC()
