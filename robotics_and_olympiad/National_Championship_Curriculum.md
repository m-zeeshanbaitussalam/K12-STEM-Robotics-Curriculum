# National Championship Robotics Curriculum (90 Days + Sunday Homework)
**Target Age:** 14-16 years old (Absolute Beginners - Zero Prior Knowledge).
**Duration:** 15 Weeks (6 Days/Week of Class, 1 Practical Homework on Sunday).
**Structure:** 2 to 8 specific tasks per day based on difficulty, ending with a highly detailed Saturday Competition.
**Goal:** From zero to First Place at National Competitions.

---

## Phase 1: The "Zero to Hero" On-Ramp (Weeks 1 - 4)

### Week 1: What is Electricity? (The Absolute Basics)
- **Day 1: The Spark & Breadboards**
  - Task 1: Identify components (LEDs, resistors, breadboard, jumper wires).
  - Task 2: Build a basic LED circuit with a 9V battery and a 330-ohm resistor.
  - Task 3: Use a multimeter to measure the voltage across the LED and the resistor.
  - Task 4: Calculate the current flowing through the circuit using Ohm's Law.
  - Task 5: Swap resistors (1k, 10k) and observe the LED brightness.
- **Day 2: Enter the Microcontroller**
  - Task 1: Unbox the Arduino Uno and identify the USB port, Power pins, and Digital IO pins.
  - Task 2: Install the Arduino IDE and connect the board to the PC.
  - Task 3: Upload the blank `BareMinimum` sketch to ensure the port works.
  - Task 4: Wire an external LED to Pin 13 and Ground.
- **Day 3: The "Hello World" of Hardware**
  - Task 1: Write the `pinMode(13, OUTPUT)` setup code.
  - Task 2: Write the `digitalWrite(13, HIGH)` and `delay(1000)` loop.
  - Task 3: Upload and successfully blink the external LED.
  - Task 4: Modify the code to blink the S.O.S Morse code pattern.
- **Day 4: Inputs (Buttons & Switches)**
  - Task 1: Wire a push-button to Pin 2 using a 10k pull-down resistor.
  - Task 2: Write a `digitalRead()` function to check the button state.
  - Task 3: Print "Button Pressed!" to the Serial Monitor when pressed.
  - Task 4: Make the LED turn on *only* while the button is held down.
- **Day 5: Digital vs. Analog**
  - Task 1: Wire a potentiometer (knob) to Analog Pin A0.
  - Task 2: Use `analogRead()` to print the knob values (0-1023) to the Serial Monitor.
  - Task 3: Wire an RGB LED using PWM (Pulse Width Modulation) pins (e.g., 9, 10, 11).
  - Task 4: Use `analogWrite()` to mix Red, Green, and Blue to create a Purple light.
- **Day 6: COMPETITION - "The Bomb Defusal"**
  - **The Activity:** A high-pressure, time-limited wiring and coding challenge.
  - **The Work:** Students are handed a bare breadboard, an Arduino, 3 colored LEDs (Red, Green, Blue), 3 push buttons, and a buzzer. They must wire the entire circuit from memory (including 10k pull-down resistors for the buttons) and write the logic.
  - **The Rules:** 
    1. Time limit: Exactly 60 minutes.
    2. The code must require a specific secret sequence of button presses (e.g., Red, Blue, Red, Green) to "defuse" the system.
    3. If the wrong sequence is entered, the buzzer must sound continuously.
    4. No internet access or looking at past notes allowed.
  - **Win Condition:** The first student to successfully demonstrate their defusal sequence to the instructor wins.
- **Sunday Homework (Practical):** Find a broken or old battery-powered toy in your house. Disassemble it. Identify the motor, the switch, and the battery pack. Bring the DC motor to class on Monday.

### Week 2: Logic & Motion
- **Day 7: C++ Basics (Variables & Math)**
  - Task 1: Declare `int`, `float`, and `bool` variables.
  - Task 2: Write a program that adds two variables and prints the result.
  - Task 3: Use a `for` loop to blink an LED exactly 10 times and then stop.
  - Task 4: Use a `while` loop to keep an LED on until a variable hits 100.
- **Day 8: Making Decisions (`if/else`)**
  - Task 1: Write an `if` statement to turn on a Red LED if the potentiometer > 500.
  - Task 2: Add an `else` statement to turn on a Green LED if it is < 500.
  - Task 3: Use nested `if` statements to create 3 different light zones based on the knob.
