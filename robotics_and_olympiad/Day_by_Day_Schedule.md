# Day-by-Day Robotics Schedule (Weeks 1-6)

**Assumption**: 5 days a week, 2 hours per day (Total: 30 Days / 60 Hours).
**Core Philosophy for Peak Interest**: 
- **The 15-Minute Hook**: Every day starts with a mind-blowing demonstration, a real-world story (e.g., Mars Rovers, Tesla Autopilot), or a mini-challenge.
- **Quick Wins**: Students must see a tangible result (a blinking light, a spinning motor) before the end of every single class. 
- **Gamification**: Fridays (Day 5 of each week) are always competition/challenge days. 

---

## Week 1: Foundations & "Making it Alive"
*Goal: Demystify electronics and C++. Move away from Arduino IDE to professional tools.*

* **Day 1: The "Hello World" of Robotics**
  * **Hook (15m)**: Showcase the final Week 6 high-speed Line Follower. Tell them: "You will build this from scratch."
  * **Action (1h 45m)**: Introduce Wokwi simulator. Write the first C++ code to make an LED blink in an SOS pattern.
* **Day 2: The Engineer's Toolkit & Multimeter Magic**
  * **Hook (15m)**: Measure the electrical resistance of the students' bodies using a multimeter.
  * **Action**: Understand Voltage, Current, Resistance. Wire up buttons and buzzers. Task: Build a reaction tester circuit.
* **Day 3: Digital vs. Analog & PWM**
  * **Hook (15m)**: Show how a TV screen makes colors using only Red, Green, and Blue (RGB).
  * **Action**: Introduce Pulse Width Modulation (PWM). Task: Program an RGB LED to smoothly transition through the rainbow (Mood Lamp) without using the `delay()` function.
* **Day 4: Professional Workflows (PlatformIO)**
  * **Hook (15m)**: Show a spaghetti code file vs. a professionally structured multi-file C++ project. 
  * **Action**: Install VS Code & PlatformIO. Port their Wokwi simulation code to physical hardware (Arduino Uno).
* **Day 5: Week 1 Challenge - "The Bomb Defusal"**
  * **Gamification**: Students get a breadboard with 3 colored wires, a button, and an LED. They have 2 hours to write code that requires a specific sequence of button presses to stop a countdown timer printed to the Serial Monitor.

## Week 2: Motion, Power, and Mechanics
*Goal: Safely power and control heavy loads (motors) using H-Bridges.*

* **Day 6: Motor Basics & The H-Bridge**
  * **Hook (15m)**: Explain why connecting a motor directly to an Arduino will instantly destroy the microcontroller (Inductive kickback).
  * **Action**: Wire up the L298N/TB6612FNG motor driver. Spin a DC motor forward and backward.
* **Day 7: Speed Control & Physics**
  * **Hook (15m)**: Discuss the physics of torque vs. speed and how gearboxes work.
  * **Action**: Use PWM to control motor speed. Task: Write a function to gradually accelerate a motor from 0 to 100%.
* **Day 8: Mechanical Assembly**
  * **Hook (15m)**: Look at different robot drivetrains (Ackermann vs. Differential/Tank drive).
  * **Action**: Assemble the robotic chassis, mount motors, battery pack (18650s), and motor drivers. Cable management basics.
* **Day 9: Tank Drive Logic (C++ Classes)**
  * **Hook (15m)**: How does a tank steer without a steering wheel? (Differential steering).
  * **Action**: Object-Oriented Programming (OOP) intro. Write a `RobotDrive` C++ class with methods: `forward()`, `reverse()`, `turnLeft()`, `turnRight()`.
* **Day 10: Week 2 Challenge - "Blind Navigation"**
  * **Gamification**: Place an "X" on the floor using tape, 2 meters away and around a corner. Students must write a hardcoded sequence of movements to reach the X precisely without sensors. Closest bot wins.

## Week 3: Senses - Seeing the World
*Goal: Understand how robots perceive their environment without blocking code.*

* **Day 11: Echolocation (Ultrasonic Sensor HC-SR04)**
  * **Hook (15m)**: Explain how bats and submarines "see" using sound.
  * **Action**: Wire the HC-SR04. Write code to print the distance to an obstacle to the Serial Plotter.
* **Day 12: Advanced Timing & Interrupts**
  * **Hook (15m)**: The flaw of `delay()` and `pulseIn()`—show how a robot crashes into a wall because it was "sleeping" for 100ms.
  * **Action**: Learn Hardware Timers and Interrupts. Rewrite the ultrasonic code to update distance in the background without blocking the main loop.
* **Day 13: Infrared Senses (TCRT5000)**
  * **Hook (15m)**: Look at a TV remote through a phone camera to see the invisible IR light.
  * **Action**: Wire digital IR sensors. Task: Make the robot stop automatically when it detects a black line on a white table.
