from skidl import *

# Nets
vin = Net("VIN")
gnd_pri = Net("GND_PRI")
pwm_pri_h = Net("PWM_PRI_H")
pwm_pri_l = Net("PWM_PRI_L")
pwm_sec_h = Net("PWM_SEC_H")
pwm_sec_l = Net("PWM_SEC_L")
vsw_1 = Net("VSW_1")
vsw_2 = Net("VSW_2")

# Power Rails
vdd_logic = Net("VDD_LOGIC")

# Templates
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")
C_film = Part("test", "C_film", TEMPLATE, footprint="test:C_film")
L_power = Part("test", "Inductor_power", TEMPLATE, footprint="test:Inductor_power")
D_BAT = Part("test", "D", TEMPLATE, footprint="test:BAT165")
MOSFET = Part("test", "IMW65R015M2H", TEMPLATE, footprint="test:IMW65R015M2H")
DRIVER = Part("test", "UCC21710", TEMPLATE, footprint="test:UCC21710")
ISO_DC = Part("test", "MGJ2D121505SC", TEMPLATE, footprint="test:MGJ2D121505SC")

# 1. Primary Power Supply (Buck for Logic)
u_buck = Part("test", "TPS54302", footprint="test:TPS54302")
u_buck[3] += vin
u_buck[1] += gnd_pri
u_buck[2] += vdd_logic 
u_buck[5] += NC
u_buck[6] += NC
c_buck = C_0805(value="10uF")
c_buck[1] += vdd_logic
c_buck[2] += gnd_pri

# 2. Transformer and Interstage
xfmr = Part("test", "transformer_PQ5050", footprint="test:transformer_PQ5050")
pri_1 = Net("PRI_1")
pri_2 = Net("PRI_2")
xfmr[1,2,3] += pri_1
xfmr[4,5,6] += pri_2
sec_1 = Net("SEC_1")
sec_2 = Net("SEC_2")
xfmr[7,8,9] += sec_1
xfmr[10,11,12] += sec_2

# DC Blocking Cap and Inductor on one leg midpoint
c_block = C_film(value="1uF")
l_series = L_power()
mid_pri_a = Net("MID_PRI_A")
mid_pri_a += c_block[1]
c_block[2] += l_series[1,2,3,4,5,6]
l_series[7,8,9,10,11,12] += pri_1
mid_pri_b = Net("MID_PRI_B")
mid_pri_b += pri_2

# 3. Bridge Construction Logic
def build_half_bridge(name, v_in, v_out_net, pwm_in, gnd_iso_name):
    gnd_iso = Net(gnd_iso_name)
    vdd_iso = Net(f"VDD_{name}")
    vee_iso = Net(f"VEE_{name}")
    
    drv = DRIVER()
    drv[15] += vdd_logic
    drv[9] += gnd_pri
    drv[10] += pwm_in
    drv[11] += NC
    drv[14] += vdd_logic
    drv[3] += gnd_iso
    drv[5] += vdd_iso
    drv[8] += vee_iso
    drv[2] += NC
    drv[7] += NC
    drv[12] += NC
    drv[13] += NC
    drv[16] += NC
    
    iso = ISO_DC()
    iso[1] += vdd_logic
    iso[2] += gnd_pri
    iso[7] += vdd_iso
    iso[6] += gnd_iso
    iso[5] += vee_iso
    
    cd = C_0805(value="100nF")
    cd[1] += vdd_iso
    cd[2] += gnd_iso
    
    q_h = MOSFET()
    q_l = MOSFET()
    q_h[2] += v_in
    q_h[3] += v_out_net
    q_l[2] += v_out_net
    q_l[3] += gnd_iso
    
    def add_gate_resistors(drv_pin, q_gate):
        r_on = R_0805(value="10")
        r_off = R_0805(value="4.7")
        d_off = D_BAT()
        drv_pin += r_on[1]
        r_on[2] += q_gate
        drv_pin += d_off[1]
        d_off[2] += r_off[1]
        r_off[2] += q_gate
        
    add_gate_resistors(drv[4], q_h[1])
    add_gate_resistors(drv[6], q_l[1])

# Primary Bridge
build_half_bridge("PRI_A", vin, mid_pri_a, pwm_pri_h, "GND_PRI_A")
build_half_bridge("PRI_B", vin, mid_pri_b, pwm_pri_l, "GND_PRI_B")

# Secondary Bridge
# Secondary side reference
gnd_sec_ref = Net("GND_SEC_REF")
build_half_bridge("SEC_A", sec_1, vsw_1, pwm_sec_h, "GND_SEC_A")
build_half_bridge("SEC_B", sec_2, vsw_2, pwm_sec_l, "GND_SEC_B")

# Tie secondary isolated grounds to common reference
Net("GND_SEC_A") += gnd_sec_ref
Net("GND_SEC_B") += gnd_sec_ref

ERC()