- **Day 9: Inductance & H-Bridges**
  - Task 1: Connect the scavenged Sunday motor to a 9V battery to see it spin.
  - Task 2: Wire the L298N (or TB6612) Motor Driver to the Arduino.
  - Task 3: Connect logic pins (IN1, IN2) to the Arduino and the motor to the driver outputs.
  - Task 4: Write code to spin the motor Forward for 2 seconds, then Reverse for 2 seconds.
- **Day 10: Speed Control & Drive Systems**
  - Task 1: Add a PWM pin to the Motor Driver's EN (Enable) pin.
  - Task 2: Write a `for` loop to gradually accelerate the motor from 0 to 255 (top speed).
  - Task 3: Assemble the physical robot chassis (mount 2 motors and a caster wheel).
  - Task 4: Wire both motors to the single motor driver.
- **Day 11: The Blind Drive Challenge**
  - Task 1: Write a `driveForward()` function.
  - Task 2: Write a `turnRight()` function (left motor forward, right motor reverse).
  - Task 3: Tune the `delay()` times so `turnRight()` executes a perfect 90-degree turn.
  - Task 4: Program the robot to drive in a perfect square on the floor blindly.
- **Day 6: COMPETITION - "The Blind Maze"**
  - **The Activity:** Trusting pure logic and `delay()` math without any sensors to navigate a room.
  - **The Work:** A massive "X" is taped on the floor in the hallway, 4 meters away and around a sharp corner. Students must measure the distance, calculate their robot's speed, and hardcode a sequence of timed movements.
  - **The Rules:** 
    1. Robots cannot possess any physical sensors (Ultrasonic, IR).
    2. Students are allowed exactly 3 test runs to tweak their delay timings.
    3. The robot must come to a complete stop at the end of its programmed run.
  - **Win Condition:** After the 3rd attempt, the robot that stops with its center closest to the taped "X" wins.
- **Sunday Homework (Practical):** Calculate the circumference of your robot's wheels. If the wheel spins at 100 RPM, calculate how far the robot travels in 1 second. Write the math down and bring it to class.

### Week 3: Senses & The Physical World
- **Day 13: Echolocation (Ultrasonic Sensor HC-SR04)**
  - Task 1: Wire the Trig and Echo pins of the HC-SR04 to the Arduino.
  - Task 2: Install the standard `NewPing` library.
  - Task 3: Write code to print the distance (in cm) to the Serial Monitor.
  - Task 4: Hold a book in front of the sensor and map out its maximum and minimum blind spots.
- **Day 14: Reacting to Distance**
  - Task 1: Write an `if` statement: If distance < 15cm, turn on a red LED.
  - Task 2: Mount the ultrasonic sensor to the front of the robot chassis.
  - Task 3: Combine motor code and sensor code: Drive forward until an obstacle is < 15cm, then stop.
- **Day 15: Seeing the Invisible (IR Sensors)**
  - Task 1: Wire a TCRT5000 IR sensor to a digital pin.
  - Task 2: Write code to print `HIGH` or `LOW` when the sensor sees a black line vs a white table.
  - Task 3: Use the potentiometer on the IR sensor module to calibrate its sensitivity.
- **Day 16: Combining Senses (Sensor Fusion)**
  - Task 1: Mount the IR sensor pointing down at the floor on the robot.
  - Task 2: Write a program that reads BOTH the Ultrasonic and IR sensors in the same loop.
  - Task 3: Logic task: If the Ultrasonic sees a wall OR the IR sees a black line, stop the motors.
- **Day 17: The "Don't Fall Off" Logic**
  - Task 1: Place the robot on a high table (tape a black line around the edges).
  - Task 2: Write logic so the robot drives randomly. 
  - Task 3: When the IR sensor hits the black line (or table edge), it must immediately reverse and turn away.
- **Day 18: COMPETITION - "The Security Guard"**
  - **The Activity:** A stationary test of sensor fusion and multi-layered responses.
  - **The Work:** The robot sits completely stationary inside a taped square on the floor. It must act as an alarm system.
  - **The Rules:** 
    1. If an object approaches within 50cm, the robot must flash its LEDs rapidly.
    2. If the object gets within 15cm, the robot must sound an audible buzzer.
    3. If an object crosses the taped line on the floor (detected via IR), the robot must instantly spin its wheels to "attack".
    4. All three conditions must work simultaneously without locking up the code.
  - **Win Condition:** The first student to successfully demonstrate all 3 defensive tiers flawlessly to the instructor wins.
- **Sunday Homework (Practical):** Draw a flowchart on a piece of paper for an "Obstacle Avoider" robot. It must show exactly what decisions the robot makes if it gets trapped in a corner (a dead end).