* **Day 14: Sensor Fusion**
  * **Hook (15m)**: Why self-driving cars use Cameras + Radar + LiDAR. One sensor is never enough.
  * **Action**: Combine Ultrasonic and IR code into a single non-blocking loop. 
* **Day 15: Week 3 Challenge - "The Security Guard"**
  * **Gamification**: The robot sits stationary. It must sound an alarm and flash lights if someone walks within 50cm, AND log exactly how long the intruder was present.

## Week 4: The Brain (Obstacle Avoider)
*Goal: Implement Finite State Machines (FSM) to give the robot "intelligence".*

* **Day 16: Finite State Machines (FSM)**
  * **Hook (15m)**: How video game AI (like Pac-Man ghosts) makes decisions. 
  * **Action**: Map out the Obstacle Avoider logic on a whiteboard (States: DRIVING, BACKING_UP, TURNING, SCANNING). 
* **Day 17: Implementing FSM in C++**
  * **Hook (15m)**: Show a massive, unreadable nest of `if/else` statements vs. a clean `switch/case` FSM.
  * **Action**: Write the C++ framework for the Obstacle Avoider state machine.
* **Day 18: Corner Traps & State Memory**
  * **Hook (15m)**: Watch a Roomba get stuck in a tight corner and escape. How does it know it's stuck?
  * **Action**: Add "memory" variables to the FSM so the robot knows if it has turned left 3 times in a row, forcing a reverse maneuver to escape corners.
* **Day 19: The Reality Gap (Hardware Tuning)**
  * **Hook (15m)**: Simulation vs. Reality—why the real world is messy (friction, battery voltage drops, sensor noise).
  * **Action**: Put the bots in a physical arena. Spend 2 hours tuning threshold distances, turn speeds, and sensor noise filters.
* **Day 20: Week 4 Challenge - "The Demolition Derby Arena"**
  * **Gamification**: Bots are placed in a walled arena full of randomized obstacles. The bot that survives the longest without colliding or getting permanently stuck wins. 

## Week 5: The Line Follower (Boolean Logic)
*Goal: Fast reactive control systems.*

* **Day 21: Bang-Bang Control**
  * **Hook (15m)**: How a basic air conditioner thermostat works (On/Off control). 
  * **Action**: Implement a 1-sensor line follower. It will visibly wobble (Bang-Bang control). Discuss why it's inefficient.
* **Day 22: Multi-Sensor Arrays**
  * **Hook (15m)**: The importance of peripheral vision. 
  * **Action**: Upgrade to a 3-sensor or 5-sensor IR array. Write logic to handle Left, Center, and Right deviations.
* **Day 23: Environmental Calibration**
  * **Hook (15m)**: Turn off the room lights and watch all the robots fail. IR is affected by ambient light.
  * **Action**: Write a startup calibration sequence. The robot spins in a circle on startup to record the maximum and minimum IR values in the room, setting dynamic thresholds.
* **Day 24: Sharp Turns and Gaps**
  * **Hook (15m)**: What happens when the road ends?
  * **Action**: Add logic to handle 90-degree intersections, T-junctions, and 5cm gaps in the line line.
* **Day 25: Week 5 Challenge - "The Boolean Drag Race"**
  * **Gamification**: A winding track is laid out. Students race their bots for the fastest lap time. (They will realize the bots jitter too much to be truly fast, setting the stage for Week 6).

## Week 6: Professional Autonomy (ESP32 & PID)
*Goal: Smooth mathematical control loops and IoT debugging.*

* **Day 26: Enter the ESP32 (32-Bit Power)**
  * **Hook (15m)**: Compare the specs of the 8-bit Arduino (16MHz) to the 32-bit ESP32 (240MHz, Dual Core, WiFi/BT). 
  * **Action**: Swap the microcontroller. Get the ESP32 connected to the local WiFi network.
* **Day 27: Introduction to PID Control**
  * **Hook (15m)**: Show a video of a SpaceX rocket landing. Explain how Proportional, Integral, and Derivative math keeps it perfectly balanced.
  * **Action**: Break down the math. Calculate the "Error" (distance from the center of the line). Implement the Proportional (P) band.
* **Day 28: Adding I and D**
  * **Hook (15m)**: Why the 'P' isn't enough (overshooting and steady-state error). 
  * **Action**: Add the Integral and Derivative terms to the C++ control loop.
* **Day 29: Wireless Telemetry & Tuning**
  * **Hook (15m)**: Imagine having to re-upload code via USB every time you want to change a tuning value. It takes hours.
  * **Action**: Host a Web Server on the ESP32. Students build a simple HTML page to slide bars for P, I, and D values, updating the robot's logic instantly over WiFi while it drives.
* **Day 30: The Ultimate Showdown (Graduation)**
  * **Gamification**: The final competition track. It includes long straights, sharp hairpins, and varying lighting conditions. The student with the fastest, smoothest PID-controlled robot wins the course championship. 
