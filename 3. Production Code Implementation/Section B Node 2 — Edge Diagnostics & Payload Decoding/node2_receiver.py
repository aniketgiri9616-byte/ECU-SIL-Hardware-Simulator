import can

# Initialize bus connection to the same virtual channel
bus = can.interface.Bus(interface='udp_multicast', channel='225.0.0.250')

print("==========================================================")
print("Node 2: Edge Diagnostic Node Active [Monitoring Stream...]")
print("==========================================================")

# Safety threshold definitions
VOLTAGE_CRITICAL_MIN = 320  # Minimum safe pack voltage
TEMP_CRITICAL_MAX = 95      # Maximum safe thermal ceiling

try:
    while True:
        # Block until a packet is received on the bus
        msg = bus.recv(timeout=1.0)
        
        # Isolate message frames originating from the Powertrain ECU (0x0A1)
        if msg and msg.arbitration_id == 0x0A1:
            # Byte Deserialization (Reconstructing raw bytes back to integers)
            voltage = (msg.data[0] << 8) | msg.data[1]
            motor_temp = msg.data[2]
            raw_hex = msg.data.hex().upper()
            
            # Real-Time Safety Evaluation
            status = "HEALTHY"
            if voltage < VOLTAGE_CRITICAL_MIN or motor_temp > TEMP_CRITICAL_MAX:
                status = "🚨 CRITICAL FAULT DETECTED"
                
            # Print side-by-side verification: Raw Frame vs Decoded Metrics
            print(f"[ID: 0x{msg.arbitration_id:03X}] RAW: {raw_hex} | {voltage}V | {motor_temp}°C | STATUS: {status}")
            
            if "CRITICAL" in status:
                print(f"    [ANALYTICS ALERT] Action Required: Voltage Sag/Thermal Event Logged.")

except KeyboardInterrupt:
    print("\nMonitoring terminated by user.")