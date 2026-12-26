<p align="right"><a href="roadmap.zh.md"><img src="../assets/lang-en.svg" alt="English · 切换到中文" height="34"></a></p>

<sub>[🏠 Home](../README.md) › [🧭 Docs](README.md) › 🗺️ Roadmap</sub>

# 🗺️ Roadmap

First make the car safe and reliable. Then add senses. Then let it drive itself.

```mermaid
flowchart LR
    P0["0 · Build<br/>✅"] --> P1["1 · Drive safely<br/>🔨 now"] --> P2["2 · Count wheel turns"] --> P3["3 · Hold a steady speed"] --> P4["4 · React to surroundings"] --> P5["5 · See with a camera"] --> P6["6 · ROS 2"] --> P7["7 · Self-driving"]
```

`[x]` done and tested on the car. `[ ]` not finished; a note says when part of it is done.

> **Two questions that are easy to mix up:** "What is in front of me?" is answered by the laser sensors. "Where am I?" is answered by counting wheel turns. Drawing the driven path therefore needs Phases 2 and 3, not a better laser.

## Phase 0: Build ✅

- [x] Put together the chassis, motors, wheels and upper deck.
- [x] Mount the Raspberry Pi, motor driver, battery, fuse and switch.

## Phase 1: Drive safely 🔨

**Driving**

- [x] Move each side, then all four wheels: forward, backward, stop.
- [x] Drive with the PS5 controller, including spinning left and right.
- [x] Pause before every change of direction.
- [x] Stop when the controller disconnects, tested while driving.
- [x] Drive on the ground (about 10 minutes, August 16).
- [ ] Measure how straight the car drives without steering.
- [ ] Find the controller automatically.
- [ ] Decide whether the car should also stop when the controller is silent for too long. A stick held still sends nothing, so this is not simple.
- [ ] Start and run without a computer connected.
- [ ] Define and test safe start, shutdown and emergency stop.

**360° scanner (RPLIDAR C1)**

- [x] Mount it, connect it, find out where 0° points.
- [ ] Check its distances. *Partly done: two distances, within about 15 mm.*
- [ ] Eight small steps from mounting check to "nearest object in front". They are described in the [RPLIDAR C1 notes](sensors/rplidar-c1.md#step-1).

**Stop before obstacles**

- [x] Read the front sensor (STP-23L) and decode its data.
- [x] Mount it facing forward.
- [ ] Find out how it behaves at its limits. *Partly done: accuracy and beam width are known; "nothing in front" and dark objects are not.*
- [ ] Measure where exactly the beam points.
- [ ] Measure the distance from the sensor to the front edge of the car.
- [ ] Measure the braking distance, and choose the stopping distance from it.
- [ ] Decide which sensor does the job, and what happens to the other one.
- [ ] Define what counts as "the sensor cannot be trusted", and treat that as an obstacle.
- [ ] Block driving forward when something is too close. The driver keeps control of everything else.
- [ ] Test it on the ground, and state clearly what it cannot see.

**Phase 1 is finished when** the car drives reliably in all directions, stops on command, on failure and before a wall, and runs without a computer connected.

<a id="phase-2"></a>

## Phase 2: Count wheel turns

- [ ] Check the encoder voltage **before** wiring: the Raspberry Pi 5 can be damaged by 5 V signals.
- [ ] Find out how many pulses one wheel turn gives.
- [ ] Read direction, speed and distance of each wheel, and compare all four.

## Phase 3: Hold a steady speed

- [ ] Control wheel speed with PID, for straighter lines and repeatable turns.
- [ ] Record the position during a drive and draw the path afterwards.
- [ ] Drive a square. How far the end is from the start shows the accuracy.

## Phase 4: React to surroundings

- [x] Get a single-point laser sensor and a 360° scanner.
- [ ] After an obstacle stop: back up, turn, measure again.
- [ ] Decide whether a swinging sensor mount and a motion sensor (IMU) are needed.
- [ ] Add further sensors one at a time, each tested alone.

## Phase 5: See with a camera

- [ ] Connect a Raspberry Pi camera and try image recognition with OpenCV.

## Phase 6: ROS 2

- [ ] Split motors, encoders, sensors and camera into separate modules that exchange messages.

## Phase 7: Self-driving

- [ ] Know the position, build a map, plan a path, avoid obstacles.
- [ ] Try it in a controlled space.

## 🔗 The circuit boards

[RoverSpine](https://github.com/AndyChen227/RoverSpine) develops the car's own electronics in parallel. Neither project has to wait for the other: the bought parts stay available as a fallback.

| RoverSpine stage | What it adds to the car | Helps with |
| :-: | --- | --- |
| 1 | Status lights | Phase 1, running without a computer |
| 2 | Proper connectors instead of ten loose wires, encoder inputs | Phase 2 |
| 3 | A safety circuit that works even if the Raspberry Pi freezes, pulse counting, battery monitor, emergency stop | Phases 1 and 2 |
| 4 | A 5 V supply instead of the USB power bank | |
| 5 | Its own motor driver that measures the current of each wheel | Phase 3 |
