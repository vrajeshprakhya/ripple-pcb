from skidl import *

# --- Nets ---
vin = Net("VIN")
gnd_pri = Net("GND_PRI")
vdd_logic = Net("VDD_LOGIC")
sw_node = Net("SW_NODE")

# Control Signals
pwm_pri_h = Net("PWM_PRI_H")
pwm_pri_l = Net("PWM_PRI_L")
pwm_sec_h = Net("PWM_SEC_H")
pwm_sec_l = Net("PWM_SEC_L")

# Power Output
vsw_1 = Net("VSW_1")
vsw_2 = Net("VSW_2")

# Unique NC nets to avoid role conflicts in ERC
nc_buck = Net("NC_BUCK")
nc_drv = Net("NC_DRV")

# --- Templates ---
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")
D_SOD123 = Part("test", "D", TEMPLATE, footprint="test:D_SOD123")

# --- Primary Logic Power (400V to 12V) ---
u_buck = Part("test", "TPS54302", footprint="test:TPS54302")
u_buck[3] += vin
u_buck[1] += gnd_pri
u_buck[2] += sw_node 
u_buck[5] += nc_buck # Use unique NC net

# Buck Feedback Divider
r_fb1 = R_0805(value="100k")
r_fb2 = R_0805(value="10k")
vdd_logic += r_fb1[1]
r_fb1[2] += u_buck[4]
u_buck[4] += r_fb2[1]
r_fb2[2] += gnd_pri

# Bootstrap Capacitor
c_boot = C_0805(value="100nF")
c_boot[1] += u_buck[6]
c_boot[2] += sw_node

# Buck Output Filter to create stable VDD_LOGIC
l_buck_out = Part("test", "L", value="4.7uH", footprint="test:L_0805")
l_buck_out[1] += sw_node
l_buck_out[2] += vdd_logic

c_buck_in = C_0805(value="10uF")
c_buck_in[1] += vin
c_buck_in[2] += gnd_pri
c_buck_out = C_0805(value="100uF")
c_buck_out[1] += vdd_logic
c_buck_out[2] += gnd_pri

# --- Transformer and Inductor ---
xfmr = Part("test", "transformer_PQ5050", footprint="test:transformer_PQ5050")
pri_1 = Net("PRI_1")
pri_2 = Net("PRI_2")
xfmr[1, 2, 3] += pri_1
xfmr[4, 5, 6] += pri_2
sec_1 = Net("SEC_1")
sec_2 = Net("SEC_2")
xfmr[7, 8, 9] += sec_1
xfmr[10, 11, 12] += sec_2

l_series = Part("test", "Inductor_power", footprint="test:Inductor_power")
l_in_net = Net("L_IN")
l_series[1, 2, 3, 4, 5, 6] += l_in_net
l_series[7, 8, 9, 10, 11, 12] += pri_1

c_block = Part("test", "C_film", footprint="test:C_film")
c_block[1] += Net("P_LEG1_MID")
c_block[2] += l_in_net

# --- Bridge Construction Helper ---
def create_half_bridge(name, v_in, v_out, pwm_h, pwm_l, gnd_logic):
    gnd_iso = Net(f"GND_{name}")
    vdd_iso = Net(f"VDD_{name}")
    vee_iso = Net(f"VEE_{name}")
    
    dcdc = Part("test", "MGJ2D121505SC", footprint="test:MGJ2D121505SC")
    dcdc[1] += vdd_logic
    dcdc[2] += gnd_logic
    dcdc[7] += vdd_iso
    dcdc[6] += gnd_iso
    dcdc[5] += vee_iso
    
    drv = Part("test", "UCC21710", footprint="test:UCC21710")
    drv[15] += vdd_logic
    drv[9] += gnd_logic
    drv[14] += vdd_logic # Enable
    drv[10] += pwm_h
    drv[11] += pwm_l
    drv[5] += vdd_iso
    drv[8] += vee_iso
    drv[3] += gnd_iso
    
    # Mark unused pins with unique NC net to avoid role conflicts
    drv[1] += nc_drv  # AIN
    drv[2] += nc_drv  # OC
    drv[7] += nc_drv  # CLMPI
    drv[12] += nc_drv # RDY
    drv[13] += nc_drv # FLT
    drv[16] += nc_drv # APWM
    
    cd = C_0805(value="100nF")
    cd[1] += vdd_iso
    cd[2] += gnd_iso
    
    q_h = Part("test", "IMW65R015M2H", footprint="test:IMW65R015M2H")
    q_l = Part("test", "IMW65R015M2H", footprint="test:IMW65R015M2H")
    
    q_h[2] += v_in
    q_h[3] += v_out
    q_l[2] += v_out
    q_l[3] += gnd_iso
    
    for pin, q in [(4, q_h), (6, q_l)]:
        r_on = R_0805(value="10")
        r_off = R_0805(value="4.7k")
        d_on = D_SOD123()
        d_off = D_SOD123()
        
        drv[pin] += r_on[1]
        r_on[2] += q[1]
        drv[pin] += d_off[1]
        d_off[2] += q[1]
        
        q[1] += r_off[1]
        r_off[2] += gnd_iso
        q[1] += d_on[1]
        d_on[2] += gnd_iso
        
    return gnd_iso

# Primary Bridge
create_half_bridge("P_LEG1", vin, Net("P_LEG1_MID"), pwm_pri_h, pwm_pri_l, gnd_pri)
create_half_bridge("P_LEG2", vin, pri_2, pwm_pri_h, pwm_pri_l, gnd_pri)

# Secondary Bridge
create_half_bridge("S_LEG1", sec_1, vsw_1, pwm_sec_h, pwm_sec_l, gnd_pri)
create_half_bridge("S_LEG2", sec_2, vsw_2, pwm_sec_h, pwm_sec_l, gnd_pri)

ERC()
