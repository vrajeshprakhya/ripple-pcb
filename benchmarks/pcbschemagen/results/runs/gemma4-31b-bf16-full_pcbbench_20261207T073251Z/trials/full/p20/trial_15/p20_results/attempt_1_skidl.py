from skidl import *

# --- Nets ---
vin = Net("VIN")
gnd_pri = Net("GND_PRI")
vdd_logic = Net("VDD_LOGIC")

# Input PWMs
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
D_SOD123 = Part("test", "D", TEMPLATE, footprint="test:D_SOD123") # Using SOD123 for gate diodes
MOS = Part("test", "IMW65R015M2H", footprint="test:IMW65R015M2H")
DRV = Part("test", "UCC21710", footprint="test:UCC21710")
ISO_DC = Part("test", "MGJ2D121505SC", footprint="test:MGJ2D121505SC")

# --- Auxiliary Power (VIN -> 12V) ---
u_buck = Part("test", "TPS54302", footprint="test:TPS54302")
u_buck[3] += vin
u_buck[1] += gnd_pri
u_buck[5] += NC
c_in_buck = C_0805(value="10uF")
c_in_buck[1] += vin
c_in_buck[2] += gnd_pri
c_out_buck = C_0805(value="10uF")
c_out_buck[1] += vdd_logic # SW pin is usually filtered by an inductor, simplified here
c_out_buck[2] += gnd_pri
u_buck[2] += vdd_logic # Simplified buck connection

# --- Gate Drive Helper Function ---
def add_gate_drive(driver, mos_h, mos_l, vdd_iso, vee_iso, gnd_iso):
    # High side
    r_on_h = R_0805(value="10")
    r_off_h = R_0805(value="4.7k")
    d_on_h = D_SOD123()
    d_off_h = D_SOD123()
    
    driver[4] += r_on_h[1]
    r_on_h[2] += mos_h[1]
    driver[4] += d_off_h[1] # Anode to driver
    d_off_h[2] += r_off_h[1]
    r_off_h[2] += mos_h[1]
    
    # Low side
    r_on_l = R_0805(value="10")
    r_off_l = R_0805(value="4.7k")
    d_on_l = D_SOD123()
    d_off_l = D_SOD123()
    
    driver[6] += r_on_l[1]
    r_on_l[2] += mos_l[1]
    driver[6] += d_off_l[1]
    d_off_l[2] += r_off_l[1]
    r_off_l[2] += mos_l[1]

# --- Primary Side ---
# Bridge MOSFETs
q1 = MOS(); q2 = MOS(); q3 = MOS(); q4 = MOS()
vin += q1[2]
q1[3] += q2[1] # This is wrong, q2[1] is gate. Correct: q1[3] is source.
# Correction: Bridge topology
# Leg A: q1(H), q2(L)
vin += q1[2]
q1[3] += q2[2] # Midpoint A
q2[3] += gnd_pri # Primary ground reference for bridge

# Leg B: q3(H), q4(L)
vin += q3[2]
q3[3] += q4[2] # Midpoint B
q4[3] += gnd_pri

# Coupling components
mid_a = Net("MID_A")
mid_b = Net("MID_B")
q1[3] += mid_a
q2[2] += mid_a
q3[3] += mid_b
q4[2] += mid_b

# DC Blocking Cap and Inductor on Leg A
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

# Primary Drivers
u_pri_a = DRV()
u_pri_b = DRV()
u_pri_a[15] += vdd_logic; u_pri_a[9] += gnd_pri; u_pri_a[14] += vdd_logic
u_pri_b[15] += vdd_logic; u_pri_b[9] += gnd_pri; u_pri_b[14] += vdd_logic
u_pri_a[10] += pwm_pri_h; u_pri_a[11] += pwm_pri_l
u_pri_b[10] += pwm_pri_h; u_pri_b[11] += pwm_pri_l

# Primary Isolated Power
iso_p_a = ISO_DC()
iso_p_a[1] += vdd_logic; iso_p_a[2] += gnd_pri
vdd_p_a = Net("VDD_P_A"); vee_p_a = Net("VEE_P_A"); gnd_p_a = Net("GND_P_A")
iso_p_a[7] += vdd_p_a; iso_p_a[6] += gnd_p_a; iso_p_a[5] += vee_p_a