### Week 4: The Obstacle Avoider (Their First Autonomous Bot)
- **Day 19: Logic Mapping & Whiteboards**
  - Task 1: Present Sunday's flowcharts to the instructor.
  - Task 2: Translate the flowchart into pseudocode on the whiteboard.
  - Task 3: Identify flaws in the logic (e.g., what happens if it turns right and there is another wall?).
- **Day 20: Coding the Avoider**
  - Task 1: Write the primary `loop()` for scanning distances.
  - Task 2: Code the `evasiveManeuver()` function (Stop -> Reverse 1 sec -> Turn Right 1 sec).
  - Task 3: Upload and test the basic avoidance logic on the floor.
- **Day 21: The Problem with `delay()`**
  - Task 1: Run the robot fast. Observe how it crashes into walls because it is "blind" while turning (during the `delay()` function).
  - Task 2: Introduce the `millis()` function conceptually (looking at a clock instead of going to sleep).
  - Task 3: Replace one `delay()` in their code with a `millis()` timer.
- **Day 22: Hardware Tuning**
  - Task 1: The robot is too jerky. Lower the PWM speed of the motors to 150.
  - Task 2: The ultrasonic sensor is getting false readings. Write a small function to take 3 distance readings and average them.
  - Task 3: Tune the turning time so it turns exactly 45 degrees instead of 90 to weave through obstacles faster.
- **Day 23: The Corner Escape Algorithm**
  - Task 1: Write a variable that counts how many times the robot has turned left in a row.
  - Task 2: If `leftTurns > 3`, force the robot to reverse and spin 180 degrees to escape a dead-end loop.
- **Day 24: COMPETITION - "The Demolition Derby Arena"**
  - **The Activity:** An ultimate test of autonomous survivability and sensor robustness.
  - **The Work:** Instructors build a 3m x 3m walled arena filled with randomized obstacles, dead-end traps, and moving boxes.
  - **The Rules:** 
    1. All student robots are placed into the arena at the same time.
    2. If a robot crashes into a wall or another robot and gets stuck for more than 5 seconds, it is eliminated.
    3. If a robot gets caught in an infinite loop (e.g., trapped in a corner continuously turning left and right), it is eliminated.
  - **Win Condition:** The last robot moving autonomously without getting stuck wins the derby.
- **Sunday Homework (Practical):** Watch a provided 10-minute video on "Arduino Finite State Machines". Write down the 3 main states a washing machine goes through.

---

## Phase 2: The "Beast Mode" Transition (Weeks 5 - 9)

### Week 5: Professional C++ & Killing `delay()`
- **Day 25: Graduating IDEs**
  - Task 1: Uninstall Arduino IDE. Install VS Code and the PlatformIO extension.
  - Task 2: Create a new project. Understand the `platformio.ini` file.
  - Task 3: Port the obstacle avoider code into VS Code. Fix the newly highlighted syntax warnings.
- **Day 26: Finite State Machines (FSM)**
  - Task 1: Define an `enum` for Robot States (e.g., `SEARCHING`, `TURNING`, `REVERSING`).
  - Task 2: Write a `switch/case` block in the main loop to handle these states.
  - Task 3: Refactor the entire obstacle avoider code to use the FSM architecture instead of nested `if/else`.
- **Day 27: The `millis()` Revolution**
  - Task 1: Ban the `delay()` command permanently.
  - Task 2: Write a blink program using `millis()` that blinks an LED every 500ms without blocking.
  - Task 3: Integrate the `millis()` timer into the FSM so the robot tracks how long it has been turning.
- **Day 28: Hardware Interrupts**
  - Task 1: Wire a mechanical bumper switch to Pin 2 (Interrupt Pin).
  - Task 2: Write an Interrupt Service Routine (ISR) function that instantly cuts motor power.
  - Task 3: Attach the interrupt using `attachInterrupt(digitalPinToInterrupt(2), ISR, FALLING)`.
  - Task 4: Crash the robot into a wall and watch the interrupt stop it in nanoseconds.
- **Day 29: The Multitasking Challenge**
  - Task 1: Make the robot drive forward.
  - Task 2: Make the built-in LED blink every 200ms.
  - Task 3: Print the ultrasonic distance every 100ms.
  - Task 4: Ensure all three tasks run simultaneously using `millis()` and FSMs. No lag allowed.
- **Day 30: COMPETITION - "The Multitasker's Race"**
  - **The Activity:** Proving the absolute death of the `delay()` function.
  - **The Work:** Students must navigate their robots through a simple straight-line obstacle course, but the robot must perform secondary tasks.
  - **The Rules:** 
    1. The robot must navigate the course as fast as possible.
    2. WHILE driving, the robot must flash an external LED exactly every 100 milliseconds.
    3. Instructors will film the LED in slow motion. If the LED stutters, pauses, or skips a beat (proving the student secretly used a blocking function or `delay()`), the robot is instantly disqualified.
  - **Win Condition:** The fastest robot to complete the course with a perfectly unbroken LED heartbeat wins.
