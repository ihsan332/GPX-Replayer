Project: Garmin GPX streamer
------------------------------------------------------------------------------------------------------------------------------------------
Description: This project takes a gpx file as input and parses through it for latitude, longitude, and elevation data. It then sends
that data through a virtual COM port with pyserial to an STM32 microcontroller which calculates speed and sends that data back through 
UART. User will be able to see the a live replay of the time and distance covered with speed in m/s.
-----------------------------------------------------------------------------------------------------------------------------------------
Hardware/Software Requirements:
- STM32 NUCLEO BOARD (Must have USB mini port)
- USB MINI to USB Cable
- STM32CubeIDE 
- Any IDE compatible with Python (must have time, pyserial, and ElementTree imported)
- Garmin Watch with 'Every Second Recording' (Garmin is reccomended)
-----------------------------------------------------------------------------------------------------------------------------------------
Installation:
1. Ensure that the GPX file you want to parse is using the GPX 1.1 namespace (http://www.topografix.com/GPX/1/1)
2. Install python at (https://www.python.org/downloads/) and pyserial at (https://pypi.org/project/pyserial/)
3. Ensure you have STM32CubeIDE downloaded and configured with your nucleo board
4. Download the GarminGpx Folder
5. In the STM32CubeIDE, go to File -> Open Projects from File System -> Directory (Top Left)
6. Select the GarminGpx Folder and click Finish
7. In your python IDE, open the python source file located in GarminGpx -> Python
8. Ensure the baud rate is the same on the python code and in your .ioc file in the STM32 IDE
9. Download your GPX file and paste the pathway between the quotes in ET.parse('')
10. Run main.c in the STM32CubeIDE and wait for it to exit before running the python script

-----------------------------------------------------------------------------------------------------------------------------------------
Usage:
- If your doing a bike activity instead of a swim, change the values in the if-else block to the reccomended values included in the 
comments
- Values largely outside of the norm or incorrect calculations could be the result of your Garmin watch using Smart recording instead of
Every Second Recording. This program will only produce accurate results with every second recording as it operates under the assumption 
that track points are logged every second.
-----------------------------------------------------------------------------------------------------------------------------------------
Additional Notes:
- This program was intended for Garmin GPX files that are downloadable after activities, however any GPX file that came from a device that
records latitude and longitude every second, and uses the GPX 1.1 namespace will work with this program in theory.