from skidl import *

# --- Nets ---
vin = Net("VIN")
gnd_pri = Net("GND_PRI")
vcc_12v = Net("VCC_12V")

# PWM Inputs
pwm_1h = Net("PWM_1_H")
pwm_1l = Net("PWM_1_L")
pwm_2h = Net("PWM_2_H")
pwm_2l = Net("PWM_2_L")

# Outputs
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
u_buck[5] += NC # EN floating = enabled
u_buck[6] += u_buck[2] # Boot strap

l_buck = Part("test", "L", value="10uH", footprint="test:L_0805")
l_buck[1] += u_buck[2]
l_buck[2] += vcc_12v

c_buck_out = C_0805(value="100uF")
c_buck_out[1] += vcc_12v
c_buck_out[2] += gnd_pri

r_fb1 = R_0805(value="100k")
r_fb2 = R_0805(value="10k")
vcc_12v += r_fb1[1]
r_fb1[2] += u_buck[4]
u_buck[4] += r_fb2[1]
r_fb2[2] += gnd_pri

# --- Helper function for Half-Bridge ---
def add_half_bridge(pwm_h, pwm_l, vsw_node, bridge_id):
    # Domain Nets
    gnd_hs = Net(f"GND_HS_{bridge_id}")
    gnd_ls = Net(f"GND_LS_{bridge_id}")
    vdd_hs = Net(f"VDD_HS_{bridge_id}")
    vee_hs = Net(f"VEE_HS_{bridge_id}")
    vdd_ls = Net(f"VDD_LS_{bridge_id}")
    vee_ls = Net(f"VEE_LS_{bridge_id}")

    # Driver
    drv = Part("test", "UCC21710", footprint="test:UCC21710")
    drv[15] += vcc_12v
    drv[9] += gnd_pri
    drv[14] += vcc_12v # EN high
    drv[10] += pwm_h
    drv[11] += pwm_l
    drv[3] += gnd_pri # COM
    
    # Driver Power
    drv[5] += vdd_hs # High side VDD
    drv[8] += vee_hs # High side VEE
    # Note: UCC21710 is a dual channel driver, but for strict isolation 
    # and power supply requirements per the prompt, we treat the secondary side.
    # In reality, OUTH and OUTL share the same secondary supply in a half-bridge.
    # We will use one isolated DC/DC for the pair.
    
    # Isolated DC/DC for this half-bridge
    iso = Part("test", "MGJ2D121505SC", footprint="test:MGJ2D121505SC")
    iso[1] += vcc_12v
    iso[2] += gnd_pri
    iso[7] += vdd_hs # +VOUT
    iso[6] += gnd_hs # 0V
    iso[5] += vee_hs # -VOUT
    
    # MOSFETs
    q_h = Part("test", "IMW65R015M2H", footprint="test:IMW65R015M2H")
    q_l = Part("test", "IMW65R015M2H", footprint="test:IMW65R015M2H")
    
    q_h[2] += vin
    q_h[3] += vsw_node
    q_l[2] += vsw_node
    q_l[3] += gnd_hs # Low side source to isolated GND
    
    # Gate Drive Circuitry (Turn-on/off separate)
    def connect_gate(drv_pin, mos_gate, gnd_ref):
        r_on = R_0805(value="10")
        r_off = R_0805(value="4.7")
        d_on = D_SOD123()
        d_off = D_SOD123()
        
        # Path: Driver -> R_on -> Gate
        drv_pin += r_on[1]
        r_on[2] += mos_gate
        
        # Path: Driver -> R_off -> Gate
        drv_pin += r_off[1]
        r_off[2] += mos_gate
        
        # Diodes for speed control
        # d_on bypasses r_on during turn-off
        d_on[1] += mos_gate
        d_on[2] += drv_pin
        # d_off bypasses r_off during turn-on
        d_off[1] += drv_pin
        d_off[2] += mos_gate

    connect_gate(drv[4], q_h[1], gnd_hs)
    connect_gate(drv[6], q_l[1], gnd_hs)
    
    # Decoupling
    c_dec = C_0805(value="100nF")
    c_dec[1] += vdd_hs
    c_dec[2] += gnd_hs

# --- Instantiate Bridges ---
add_half_bridge(pwm_1h, pwm_1l, vsw_1, "1")
add_half_bridge(pwm_2h, pwm_2l, vsw_2, "2")

ERC()
