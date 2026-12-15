from skidl import *

# --- Nets ---
vin = Net("VIN")
gnd_pri = Net("GND_PRI")
vdd_logic = Net("VDD_LOGIC")

# Control signals
pwm_pri_h = Net("PWM_PRI_H")
pwm_pri_l = Net("PWM_PRI_L")
pwm_sec_h = Net("PWM_SEC_H")
pwm_sec_l = Net("PWM_SEC_L")

# Output nodes
vsw_1 = Net("VSW_1")
vsw_2 = Net("VSW_2")

# --- Templates ---
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")
D_SOD123 = Part("test", "D", TEMPLATE, footprint="test:D_SOD123")
MOS = Part("test", "IMW65R015M2H", footprint="test:IMW65R015M2H")
DRV = Part("test", "UCC21710", footprint="test:UCC21710")
ISO_DC = Part("test", "MGJ2D121505SC", footprint="test:MGJ2D121505SC")

# --- Auxiliary Power (VIN -> VDD_LOGIC) ---
u_buck = Part("test", "TPS54302", footprint="test:TPS54302")
u_buck[3] += vin
u_buck[1] += gnd_pri
u_buck[5] += NC
u_buck[6] += NC # BOOT
# Feedback loop simplified for schematic (fixed output)
r_fb1 = R_0805(value="100k")
r_fb2 = R_0805(value="10k")
u_buck[4] += r_fb1[1]
r_fb1[2] += vdd_logic
u_buck[4] += r_fb2[1]
r_fb2[2] += gnd_pri
u_buck[2] += vdd_logic # Simplified SW to VOUT

# --- Gate Drive Helper ---
def add_gate_drive(driver, mos_h, mos_l):
    # High side: Driver OUTH (4) -> MOSFET Gate (1)
    r_on_h = R_0805(value="10")
    r_off_h = R_0805(value="47")
    d_on_h = D_SOD123()
    d_off_h = D_SOD123()
    
    driver[4] += r_on_h[1]
    r_on_h[2] += mos_h[1]
    driver[4] += d_off_h[1] # Anode to driver
    d_off_h[2] += r_off_h[1]
    r_off_h[2] += mos_h[1]
    
    # Low side: Driver OUTL (6) -> MOSFET Gate (1)
    r_on_l = R_0805(value="10")
    r_off_l = R_0805(value="47")
    d_on_l = D_SOD123()
    d_off_l = D_SOD123()
    
    driver[6] += r_on_l[1]
    r_on_l[2] += mos_l[1]
    driver[6] += d_off_l[1]
    d_off_l[2] += r_off_l[1]
    r_off_l[2] += mos_l[1]

# --- Primary Side ---
q1 = MOS(); q2 = MOS(); q3 = MOS(); q4 = MOS()
mid_a = Net("MID_A")
mid_b = Net("MID_B")

# Leg A
vin += q1[2]
q1[3] += mid_a
q2[2] += mid_a
q2[3] += Net("GND_P_A")

# Leg B
vin += q3[2]
q3[3] += mid_b
q4[2] += mid_b
q4[3] += Net("GND_P_B")

# Coupling
c_block = Part("test", "C_film", value="1uF", footprint="test:C_film")
l_series = Part("test", "Inductor_power", footprint="test:Inductor_power")
mid_a += c_block[1]
c_block[2] += l_series[1,2,3,4,5,6]
l_series[7,8,9,10,11,12] += Net("PRI_T1")
mid_b += Net("PRI_T2")

# Transformer
xfmr = Part("test", "transformer_PQ5050", footprint="test:transformer_PQ5050")
xfmr[1,2,3] += Net("PRI_T1")
xfmr[4,5,6] += Net("PRI_T2")

# Primary Drivers & Power
u_pri_a = DRV(); u_pri_b = DRV()
iso_p_a = ISO_DC(); iso_p_b = ISO_DC()

for u, iso, g_iso, v_iso, ve_iso in [
    (u_pri_a, iso_p_a, Net("GND_P_A"), Net("VDD_P_A"), Net("VEE_P_A")),
    (u_pri_b, iso_p_b, Net("GND_P_B"), Net("VDD_P_B"), Net("VEE_P_B"))
]:
    u[15] += vdd_logic; u[9] += gnd_pri; u[14] += vdd_logic
    iso[1] += vdd_logic; iso[2] += gnd_pri
    iso[7] += v_iso; iso[6] += g_iso; iso[5] += ve_iso
    u[5] += v_iso; u[8] += ve_iso; u[3] += g_iso
    C_0805(value="100nF")[1] += v_iso
    C_0805(value="100nF")[2] += g_iso

u_pri_a[10] += pwm_pri_h; u_pri_a[11] += pwm_pri_l
u_pri_b[10] += pwm_pri_h; u_pri_b[11] += pwm_pri_l
add_gate_drive(u_pri_a, q1, q2)
add_gate_drive(u_pri_b, q3, q4)

# --- Secondary Side ---
q5 = MOS(); q6 = MOS(); q7 = MOS(); q8 = MOS()
sec_bus_h = Net("SEC_BUS_H")
sec_bus_l = Net("SEC_BUS_L")
xfmr[7,8,9] += sec_bus_h
xfmr[10,11,12] += sec_bus_l

# Leg C
sec_bus_h += q5[2]
q5[3] += q6[2]
q6[3] += Net("GND_S_A")
vsw_1 += q5[3]

# Leg D
sec_bus_h += q7[2]
q7[3] += q8[2]
q8[3] += Net("GND_S_B")
vsw_2 += q7[3]

# Secondary Drivers & Power
u_sec_a = DRV(); u_sec_b = DRV()
iso_s_a = ISO_DC(); iso_s_b = ISO_DC()

for u, iso, g_iso, v_iso, ve_iso in [
    (u_sec_a, iso_s_a, Net("GND_S_A"), Net("VDD_S_A"), Net("VEE_S_A")),
    (u_sec_b, iso_s_b, Net("GND_S_B"), Net("VDD_S_B"), Net("VEE_S_B"))
]:
    u[15] += vdd_logic; u[9] += gnd_pri; u[14] += vdd_logic
    iso[1] += vdd_logic; iso[2] += gnd_pri
    iso[7] += v_iso; iso[6] += g_iso; iso[5] += ve_iso
    u[5] += v_iso; u[8] += ve_iso; u[3] += g_iso
    C_0805(value="100nF")[1] += v_iso
    C_0805(value="100nF")[2] += g_iso

u_sec_a[10] += pwm_sec_h; u_sec_a[11] += pwm_sec_l
u_sec_b[10] += pwm_sec_h; u_sec_b[11] += pwm_sec_l
add_gate_drive(u_sec_a, q5, q6)
add_gate_drive(u_sec_b, q7, q8)

# Final cleanup
for u in [u_pri_a, u_pri_b, u_sec_a, u_sec_b]:
    u[1] += NC; u[2] += NC; u[7] += NC; u[12] += NC; u[13] += NC; u[16] += NC

ERC()
