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
buck[3] += vin
buck[1] += gnd_pri
buck[5] += NC
# Simple feedback for 5V (approx)
rfb = R_0805(value="10k")
rfb[1] += buck[4]
rfb[2] += gnd_pri
c_buck = C_0805(value="100nF")
c_buck[1] += buck[2]
c_buck[2] += gnd_pri
# VDD_LOGIC is derived from SW node or external filter, here simplified
vdd_logic += buck[2]

# 2. Transformer and Series Components
xfmr = Part("test", "transformer_PQ5050", footprint="test:transformer_PQ5050")
# Primary Windings
pri_1 = Net("PRI_1")
pri_2 = Net("PRI_2")
xfmr[1,2,3] += pri_1
xfmr[4,5,6] += pri_2
# Secondary Windings
sec_1 = Net("SEC_1")
sec_2 = Net("SEC_2")
xfmr[7,8,9] += sec_1
xfmr[10,11,12] += sec_2

# Primary Series Inductor and DC Block Cap
l_series = Part("test", "Inductor_power", footprint="test:Inductor_power")
l_series[1,2,3,4,5,6] += pri_1
l_series[7,8,9,10,11,12] += Net("PRI_FILTERED")

c_block = C_film(value="1uF")
c_block[1] += Net("PRI_FILTERED")
c_block[2] += Net("PRI_LEG_A_MID")

# 3. Full Bridges Helper
def create_half_bridge(name, v_in, v_out, pwm_in, gnd_ref):
    # MOSFETs
    q_h = MOSFET()
    q_l = MOSFET()
    q_h[2] += v_in
    q_h[3] += v_out
    q_l[2] += v_out
    q_l[3] += gnd_ref
    
    # Driver
    drv = DRIVER()
    drv[15] += vdd_logic
    drv[9] += gnd_pri
    drv[14] += vdd_logic # Enable
    drv[10] += pwm_in
    drv[11] += NC
    drv[12] += NC
    drv[13] += NC
    drv[16] += NC
    drv[1] += NC
    drv[2] += NC
    drv[7] += NC
    
    # Isolated Power for this driver
    iso = ISO_DC()
    iso[1] += vdd_logic
    iso[2] += gnd_pri
    iso[7] += drv[5] # VDD
    iso[6] += drv[3] # COM
    iso[5] += drv[8] # VEE
    
    # Decoupling
    c_vdd = C_0805(value="1uF")
    c_vdd[1] += drv[5]
    c_vdd[2] += drv[3]
    c_vee = C_0805(value="1uF")
    c_vee[1] += drv[8]
    c_vee[2] += drv[3]
    c_dec = C_0805(value="100nF")
    c_dec[1] += drv[15]
    c_dec[2] += drv[9]

    # Gate Resistors with Turn-on/off control
    def gate_circuit(drv_pin, q_gate):
        r_on = R_0805(value="10")
        r_off = R_0805(value="10")
        d_on = Part("test", "D", footprint="test:D_SOD123")
        d_off = Part("test", "D", footprint="test:D_SOD123")
        
        drv_pin += r_on[1]
        drv_pin += d_off[1] # Anode
        
        r_on[2] += q_gate
        r_on[2] += d_on[2] # Cathode
        
        d_off[2] += r_off[1]
        r_off[2] += q_gate
        r_off[2] += d_on[1] # Anode
        
    gate_circuit(drv[4], q_h[1])
    gate_circuit(drv[6], q_l[1])
    
    return q_h, q_l

# Primary Bridge
# Leg A
q_p_ah, q_p_al = create_half_bridge("P_A", vin, Net("PRI_LEG_A_MID"), pwm_pri_h, gnd_pri)
# Leg B
q_p_bh, q_p_bl = create_half_bridge("P_B", vin, pri_2, pwm_pri_l, gnd_pri)

# Secondary Bridge
# Leg A
q_s_ah, q_s_al = create_half_bridge("S_A", sec_1, vsw_1, pwm_sec_h, Net("GND_SEC_A"))
# Leg B
q_s_bh, q_s_bl = create_half_bridge("S_B", sec_2, vsw_2, pwm_sec_l, Net("GND_SEC_B"))

ERC()
