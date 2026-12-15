from skidl import *

# --- Nets ---
vin = Net("VIN")
vdd_pri = Net("VDD_PRI")
gnd_pri = Net("GND_PRI")

# Isolation Domains
gnd_sec_1 = Net("GND_SEC_1")
vdd_sec_1 = Net("VDD_SEC_1")
vee_sec_1 = Net("VEE_SEC_1")

gnd_sec_2 = Net("GND_SEC_2")
vdd_sec_2 = Net("VDD_SEC_2")
vee_sec_2 = Net("VEE_SEC_2")

# Control Signals
pwm_1h = Net("PWM_1_H")
pwm_1l = Net("PWM_1_L")
pwm_2h = Net("PWM_2_H")
pwm_2l = Net("PWM_2_L")

# Output Nodes
vsw_1 = Net("VSW_1")
vsw_2 = Net("VSW_2")

# --- Templates ---
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")
D_SOD123 = Part("test", "D", TEMPLATE, footprint="test:D_SOD123")

# --- Primary Power Supply (Buck) ---
u_buck = Part("test", "TPS54302", footprint="test:TPS54302")
u_buck[3] += vin
u_buck[1] += gnd_pri
u_buck[5] += Net("NC_BUCK_EN") # Use unique net to avoid role conflicts

# Decoupling for Buck VIN
c_dec_vin = C_0805(value="100nF")
c_dec_vin[1] += vin
c_dec_vin[2] += gnd_pri

l_buck = Part("test", "L", value="10uH", footprint="test:L_0805")
c_buck = C_0805(value="100uF")
u_buck[2] += l_buck[1]
l_buck[2] += vdd_pri
c_buck[1] += vdd_pri
c_buck[2] += gnd_pri

r_fb1 = R_0805(value="10k")
r_fb2 = R_0805(value="2.2k")
vdd_pri += r_fb1[1]
r_fb1[2] += u_buck[4]
u_buck[4] += r_fb2[1]
r_fb2[2] += gnd_pri

c_boot = C_0805(value="100nF")
u_buck[6] += c_boot[1]
c_boot[2] += vsw_1 

c_dec_vdd_buck = C_0805(value="100nF")
c_dec_vdd_buck[1] += vdd_pri
c_dec_vdd_buck[2] += gnd_pri

# --- Isolated Power Supplies ---
def add_iso_power(pri_vdd, pri_gnd, sec_vdd, sec_gnd, sec_vee):
    iso = Part("test", "MGJ2D121505SC", footprint="test:MGJ2D121505SC")
    iso[1] += pri_vdd
    iso[2] += pri_gnd
    iso[7] += sec_vdd
    iso[6] += sec_gnd
    iso[5] += sec_vee
    return iso

iso1 = add_iso_power(vdd_pri, gnd_pri, vdd_sec_1, gnd_sec_1, vee_sec_1)
iso2 = add_iso_power(vdd_pri, gnd_pri, vdd_sec_2, gnd_sec_2, vee_sec_2)

# --- Gate Driver and MOSFET Leg Implementation ---
def create_leg(pwm_h, pwm_l, v_dc, v_mid, vdd_s, gnd_s, vee_s, leg_id):
    drv = Part("test", "UCC21710", footprint="test:UCC21710")
    drv[15] += vdd_pri
    drv[9] += gnd_pri
    drv[14] += vdd_pri 
    drv[10] += pwm_h
    drv[11] += pwm_l
    drv[5] += vdd_s
    drv[8] += vee_s
    drv[3] += gnd_s
    
    c_dec = C_0805(value="100nF")
    c_dec[1] += vdd_s
    c_dec[2] += gnd_s

    q_h = Part("test", "IMW65R015M2H", footprint="test:IMW65R015M2H")
    q_l = Part("test", "IMW65R015M2H", footprint="test:IMW65R015M2H")
    
    q_h[2] += v_dc
    q_h[3] += v_mid
    q_l[2] += v_mid
    q_l[3] += gnd_s

    def add_gate_network(drv_pin, q_gate):
        r_on = R_0805(value="10")
        r_off = R_0805(value="47k")
        d_on = D_SOD123()
        d_off = D_SOD123()
        
        # Turn-on path
        drv_pin += r_on[1]
        r_on[2] += q_gate
        # Turn-off bypass
        drv_pin += d_off[1]
        d_off[2] += q_gate
        
        # Turn-off path
        drv_pin += r_off[1]
        r_off[2] += q_gate
        # Turn-on bypass
        drv_pin += d_on[1]
        d_on[2] += q_gate

    add_gate_network(drv[4], q_h[1]) 
    add_gate_network(drv[6], q_l[1]) 
    
    # Unique NC nets to avoid role conflicts
    drv[1] += Net(f"NC_DRV{leg_id}_1")
    drv[2] += Net(f"NC_DRV{leg_id}_2")
    drv[7] += Net(f"NC_DRV{leg_id}_7")
    drv[12] += Net(f"NC_DRV{leg_id}_12")
    drv[13] += Net(f"NC_DRV{leg_id}_13")
    drv[16] += Net(f"NC_DRV{leg_id}_16")

create_leg(pwm_1h, pwm_1l, vin, vsw_1, vdd_sec_1, gnd_sec_1, vee_sec_1, 1)
create_leg(pwm_2h, pwm_2l, vin, vsw_2, vdd_sec_2, gnd_sec_2, vee_sec_2, 2)

# Connect Leg 2 GND to Leg 1 GND for single phase bridge
gnd_sec_1 += gnd_sec_2 

ERC()
