# Professional Robotics Engineering Syllabus

This syllabus is designed to transition students from foundational concepts to professional-grade robotics engineering. The curriculum is highly rigorous, prioritizing deep understanding of hardware, datasheets, and raw C/C++ programming over copy-pasting or AI-assisted coding. 

By the end of Week 6 (1.5 months), students will have built and programmed an Obstacle Avoidance Robot and a PID-controlled Line Follower from scratch using Arduino and ESP32.

---

## 1. Learning Pattern & Methodology

To train professional engineers rather than hobbyists, the course follows a strict pedagogical pattern:
- **No-AI Coding Policy**: Students must write code from scratch. Reliance on AI generation is prohibited; reading official documentation, datasheets, and understanding low-level code is mandatory.
- **Theory (20%)**: Mathematical foundations, physics of electronics, and control theory.
- **Simulation (30%)**: Prototyping code and logic in virtual environments before touching hardware to prevent burnout and hardware damage.
- **Hardware Integration (50%)**: Hands-on wiring, soldering, and mechanical assembly.
- **Documentation**: Students must maintain an engineering notebook (Markdown or physical) detailing circuit diagrams, state machines, and debugging logs.

## 2. Platforms & Resources

### Simulation & Development Environments
- **Tinkercad Circuits**: For initial basic electronics and basic Arduino logic.
- **Wokwi**: Advanced simulation for ESP32, WiFi/Bluetooth stacks, and complex logic without hardware.
- **PlatformIO (VS Code)**: The primary professional IDE. We will move away from the basic Arduino IDE quickly to teach project structuring, library management, and professional C/C++ development.
- **Fritzing / KiCad**: For documenting circuit diagrams and transitioning to PCB design later.

### Hardware Kit (For the First 1.5 Months)
- **Microcontrollers**: Arduino Uno R3, ESP32 Dev Board.
- **Actuators**: DC Gear Motors, L298N or TB6612FNG Motor Drivers, Micro Servos.
- **Sensors**: HC-SR04 Ultrasonic Sensors, TCRT5000 IR Sensor Arrays (Analog/Digital).
- **Essentials**: Multimeter, breadboards, jumper wires, battery packs (18650 Li-ion), robotic chassis.

## 3. Graded Learning Progression

Assessment is continuous and mirrors professional engineering reviews:
1. **Gate-Check Quizzes**: Conceptual checks on C++ syntax, Ohm's law, and microcontroller architecture.
2. **Simulation Submissions**: Code must compile and run in Wokwi before hardware is issued.
3. **Code Reviews**: Code is graded on structure, avoidance of blocking functions (like `delay()`), use of state machines, and readability.
4. **Hardware Demos**: Video or live demonstrations of the robot handling edge cases (e.g., 90-degree turns on a line, corner traps for obstacle avoiders).

---

## Phase 1: Foundations to Autonomous Bots (Weeks 1 - 6)
*Target: Independent development of Obstacle Avoider and Line Follower on Arduino & ESP32.*

### Week 1: Embedded C++ & Microcontroller Architecture
- **Topics**: Variables, data types, loops, conditionals, functions, bitwise operations.
- **Hardware/Theory**: How GPIO pins work, digital vs. analog signals, pull-up/pull-down resistors.
- **Professional Skill**: Reading the Atmega328P and ESP32 datasheets. Transitioning from Arduino IDE to PlatformIO.
- **Deliverable**: Wokwi simulation of complex LED patterns using bitwise math and non-blocking timers (`millis()`).

### Week 2: Actuation, Power, & Basic Electronics
- **Topics**: Voltage, current, resistance, Ohm's Law, Power logic.
- **Hardware**: H-Bridges (Motor Drivers), PWM (Pulse Width Modulation), DC Motors, 18650 Batteries.
- **Professional Skill**: Understanding power domains (logic power vs. motor power), calculating current draw, using a multimeter.
- **Deliverable**: Hardware setup of a motor driver; writing a C++ class to cleanly control motor direction and speed.

### Week 3: Sensors, Interrupts, & Timers
- **Topics**: Polling vs. Interrupts, Hardware Timers, ADC (Analog to Digital Conversion).
- **Hardware**: HC-SR04 Ultrasonic Sensor, IR Sensors.
- **Professional Skill**: Writing non-blocking code. Capturing sensor data accurately using hardware interrupts instead of `pulseIn()`.
- **Deliverable**: A robust sensor library written from scratch that filters out noise from the ultrasonic sensor.

### Week 4: The Obstacle Avoider
- **Topics**: Finite State Machines (FSM), Reactive Control Architectures, Sensor Fusion Basics.
- **Hardware**: Integrating the chassis, motors, driver, and ultrasonic sensor.
- **Professional Skill**: Structuring a multi-file C++ project. Debugging mechanical vs. electrical vs. software issues.
- **Deliverable (Graded)**: A fully functional Obstacle Avoider. It must not get stuck in corners (requires memory of past states in the FSM).

### Week 5: The Line Follower - Boolean Logic
- **Topics**: Digital sensor arrays, Bang-Bang control, Thresholding.
- **Hardware**: Attaching IR arrays, calibrating sensors for different ambient lights.
- **Professional Skill**: Calibration routines. Writing code that adapts to environmental changes automatically.
- **Deliverable**: A line follower capable of navigating a simple track using a 3-sensor array and basic if/else logic.

### Week 6: The Line Follower - Advanced PID Control & ESP32
- **Topics**: Proportional-Integral-Derivative (PID) Control systems, tuning heuristics (Ziegler-Nichols).
- **Hardware**: Analog IR array (e.g., QTR-8A), swapping Arduino for ESP32.
- **Professional Skill**: Implementing a math-heavy control loop. Using ESP32 WebSockets to send real-time PID tuning parameters from a laptop to the robot wirelessly without recompiling.
- **Deliverable (Milestone)**: A high-speed, smooth line follower navigating complex curves. Code must feature an ESP32 web server for live PID tuning.

---

## Phase 2: Intermediate Robotics (Weeks 7 - 12)
*Target: Kinematics, Encoders, IoT, and Robotic Arms.*

- **Week 7: RTOS (Real-Time Operating Systems)**: Introduction to FreeRTOS on the ESP32. Task scheduling, mutexes, and semaphores.
- **Week 8: Odometry & Encoders**: Using optical/magnetic encoders. Calculating wheel speeds and distances.
- **Week 9: 2D Kinematics**: Differential drive kinematics. Tracking the robot's X, Y, and Theta coordinates in real-time.
- **Week 10: Closed-Loop Speed Control**: Cascaded PID controllers (position and velocity loops).
- **Week 11: Arm Kinematics**: Forward and Inverse Kinematics for a 3-DOF robotic arm using Servos.
- **Week 12: Capstone Project**: A micromouse/maze-solving robot using the Flood Fill algorithm, or a remote IoT-controlled surveillance bot.

---

## Phase 3: Advanced Robotics & Autonomy (Months 4 - 6)
*Target: Linux, ROS 2, and Computer Vision.*

- **Month 4: Introduction to ROS 2 (Robot Operating System)**: Nodes, Topics, Services, and Actions. Transitioning to Linux (Ubuntu) and Python/C++ development on a Raspberry Pi or Jetson Nano.
- **Month 5: Computer Vision**: OpenCV, color tracking, ArUco marker detection, and lane detection using a Pi Camera.
- **Month 6: SLAM & Navigation**: 2D LiDAR integration, Simultaneous Localization and Mapping (SLAM), Navigation2 (Nav2) stack for autonomous point-to-point path planning.