- **Sunday Homework (Practical):** Research "Direct Port Manipulation for ATmega328P". Find the specific memory register name used to control Digital Pins 8-13 (Hint: PORTB). Write it down.

### Week 6: Bare-Metal & Pointers (Under the Hood)
- **Day 31: Direct Port Manipulation**
  - Task 1: Ban `digitalWrite()`. 
  - Task 2: Use `DDRB = B00100000;` to set Pin 13 as an output.
  - Task 3: Use `PORTB |= (1 << 5);` to turn the LED on.
  - Task 4: Rewrite the motor direction code using only Port registers for extreme execution speed.
- **Day 32: Memory as Mailboxes (Pointers)**
  - Task 1: Declare an `int` and print its memory address using the `&` operator.
  - Task 2: Create a pointer variable `int* ptr` to store that address.
  - Task 3: Change the value of the original variable by dereferencing the pointer (`*ptr = 5`).
- **Day 33: Passing by Reference**
  - Task 1: Write a function that takes a variable by value and tries to change it (fails).
  - Task 2: Rewrite the function to take the variable by reference (`&`) and successfully change it.
  - Task 3: Create a large `struct` for sensor data and pass it to functions using pointers to save RAM.
- **Day 34: Library Destruction**
  - Task 1: Locate the standard `NewPing` (Ultrasonic) library folder on the hard drive.
  - Task 2: Open the `.cpp` and `.h` files and read the raw C++ code.
  - Task 3: Copy only the raw timer logic into your own project and delete the library include.
- **Day 35: Advanced Structs**
  - Task 1: Create a `RobotState` struct containing speed, heading, and sensor data.
  - Task 2: Write a pointer-based function that resets all data in the struct to zero simultaneously.
- **Day 36: COMPETITION - "The Memory Efficiency Race"**
  - **The Activity:** Writing the absolute leanest, fastest, and most efficient C++ code possible.
  - **The Work:** Students are given a complex logic puzzle (e.g., reading 3 sensors, doing complex math on the data, and controlling 2 motors). They must write the code using ONLY port manipulation and pointers.
  - **The Rules:** 
    1. No Arduino standard libraries allowed (no `digitalWrite`, `analogRead`).
    2. Code must compile successfully in PlatformIO and perform the requested task.
    3. The instructor will check the memory usage output during compilation.
  - **Win Condition:** The student whose code consumes the lowest amount of RAM (SRAM) and Flash Memory, while successfully performing the task, wins.
- **Sunday Homework (Practical):** Watch a video on the "PID Control Loop". Write down what P, I, and D stand for, and write a 1-sentence plain-English explanation for each.

### Week 7: Advanced PID Control (Line Follower)
- **Day 37: Line Follower Arrays & Analog ADCs**
  - Task 1: Wire an 8-sensor analog IR array (e.g., QTR-8A).
  - Task 2: Write a bare-metal ADC polling loop to read all 8 sensors instantly.
  - Task 3: Write an algorithm that outputs a single "Error" value from -400 to +400 indicating where the line is under the array.
- **Day 38: The 'P' (Proportional)**
  - Task 1: Write the equation: `MotorSpeed = BaseSpeed + (Error * Kp)`.
  - Task 2: Implement this in C++.
  - Task 3: Test on the track. Tune `Kp` until the robot follows the line but violently wobbles.
- **Day 39: The 'D' (Derivative)**
  - Task 1: Calculate the Derivative: `Derivative = Error - LastError`.
  - Task 2: Update the equation: `MotorSpeed = BaseSpeed + (Error * Kp) + (Derivative * Kd)`.
  - Task 3: Tune `Kd` to dampen the wobble and force the robot to look ahead and smooth out turns.
- **Day 40: The 'I' (Integral) & Windup**
  - Task 1: Calculate the Integral: `Integral = Integral + Error`.
  - Task 2: Add logic to prevent "Integral Windup" (cap the maximum value of the Integral).
  - Task 3: Complete the full PID equation and begin tuning.
- **Day 41: Dynamic Tuning**
  - Task 1: Spend the day physically tuning the P, I, and D numbers on the track.
  - Task 2: Write logic that maps wheel speed based on the severity of the error (fast on straights, slow on curves).
