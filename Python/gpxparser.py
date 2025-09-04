# import ElementTree for XML parsing and serial for serial communication
import xml.etree.ElementTree as ET
import serial
import time

# total distance covered during the activity
dist = 0.0

# Parse the GPX file and get the root element (gpx)
tree = ET.parse('') # add your gpx file path here
root = tree.getroot()

# find all track points (trkpt) in the GPX file
points = root.findall('.//{http://www.topografix.com/GPX/1/1}trkpt')

# setup serial communication (port and baudrate 9600 which is enough for gps data that comes every second)
ser = serial.Serial('COM3', 9600, timeout=1) # replace 'COM3' with your serial port if its different


# send GPS data to serial port with 1 second delay between each point
for point in points:
    curtime = point.find('{http://www.topografix.com/GPX/1/1}time').text
    lat = point.attrib['lat']
    lon = point.attrib['lon']
    lat1 = lat[:10]
    lon1 = lon[:10]
    ele = point.find('{http://www.topografix.com/GPX/1/1}ele').text
    elef = float(ele)
    line = f"{lat1},{lon1},{elef:.1f}\n"
    ser.write(line.encode())
    time.sleep(1)
    print(f"Time: {curtime}")
    # read response from serial port if available
    response = ser.readline().decode().strip()
    print(f"Speed (m/s): {response}")
    adding = float(response)

    # For biking activities, we assume the speed can be between 0 to 15 m/s
    # For running activities, we assume the speed can be between 0 to 10 m/s 
    # For driving activities, we assume the speed can be between 0 to 28 m/s (100 km/h)
    # Change the condition based on your activity type  (if adding < 28 and adding > 0: for driving)

    if adding < 10 and adding > 0:
        dist += adding
    else :
        dist += 2.5  # assuming average speed of 2.5 m/s if the reading is invalid (This assumes the person is on foot, for biking use 7.0, for driving use 15.0)
    print(f"Total Distance: {dist:.2f} m \n \n")

# close the serial port
ser.close()

    





    
    