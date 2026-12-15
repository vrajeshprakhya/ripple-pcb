from skidl import *

# --- Nets ---
vin = Net("VIN")
gnd_pri = Net("GND_PRI")
vdd_logic = Net("VDD_LOGIC")

# Control Inputs
pwm_pri_h = Net("PWM_PRI_H")
pwm_pri_l = Net("PWM_PRI_L")
pwm_sec_h = Net("PWM_SEC_H")
pwm_sec_l = Net("PWM_SEC_L")

# Output Ports
vsw_1 = Net("VSW_1")
vsw_2 = Net("VSW_2")

# Transformer Ports
tx_pri_1 = Net("TX_PRI_1")
tx_pri_2 = Net("TX_PRI_2")
tx_sec_1 = Net("TX_SEC_1")
tx_sec_2 = Net("TX_SEC_2")

# --- Templates ---
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")
C_FILM = Part("test", "C_film", TEMPLATE, footprint="test:C_film")
L_PWR = Part("test", "Inductor_power", TEMPLATE, footprint="test:Inductor_power")
MOS = Part("test", "IMW65R015M2H", TEMPLATE, footprint="test:IMW65R015M2H")
DRV = Part("test", "UCC21710", TEMPLATE, footprint="test:UCC21710")
ISO_DC = Part("test", "MGJ2D121505SC", TEMPLATE, footprint="test:MGJ2D121505SC")

# --- Primary Power Supply (Buck) ---
buck = Part("test", "TPS54302", footprint="test:TPS54302")
# Decoupling for buck_vin
c_vin_dec = C_0805(value="100nF")
c_vin_dec[1] += vin
c_vin_dec[2] += gnd_pri

buck[3] += vin
buck[1] += gnd_pri
# Unique NC nets to avoid role conflicts
buck[5] += Net("NC_BUCK_EN") 
buck[2] += Net("BUCK_SW")

# Feedback for 12V
r_fb1 = R_0805(value="100k")
r_fb2 = R_0805(value="10k")
buck[2] += r_fb1[1] 
r_fb1[2] += buck[4]
buck[4] += r_fb2[1]
r_fb2[2] += gnd_pri

# Bootstrap
c_boot = C_0805(value="100nF")
c_boot[1] += buck[6]
c_boot[2] += Net("BUCK_SW")

# Output filter
l_buck = L_PWR(value="10uH")
l_buck[1,2,3,4,5,6] += Net("BUCK_SW")
l_buck[7,8,9,10,11,12] += vdd_logic
c_out = C_0805(value="100uF")
c_out[1] += vdd_logic
c_out[2] += gnd_pri

# --- Bridge Helper Function ---
def create_half_bridge(name, v_bus, gnd_ref, pwm_in, out_node):
    gnd_iso = Net(f"GND_{name}_ISO")
    vdd_iso = Net(f"VDD_{name}_ISO")
    vee_iso = Net(f"VEE_{name}_ISO")
    
    dcdc = ISO_DC()
    dcdc[1] += vdd_logic
    dcdc[2] += gnd_pri
    dcdc[7] += vdd_iso
    dcdc[6] += gnd_iso
    dcdc[5] += vee_iso
    
    u = DRV()
    u[15] += vdd_logic
    u[9] += gnd_pri
    u[10] += pwm_in
    u[11] += Net(f"NC_{name}_IN_M")
    u[14] += vdd_logic 
    u[5] += vdd_iso
    u[8] += vee_iso
    u[3] += gnd_iso
    
    # Unused pins - Unique NC nets for each IC to avoid role conflicts
    u[1] += Net(f"NC_{name}_AIN")
    u[2] += Net(f"NC_{name}_OC")
    u[7] += Net(f"NC_{name}_CLMP")
    u[12] += Net(f"NC_{name}_RDY")
    u[13] += Net(f"NC_{name}_FLT")
    u[16] += Net(f"NC_{name}_APWM")
    
    c_dec = C_0805(value="100nF")
    c_dec[1] += vdd_iso
    c_dec[2] += gnd_iso
    
    q_h = MOS()
    q_l = MOS()
    q_h[2] += v_bus
    q_h[3] += out_node
    q_l[2] += out_node
    q_l[3] += gnd_ref
    
    def gate_drive(drv_pin, mos_gate):
        # R_on is the primary path: Driver -> R_on -> Gate
        r_on = R_0805(value="10")
        drv_pin += r_on[1]
        r_on[2] += mos_gate
        
        # R_off is the parallel discharge path: Gate -> R_off -> Driver
        # Diode ensures R_off is only used for turn-off
        r_off = R_0805(value="47k")
        d_off = Part("test", "D", footprint="test:D_SOD123")
        
        mos_gate += r_off[1]
        r_off[2] += d_off[1] # Anode
        d_off[2] += drv_pin   # Cathode
        
    gate_drive(u[4], q_h[1])
    gate_drive(u[6], q_l[1])
    
    return out_node

# --- Primary Bridge ---
mid_p1 = Net("MID_P1")
create_half_bridge("P_LEG1", vin, gnd_pri, pwm_pri_h, mid_p1)

c_block = C_FILM(value="1uF")
c_block[1] += mid_p1
c_block[2] += Net("P1_BLOCK_OUT")

l_series = L_PWR(value="100uH")
l_series[1,2,3,4,5,6] += Net("P1_BLOCK_OUT")
l_series[7,8,9,10,11,12] += tx_pri_1

mid_p2 = Net("MID_P2")
create_half_bridge("P_LEG2", vin, gnd_pri, pwm_pri_l, mid_p2)
mid_p2 += tx_pri_2

# --- Secondary Bridge ---
mid_s1 = Net("MID_S1")
create_half_bridge("S_LEG1", vsw_1, vsw_2, pwm_sec_h, mid_s1)
mid_s1 += tx_sec_1

mid_s2 = Net("MID_S2")
create_half_bridge("S_LEG2", vsw_1, vsw_2, pwm_sec_l, mid_s2)
mid_s2 += tx_sec_2

ERC()