- **Day 42: COMPETITION - "The PID Drag Race"**
  - **The Activity:** Perfecting mathematical control for raw speed.
  - **The Work:** Instructors lay out a massive black-line track featuring 5-meter straights, sharp 90-degree corners, and wide sweeping curves. 
  - **The Rules:** 
    1. Robots must navigate the track autonomously.
    2. If a robot loses the line entirely, it incurs a 5-second penalty.
    3. Students are judged on two metrics: Total Time, and Oscillation (how badly the robot wobbles on straights).
  - **Win Condition:** The fastest robot to complete 3 laps with the smoothest visual execution wins.
- **Sunday Homework (Practical):** Tape a small pen to the back of your robot. Write code to make it draw a perfect circle on a piece of paper on the floor. 

### Week 8: Odometry & Encoders
- **Day 43: Wiring Optical Encoders**
  - Task 1: Install optical encoder discs on the motors.
  - Task 2: Wire the encoder sensors to the Arduino's hardware interrupt pins (Pins 2 and 3).
  - Task 3: Write an ISR to simply count `ticks++` every time the wheel moves.
- **Day 44: Geometry of Motion (Math Day)**
  - Task 1: Measure wheel diameter with calipers. Calculate the circumference (`C = Pi * D`).
  - Task 2: Write C++ math to convert encoder `ticks` into millimeters traveled.
  - Task 3: Code the robot to drive exactly 1000mm (1 meter) and stop automatically.
- **Day 45: Differential Drive Kinematics**
  - Task 1: Measure the "Track Width" (distance between left and right wheels).
  - Task 2: Write the math to calculate the robot's heading (Angle/Theta) based on the difference between left and right encoder ticks.
  - Task 3: Track and print the exact (X, Y) coordinate of the robot in real-time to the Serial Monitor.
- **Day 46: Closed-Loop Speed Control**
  - Task 1: Calculate current motor RPM using encoder ticks over a 50ms time window.
  - Task 2: Write a secondary PID loop just for the wheels. 
  - Task 3: Set target RPM to 100. Grab the wheel with your hand to add friction; watch the PID loop automatically spike the PWM power to maintain 100 RPM.
- **Day 47: The Coordinate Grid**
  - Task 1: Write a `driveTo(x, y)` function using pure Kinematics.
  - Task 2: Command the robot to drive from (0,0) to (1000, 500) smoothly.
- **Day 48: COMPETITION - "The Blind Target Drop"**
  - **The Activity:** Trusting odometry, encoders, and math over external sensors.
  - **The Work:** A massive coordinate grid is taped to the floor. Instructors place a 2-inch target at random physical coordinates (e.g., X:1540mm, Y:-620mm). 
  - **The Rules:** 
    1. Students are given the coordinates. They must input them into their `driveTo(x, y)` function.
    2. External sensors (Ultrasonic, IR) are strictly disabled.
    3. The robot must use its wheel encoders and kinematics math to navigate to the exact point and stop.
  - **Win Condition:** Instructors measure the distance from the center of the robot to the center of the target using a tape measure. Closest bot wins.
- **Sunday Homework (Practical):** Play the mobile game "Flow Free" or "Maze King" for 30 minutes. Think about the rules your brain uses to solve a maze. Write down a 3-step rule for solving a basic maze.

### Week 9: Mid-Semester Exams & Optimization
- **Day 49: Code Peer Review**
  - Task 1: Swap laptops with a partner.
  - Task 2: Read their Kinematics and PID code.
  - Task 3: Identify 3 areas where their code is inefficient (e.g., using `float` when `int` would work).
  - Task 4: Rewrite the inefficient sections for them.
- **Day 50: Hardware Optimization**
  - Task 1: Disassemble the robot.
  - Task 2: Clean all motor gears, re-solder any weak wire joints, and shorten unnecessarily long wires to reduce resistance.
  - Task 3: Reassemble and run a calibration test.
- **Day 51: Advanced Calibration Routines**
  - Task 1: Write a startup routine where the robot spins 360 degrees.
  - Task 2: During the spin, record the max/min light values in the room to the EEPROM (permanent memory).
  - Task 3: Use these values to automatically scale the IR sensors so they never need manual tuning again.
- **Day 52: Mid-Semester Theory Exam**
  - Task 1: Written test on C++ syntax, pointers, Ohm's law, and hardware interrupts.
  - Task 2: Math test: Manually calculate the X/Y position of a robot given wheel ticks.
- **Day 53: Preparation for the Gauntlet**
  - Task 1: Combine the PID Line Follower code with the Obstacle Avoidance FSM.
  - Task 2: Ensure the transitions between following a line and dodging a block are seamless.