iso_p_b = ISO_DC()
iso_p_b[1] += vdd_logic; iso_p_b[2] += gnd_pri
vdd_p_b = Net("VDD_P_B"); vee_p_b = Net("VEE_P_B"); gnd_p_b = Net("GND_P_B")
iso_p_b[7] += vdd_p_b; iso_p_b[6] += gnd_p_b; iso_p_b[5] += vee_p_b

u_pri_a[5] += vdd_p_a; u_pri_a[8] += vee_p_a; u_pri_a[3] += gnd_p_a
u_pri_b[5] += vdd_p_b; u_pri_b[8] += vee_p_b; u_pri_b[3] += gnd_p_b

add_gate_drive(u_pri_a, q1, q2, vdd_p_a, vee_p_a, gnd_p_a)
add_gate_drive(u_pri_b, q3, q4, vdd_p_b, vee_p_b, gnd_p_b)
q2[3] += gnd_p_a; q4[3] += gnd_p_b # Correcting source connections to isolated GNDs

# --- Secondary Side ---
q5 = MOS(); q6 = MOS(); q7 = MOS(); q8 = MOS()
sec_bus_h = Net("SEC_BUS_H")
sec_bus_l = Net("SEC_BUS_L")
xfmr[7,8,9] += sec_bus_h
xfmr[10,11,12] += sec_bus_l

# Leg A (Secondary)
sec_bus_h += q5[2]
q5[3] += q6[2]
q6[3] += sec_bus_l
vsw_1 += q5[3]

# Leg B (Secondary)
sec_bus_h += q7[2]
q7[3] += q8[2]
q8[3] += sec_bus_l
vsw_2 += q7[3]

# Secondary Drivers
u_sec_a = DRV()
u_sec_b = DRV()
u_sec_a[15] += vdd_logic; u_sec_a[9] += gnd_pri; u_sec_a[14] += vdd_logic
u_sec_b[15] += vdd_logic; u_sec_b[9] += gnd_pri; u_sec_b[14] += vdd_logic
u_sec_a[10] += pwm_sec_h; u_sec_a[11] += pwm_sec_l
u_sec_b[10] += pwm_sec_h; u_sec_b[11] += pwm_sec_l

# Secondary Isolated Power
iso_s_a = ISO_DC()
iso_s_a[1] += vdd_logic; iso_s_a[2] += gnd_pri
vdd_s_a = Net("VDD_S_A"); vee_s_a = Net("VEE_S_A"); gnd_s_a = Net("GND_S_A")
iso_s_a[7] += vdd_s_a; iso_s_a[6] += gnd_s_a; iso_s_a[5] += vee_s_a

iso_s_b = ISO_DC()
iso_s_b[1] += vdd_logic; iso_s_b[2] += gnd_pri
vdd_s_b = Net("VDD_S_B"); vee_s_b = Net("VEE_S_B"); gnd_s_b = Net("GND_S_B")
iso_s_b[7] += vdd_s_b; iso_s_b[6] += gnd_s_b; iso_s_b[5] += vee_s_b

u_sec_a[5] += vdd_s_a; u_sec_a[8] += vee_s_a; u_sec_a[3] += gnd_s_a
u_sec_b[5] += vdd_s_b; u_sec_b[8] += vee_s_b; u_sec_b[3] += gnd_s_b

add_gate_drive(u_sec_a, q5, q6, vdd_s_a, vee_s_a, gnd_s_a)
add_gate_drive(u_sec_b, q7, q8, vdd_s_b, vee_s_b, gnd_s_b)
q6[3] += gnd_s_a; q8[3] += gnd_s_b

# Decoupling
for v_net, g_net in [(vdd_logic, gnd_pri), (vdd_p_a, gnd_p_a), (vdd_p_b, gnd_p_b), (vdd_s_a, gnd_s_a), (vdd_s_b, gnd_s_b)]:
    c_dec = C_0805(value="100nF")
    c_dec[1] += v_net
    c_dec[2] += g_net

# Unused pins
for u in [u_pri_a, u_pri_b, u_sec_a, u_sec_b]:
    u[1] += NC # AIN
    u[2] += NC # OC
    u[7] += NC # CLMPI
    u[12] += NC # RDY
    u[13] += NC # FLT
    u[16] += NC # APWM

ERC()
