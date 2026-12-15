from skidl import *

# --- Nets ---
vin = Net("VIN")
gnd_pri = Net("GND_PRI")
vdd_logic = Net("VDD_LOGIC")

# PWM Inputs
pwm_pri_h = Net("PWM_PRI_H")
pwm_pri_l = Net("PWM_PRI_L")
pwm_sec_h = Net("PWM_SEC_H")
pwm_sec_l = Net("PWM_SEC_L")

# Transformer Ports
tf_pri_1 = Net("TF_PRI_1")
tf_pri_2 = Net("TF_PRI_2")
tf_sec_1 = Net("TF_SEC_1")
tf_sec_2 = Net("TF_SEC_2")

# Output Nodes
vsw_1 = Net("VSW_1")
vsw_2 = Net("VSW_2")

# --- Templates ---
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")
D_SOD123 = Part("test", "D", TEMPLATE, footprint="test:D_SOD123")
MOS = Part("test", "IMW65R015M2H", footprint="test:IMW65R015M2H")
DRV = Part("test", "UCC21710", footprint="test:UCC21710")
ISO_PWR = Part("test", "MGJ2D121505SC", footprint="test:MGJ2D121505SC")

# --- Power Supply ---
buck = Part("test", "TPS54302", footprint="test:TPS54302")
buck[3] += vin
buck[1] += gnd_pri
buck[5] += NC
c_boot = C_0805(value="100nF")
c_boot[1] += buck[6]
c_boot[2] += buck[2]
buck[2] += vdd_logic
buck[4] += vdd_logic 
c_dec_buck = C_0805(value="100nF")
c_dec_buck[1] += vdd_logic
c_dec_buck[2] += gnd_pri

# --- Bridge Helper Function ---
def create_half_bridge(pwm_in, v_high, v_low_net, gnd_iso, pwr_iso):
    # MOSFETs
    q_h = MOS()
    q_l = MOS()
    q_h[2] += v_high
    q_h[3] += v_low_net
    q_l[2] += v_low_net
    q_l[3] += gnd_iso
    
    # Driver
    u = DRV()
    u[15] += vdd_logic
    u[9] += gnd_pri
    u[14] += vdd_logic # Enable
    u[10] += pwm_in
    u[11] += NC
    u[3] += gnd_iso
    u[5] += pwr_iso[7] # +VOUT
    u[8] += pwr_iso[5] # -VOUT
    u[1] += NC
    u[2] += NC
    u[7] += NC
    u[12] += NC
    u[13] += NC
    u[16] += NC
    
    # Decoupling for driver VDD
    c_dec = C_0805(value="100nF")
    c_dec[1] += pwr_iso[7]
    c_dec[2] += gnd_iso

    # Gate Drive Circuits (Separate On/Off)
    for pin, q in [(4, q_h), (6, q_l)]:
        r_on = R_0805(value="10")
        r_off = R_0805(value="4.7k")
        d_on = D_SOD123()
        d_off = D_SOD123()
        
        u[pin] += r_on[1]
        u[pin] += d_off[1]
        
        r_on[2] += d_on[1]
        d_off[2] += r_off[2]
        
        d_on[2] += q[1]
        r_off[1] += q[1]
        
    return v_low_net

# --- Primary Side ---
# Leg 1
iso_p1 = ISO_PWR()
iso_p1[1] += vdd_logic
iso_p1[2] += gnd_pri
iso_p1[6] += Net("GND_P_L1") # 0V to GND
gnd_p_l1 = Net("GND_P_L1")
mid_p1 = Net("MID_P1")
create_half_bridge(pwm_pri_h, vin, mid_p1, gnd_p_l1, iso_p1)

# Leg 2
iso_p2 = ISO_PWR()
iso_p2[1] += vdd_logic
iso_p2[2] += gnd_pri
iso_p2[6] += Net("GND_P_L2") # 0V to GND
gnd_p_l2 = Net("GND_P_L2")
mid_p2 = Net("MID_P2")
create_half_bridge(pwm_pri_l, vin, mid_p2, gnd_p_l2, iso_p2)

# Primary Coupling: Leg 1 Mid -> C_film -> L -> TF_PRI_1
c_block = Part("test", "C_film", value="1uF", footprint="test:C_film")
l_ser = Part("test", "Inductor_power", footprint="test:Inductor_power")

mid_p1 += c_block[1]
c_block[2] += l_ser[1,2,3,4,5,6]
l_ser[7,8,9,10,11,12] += tf_pri_1

# Leg 2 Mid -> TF_PRI_2
mid_p2 += tf_pri_2

# --- Secondary Side ---
# Leg 1
iso_s1 = ISO_PWR()
iso_s1[1] += vdd_logic
iso_s1[2] += gnd_pri
iso_s1[6] += Net("GND_S_L1") # 0V to GND
gnd_s_l1 = Net("GND_S_L1")
mid_s1 = Net("MID_S1")
create_half_bridge(pwm_sec_h, tf_sec_1, mid_s1, gnd_s_l1, iso_s1)

# Leg 2
iso_s2 = ISO_PWR()
iso_s2[1] += vdd_logic
iso_s2[2] += gnd_pri
iso_s2[6] += Net("GND_S_L2") # 0V to GND
gnd_s_l2 = Net("GND_S_L2")
mid_s2 = Net("MID_S2")
create_half_bridge(pwm_sec_l, tf_sec_2, mid_s2, gnd_s_l2, iso_s2)

# Output connection
mid_s1 += vsw_1
mid_s2 += vsw_2

ERC()
