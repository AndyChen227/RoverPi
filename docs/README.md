<!-- docs/: how the car works, status, plans and sensor notes -->

<p align="right"><a href="README.zh.md"><img src="assets/lang-en.svg" alt="English · 切换到中文" height="34"></a></p>

<sub>[🏠 Home](../README.md) › 🧭 Docs</sub>

# 🧭 How it works

RoverPi does the same three things over and over, several times a second.

```mermaid
flowchart LR
    S["👂 <b>Sense</b><br/>What does the driver want?<br/>What is around me?"] --> T["🧠 <b>Decide</b><br/>Forward, back, spin or stop?"] --> A["🛞 <b>Act</b><br/>Turn the wheels"] --> S
```

| Step | What does it | Today |
| --- | --- | --- |
| 👂&nbsp;**Sense** | PS5 controller over Bluetooth, laser sensors over USB | The controller works. The sensors are being tested and do not influence driving yet |
| 🧠&nbsp;**Decide** | A Python program on the Raspberry Pi | Picks one of five commands: forward, backward, spin left, spin right, stop |
| 🛞&nbsp;**Act** | Motor driver and four motors | Runs at 30% speed |

## 🛞 How it turns

<img src="assets/steering.en.svg" alt="Forward: both sides forward. Backward: both sides backward. Spin left: left side backward, right side forward. Spin right: the opposite. Stop: both sides off" width="100%">

The wheels do not steer. Like a tank, the car turns by driving its left and right wheels in opposite directions.

## 🛑 What if something fails?

If the controller disconnects, the program stops the motors. If the Raspberry Pi itself froze, though, the motors would keep their last command. That is why there is a main switch today, and why [RoverSpine](https://github.com/AndyChen227/RoverSpine) plans a safety circuit that works without the Pi.

## 👁️ The two laser sensors

Both send out invisible laser light and work out the distance from the light that comes back.

<img src="assets/sensors-view.en.svg" alt="From above: the front sensor sees a wall but misses a chair leg to the side; the scanner sees all around but misses a cable on the floor" width="100%">

| | Front sensor (STP-23L) | Scanner (RPLIDAR C1) |
| --- | --- | --- |
| Like a… | laser tape measure | lighthouse, turning 10 times a second |
| Sees | one point straight ahead | a flat circle all around, at its own height |
| Misses | anything slightly to the side | anything lower or higher than its plane |

## 📚 What is in this folder

| | Page | Read it when you want to know |
| :-: | --- | --- |
| 🚦 | [Current status](status.md) | what really works, and how it was tested |
| 🗺️ | [Roadmap](roadmap.md) | what comes next, in which order |
| 📅 | [Journal](journal/README.md) | what happened on each working day |
| 🐛 | [Pitfalls](journal/pitfalls/README.md) | what went wrong, and what I learned |
| 📷 | [Photos](photos/README.md) | what the car looked like along the way |
| 🛠️ | [Setup](setup.md) | how to connect the controller and the scanner |
| 📖 | [Glossary](glossary.md) | what a word means |
| 🎨 | [Illustrations](assets/README.md) | how the drawings on these pages are made |

**For engineers:** the detailed sensor notes in `sensors/`.

| | Page | Contents |
| :-: | --- | --- |
| 🔓 | [STP-23L data format](sensors/stp23l-protocol.md) | Every byte of the sensor's messages, worked out from raw data |
| 🧪 | [STP-23L test plan](sensors/stp23l-test-plan.md) | How to find out when the sensor fails, and what has been tested |
| 📡 | [RPLIDAR C1 notes](sensors/rplidar-c1.md) | Confirmed facts and the next eight steps |