- **Day 54: COMPETITION - "The Mid-Semester Mock Championship"**
  - **The Activity:** Combining everything learned in the first 9 weeks into a single run.
  - **The Work:** Instructors build a "Gauntlet" track. It begins with a high-speed line-following section, transitions into a 1-meter blind kinematics drive zone (no line), and ends in an obstacle avoidance maze.
  - **The Rules:** 
    1. Robots must transition between all 3 software states autonomously without student intervention.
    2. Time penalties apply for hitting walls or losing the line.
  - **Win Condition:** The lowest overall time wins the Mid-Semester Championship trophy.
- **Sunday Homework (Practical):** Draw a 4x4 grid on paper. Shade in a few squares as "walls". Write a number in every empty square showing how many steps it takes to get to the center. (This is the primer for Flood Fill).

---

## Phase 3: Championship Algorithms & Hardware (Weeks 10 - 15)

### Week 10: Graph Theory & Maze Mapping Basics (Micromouse)
- **Day 55: The Array Grid**
  - Task 1: Explain Micromouse rules.
  - Task 2: Create a 2D Array `int maze[16][16]` in C++.
  - Task 3: Define bitwise flags for walls (North = 1, East = 2, South = 4, West = 8).
  - Task 4: Write code to populate a cell with a wall flag.
- **Day 56: Dead Reckoning with Sensors**
  - Task 1: Mount 3 IR distance sensors (Left, Front, Right) at 45/90 degree angles.
  - Task 2: Write logic: If left sensor < 5cm, update the `maze` array to indicate a West wall at the current X/Y coordinate.
  - Task 3: Drive forward one cell and repeat the mapping.
- **Day 57: The "Right Wall Hugger"**
  - Task 1: Write an algorithm that always keeps a wall on the right side of the robot.
  - Task 2: Implement logic: If right is open, turn right. Else if front is open, go forward. Else turn left.
  - Task 3: Test the wall hugger in a physical wooden maze.
- **Day 58: Flaws of the Wall Hugger**
  - Task 1: Place the robot in a maze with an "island" in the center. Watch it get stuck in an infinite loop.
  - Task 2: Discuss why mapping and pathfinding (graph theory) is required to beat complex mazes.
- **Day 59: Memory & Mapping Optimization**
  - Task 1: Optimize the 2D array to use 8-bit integers (`uint8_t`) instead of 16-bit to save massive amounts of RAM.
  - Task 2: Write a function to print the map visually to the Serial Monitor (using ASCII characters for walls).
- **Day 60: COMPETITION - "The Mapper"**
  - **The Activity:** Data acquisition accuracy under pressure.
  - **The Work:** Instructors build a 6x6 physical wooden maze. The layout is kept secret until the competition starts.
  - **The Rules:** 
    1. Robots are placed at the start cell. They must drive through the maze autonomously.
    2. After the run (or when the robot hits a dead end and stops), students plug a USB cable into the robot.
    3. The robot must dump a visual 2D array printout of the maze to the Serial Monitor.
  - **Win Condition:** The student whose printed map matches the physical maze with 100% accuracy in the shortest time wins.
- **Sunday Homework (Practical):** Download the ESP32 datasheet. Find the page detailing the dual-core architecture. Write down the clock speed and the names of the two cores.

### Week 11: The Flood Fill Algorithm
- **Day 61: The "Water Flow" Concept**
  - Task 1: Initialize the 16x16 array with distances radiating outwards from the center (Center = 0, next cells = 1, etc.).
  - Task 2: Write a C++ function to print this distance grid to the terminal.
- **Day 62: Implementing the Queue**
  - Task 1: Write a custom FIFO (First-In-First-Out) Queue data structure in C++ (or use `std::queue` if using standard libs).
  - Task 2: Write logic to push neighboring cells into the queue for evaluation.
- **Day 63: Recalculating Paths**
  - Task 1: Integrate sensor data. When the robot hits a wall, update the map.
  - Task 2: Trigger the Flood Fill function to recalculate all distances in the grid instantly.
  - Task 3: Program the robot to always drive towards the cell with the lowest distance number.
- **Day 64: Software Simulation**
  - Task 1: Test the Flood Fill logic entirely in a pure C++ terminal script (no hardware).
  - Task 2: Feed it fake wall data and watch it successfully recalculate the path to 0.
- **Day 65: The First Search Run**
  - Task 1: Flash the Flood Fill code to the physical robot.
  - Task 2: Place it in the physical maze.
  - Task 3: Watch it explore, hit dead ends, update its map, and eventually find the center.
