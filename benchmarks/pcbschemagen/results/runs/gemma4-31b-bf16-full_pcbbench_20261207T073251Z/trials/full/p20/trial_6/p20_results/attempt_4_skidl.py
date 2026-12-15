from skidl import *

# Nets
vin = Net("VIN")
gnd_pri = Net("GND_PRI")
vdd_logic = Net("VDD_LOGIC")

# PWM Inputs
pwm_pri_h = Net("PWM_PRI_H")
pwm_pri_l = Net("PWM_PRI_L")
pwm_sec_h = Net("PWM_SEC_H")
pwm_sec_l = Net("PWM_SEC_L")

# Output Nets
vsw_1 = Net("VSW_1")
vsw_2 = Net("VSW_2")

# Templates
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")
C_film = Part("test", "C_film", TEMPLATE, footprint="test:C_film")
MOSFET = Part("test", "IMW65R015M2H", TEMPLATE, footprint="test:IMW65R015M2H")
DRIVER = Part("test", "UCC21710", TEMPLATE, footprint="test:UCC21710")
ISO_DC = Part("test", "MGJ2D121505SC", TEMPLATE, footprint="test:MGJ2D121505SC")

# 1. Primary Power Supply for Drivers
buck = Part("test", "TPS54302", footprint="test:TPS54302")
c_vin_dec = C_0805(value="100nF")
c_vin_dec[1] += vin
c_vin_dec[2] += gnd_pri

buck[3] += vin
buck[1] += gnd_pri
# Fix: Connect EN to VIN instead of NC to avoid __NOCONNECT role conflict
buck[5] += vin 

c_boot = C_0805(value="100nF")
c_boot[1] += buck[6]
c_boot[2] += buck[2]

l_filter = Part("test", "L", value="4.7uH", footprint="test:L_0805")
l_filter[1] += buck[2]
l_filter[2] += vdd_logic

c_filter = C_0805(value="10uF")
c_filter[1] += vdd_logic
c_filter[2] += gnd_pri

rfb = R_0805(value="10k")
rfb[1] += buck[4]
rfb[2] += gnd_pri

# 2. Transformer and Series Components
xfmr = Part("test", "transformer_PQ5050", footprint="test:transformer_PQ5050")
pri_1 = Net("PRI_1")
pri_2 = Net("PRI_2")
xfmr[1,2,3] += pri_1
xfmr[4,5,6] += pri_2
sec_1 = Net("SEC_1")
sec_2 = Net("SEC_2")
xfmr[7,8,9] += sec_1
xfmr[10,11,12] += sec_2

l_series = Part("test", "Inductor_power", footprint="test:Inductor_power")
l_series[1,2,3,4,5,6] += pri_1
l_series[7,8,9,10,11,12] += Net("PRI_FILTERED")

c_block = C_film(value="1uF")
c_block[1] += Net("PRI_FILTERED")
c_block[2] += Net("PRI_LEG_A_MID")

# 3. Full Bridges Helper
def create_half_bridge(name, v_in, v_out, pwm_in, gnd_ref):
    q_h = MOSFET()
    q_l = MOSFET()
    q_h[2] += v_in
    q_h[3] += v_out
    q_l[2] += v_out
    q_l[3] += gnd_ref
    
    drv = DRIVER()
    drv[15] += vdd_logic
    drv[9] += gnd_pri
    drv[14] += vdd_logic 
    drv[10] += pwm_in
    
    # Fix: Use unique nets for unused pins to avoid __NOCONNECT role conflicts
    drv[11] += Net(f"NC_{name}_11")
    drv[12] += Net(f"NC_{name}_12")
    drv[13] += Net(f"NC_{name}_13")
    drv[16] += Net(f"NC_{name}_16")
    drv[1] += Net(f"NC_{name}_1")
    drv[2] += Net(f"NC_{name}_2")
    drv[7] += Net(f"NC_{name}_7")
    
    iso = ISO_DC()
    iso[1] += vdd_logic
    iso[2] += gnd_pri
    iso[7] += drv[5] 
    iso[6] += drv[3] 
    iso[5] += drv[8] 
    
    c_vdd = C_0805(value="1uF")
    c_vdd[1] += drv[5]
    c_vdd[2] += drv[3]
    c_vee = C_0805(value="1uF")
    c_vee[1] += drv[8]
    c_vee[2] += drv[3]
    c_dec = C_0805(value="100nF")
    c_dec[1] += drv[15]
    c_dec[2] += drv[9]

    def gate_circuit(drv_pin, q_gate):
        r_on = R_0805(value="10")
        r_off = R_0805(value="10")
        d_on = Part("test", "D", footprint="test:D_SOD123")
        d_off = Part("test", "D", footprint="test:D_SOD123")
        drv_pin += r_on[1]
        drv_pin += d_off[1] 
        r_on[2] += q_gate
        r_on[2] += d_on[2] 
        d_off[2] += r_off[1]
        r_off[2] += q_gate
        r_off[2] += d_on[1] 
        
    gate_circuit(drv[4], q_h[1])
    gate_circuit(drv[6], q_l[1])
    return q_h, q_l

# Primary Bridge
q_p_ah, q_p_al = create_half_bridge("P_A", vin, Net("PRI_LEG_A_MID"), pwm_pri_h, gnd_pri)
q_p_bh, q_p_bl = create_half_bridge("P_B", vin, pri_2, pwm_pri_l, gnd_pri)

# Secondary Bridge
q_s_ah, q_s_al = create_half_bridge("S_A", sec_1, vsw_1, pwm_sec_h, Net("GND_SEC_A"))
q_s_bh, q_s_bl = create_half_bridge("S_B", sec_2, vsw_2, pwm_sec_l, Net("GND_SEC_B"))

ERC()