- **Day 66: COMPETITION - "The Flood Fill Sprint"**
  - **The Activity:** A purely software-based algorithm optimization race.
  - **The Work:** Students are provided with a massive 32x32 maze array stored in a text file. Their C++ Flood Fill code must parse the file, map it, and find the shortest path from corner to center.
  - **The Rules:** 
    1. No physical hardware is used; this is compiled and run directly in the IDE terminal.
    2. Instructors will use a time-profiling tool to measure the execution time of the C++ script.
  - **Win Condition:** The student whose code executes the mathematical solve in the fewest CPU milliseconds wins.
- **Sunday Homework (Practical):** Design a custom logo for your robotics team on paper. We will use this logo next week to etch into your custom PCB.

### Week 12: Enter the ESP32 (32-Bit Power & RTOS)
- **Day 67: Retiring the Arduino**
  - Task 1: Swap the 8-bit Arduino for the 32-bit ESP32 Dev Board.
  - Task 2: Re-wire all components (Note: ESP32 is 3.3V logic, not 5V! Implement level shifters if necessary).
  - Task 3: Update PlatformIO `platformio.ini` for the ESP32 framework.
- **Day 68: Real-Time Operating Systems (RTOS)**
  - Task 1: Introduction to FreeRTOS. Explain the difference between Core 0 and Core 1.
  - Task 2: Create a FreeRTOS Task: `xTaskCreatePinnedToCore()`.
  - Task 3: Pin the motor PID loop to Core 1, and the Sensor reading loop to Core 0.
- **Day 69: Mutexes (Preventing Explosions)**
  - Task 1: Explain race conditions (when two cores try to edit the `maze` array at the exact same millisecond).
  - Task 2: Implement a `SemaphoreHandle_t` (Mutex).
  - Task 3: Lock the variable before Core 0 writes to it, and unlock it after.
- **Day 70: WiFi & WebSockets**
  - Task 1: Set up the ESP32 as a WiFi Access Point (AP).
  - Task 2: Connect your laptop to the robot's WiFi network.
  - Task 3: Set up an asynchronous WebSocket server on the ESP32.
- **Day 71: The Web Dashboard**
  - Task 1: Write a basic HTML/JS webpage with 3 sliders (P, I, D).
  - Task 2: Serve the webpage from the ESP32 to the laptop browser.
  - Task 3: Move the sliders on the laptop and watch the variables change live on the robot without recompiling.
- **Day 72: COMPETITION - "The Pit Stop Challenge"**
  - **The Activity:** Fast tuning under extreme pressure using wireless telemetry.
  - **The Work:** All student robots are intentionally "sabotaged" by the instructor (P, I, and D values are set to completely garbage numbers, causing the robot to shake violently).
  - **The Rules:** 
    1. USB cables are strictly forbidden.
    2. When the timer starts, students must connect their smartphones to the robot's ESP32 WiFi network, load their custom Web Dashboard, and slide the values.
    3. They have exactly 5 minutes to wirelessly tune the robot back to perfection while it drives.
  - **Win Condition:** The student with the fastest time on the track after the 5-minute tuning window wins.
- **Sunday Homework (Practical):** Install KiCad software on your laptop. Complete the built-in "Blinking LED" KiCad tutorial to learn how to draw a schematic.

### Week 13: Custom PCB Design (Getting off Breadboards)
- **Day 73: Why Breadboards Fail at Nationals**
  - Task 1: Discuss parasitic capacitance, stray inductance, and breadboard weight.
  - Task 2: Open KiCad. Create a new project.
  - Task 3: Recreate the entire Micromouse circuit (ESP32, motor drivers, sensors) in the Schematic Editor.
- **Day 74: Footprints and Nets**
  - Task 1: Assign physical footprints to the schematic symbols (e.g., matching the exact pin spacing of the ESP32).
  - Task 2: Export the Netlist and move to the PCB Layout Editor.
- **Day 75: PCB Routing**
  - Task 1: Define the board outline (size limits for Micromouse).
  - Task 2: Route the power traces (making them thick to handle high current).
  - Task 3: Route the signal traces (making them thin).
- **Day 76: Copper Pours & DRC**
  - Task 1: Create a Ground Plane (Copper Pour) across the entire bottom layer to reduce noise.
  - Task 2: Run the Design Rule Check (DRC) to ensure no traces are crossing and shorting out.
  - Task 3: Add the team logo (from Sunday homework) to the Silkscreen layer.
- **Day 77: Gerber Generation**
  - Task 1: Add mounting holes for the motors and battery pack to the PCB design.
  - Task 2: Generate the final Gerber files used for manufacturing.
- **Day 78: COMPETITION - "The PCB Roast"**
  - **The Activity:** Hardware elegance and professional peer review.
  - **The Work:** Students export the 3D model of their custom PCB design from KiCad and project it onto the wall for the entire class to see.
  - **The Rules:** 
    1. Instructors and peers will "roast" the design, looking for fatal errors: 90-degree trace bends, components placed too close together, missing ground planes, or thin power lines.
    2. Designs must pass the software DRC (Design Rule Check) with zero errors.
  - **Win Condition:** The most elegant, compact, and electrically sound PCB design (voted on by the instructor panel) wins.
- **Sunday Homework (Practical):** Research LiPo battery safety. Write down what happens if a LiPo battery is punctured or over-discharged below 3.0V per cell.

### Week 14: Weight Optimization & Assembly
- **Day 79: Battery Chemistry & Power**
  - Task 1: Ditch the heavy 18650 batteries. Introduce lightweight high-discharge LiPo batteries.
  - Task 2: Calculate the C-Rating required to run the motors at stall-current.
  - Task 3: Solder a proper XT30 connector for the battery.
- **Day 80: 3D Modeling & CAD**
  - Task 1: Evaluate the current chassis weight.
  - Task 2: Use CAD (Tinkercad or Fusion360) to design lighter motor mounts.
  - Task 3: Send files to the 3D printer.
- **Day 81: Soldering the Custom PCB**
  - Task 1: Receive the manufactured PCBs (or mill them in class).
  - Task 2: Solder header pins, motor drivers, and resistors to the professional board.
  - Task 3: Continuity testing with a multimeter before applying power.
- **Day 82: System Integration**
  - Task 1: Mount the finished PCB, 3D printed parts, and LiPo battery into a singular, tight robot package.
  - Task 2: Flash the ESP32 RTOS Flood Fill code onto the new hardware.
  - Task 3: Run a basic diagnostic to ensure all sensors and motors survived the transplant.
- **Day 83: Acceleration & Physics**
  - Task 1: Use Kinematics to measure the robot's 0-to-Top-Speed acceleration time.
  - Task 2: Tweak the PWM acceleration curves to prevent wheel slip on a dusty track.
- **Day 84: COMPETITION - "The Power-to-Weight Drag Race"**
  - **The Activity:** Physics and weight optimization.
  - **The Work:** Robots are completely assembled with their new custom PCBs and 3D printed parts. 
  - **The Rules:** 
    1. All robots are weighed on a precision gram scale.
    2. Power-to-Weight ratio is mathematically calculated.
    3. Robots race on a 10-meter straight line. 
  - **Win Condition:** The lightest robot with the fastest acceleration time wins.
- **Sunday Homework (Practical):** Rest. Review all your code. Prepare for the pressure of the final week.

### Week 15: The National Championship Gauntlet
- **Day 85: The "Unknown Variable" Day**
  - Task 1: Instructors intentionally sabotage one hardware connection or introduce a logic bug in the code.
  - Task 2: Students have a strict 2-hour time limit to debug using multimeters and serial logs.
  - Task 3: First to restore their robot to 100% functionality wins.
- **Day 86: Extreme Environmental Calibration**
  - Task 1: Set up the maze/track outside in the sun, or use extreme stadium spotlights.
  - Task 2: Watch the IR sensors fail.
  - Task 3: Use the wireless Web Dashboard to re-tune threshold values instantly without touching the robot.
- **Day 87: Speed Runs (The Dash)**
  - Task 1: The robot executes its search run (Flood Fill) to find the center of the maze.
  - Task 2: Once mapped, position the robot at the start for the "Speed Run".
  - Task 3: The robot must use diagonal movements and smooth PID cornering to hit the center in under 10 seconds.
- **Day 88: Final Code Freeze**
  - Task 1: Absolutely no more new features allowed.
  - Task 2: Only tuning and bug fixes based on the week's tests.
  - Task 3: Clean up code formatting and add extensive comments.
- **Day 89: Technical Interviews**
  - Task 1: Students stand before a panel of instructors/engineers.
  - Task 2: Defend their code architecture, memory management, and PCB layout choices.
  - Task 3: Graded on professional engineering communication and deep technical understanding.
- **Day 90: COMPETITION - THE NATIONAL MOCK CHAMPIONSHIP**
  - **The Activity:** The Grand Finale. An exact replica of a National Championship tournament.
  - **The Work:** Instructors build a championship-spec maze and line follower track. Parents, faculty, and peers are invited to watch. A live scoreboard tracks times.
  - **The Rules:** 
    1. Strict competition rules apply (e.g., if a student touches their robot during a run, they are disqualified).
    2. Robots get 3 official runs. The best time is recorded.
    3. Final scores are a combination of the physical run time, the Technical Interview score, and PCB elegance.
  - **Win Condition:** The student with the highest overall score is crowned the National Mock Champion, proving they are ready for the real thing.
