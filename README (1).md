# Traffic Devices — Polymorphism Example

A small Python example demonstrating **polymorphism** through method overriding and dynamic dispatch.

## Overview

This project defines a base class, `TrafficDevice`, and four subclasses that each override its `activate()` method:

- `TrafficLight`
- `SpeedCamera`
- `PedestrianSignal`
- `EmergencySiren`

All four device types are stored together in a single list and activated through a single loop, even though each one prints a different message. This works because Python resolves which `activate()` method to call at runtime, based on the actual class of each object — not the type of the list itself.

## Files

| File | Description |
|------|--------------|
| `traffic_devices.py` | Contains the `TrafficDevice` base class, its subclasses, and the demo loop |

## Requirements

- Python 3.6+
- No external dependencies

## Usage

Run the script directly:

```bash
python traffic_devices.py
```

### Expected Output

```
The traffic light is activated
The speed camera is activated
The pedestrian signal is activated
Emergency siren is activated
```

## How It Works

1. `TrafficDevice` defines a generic `activate()` method as a common interface.
2. Each subclass **overrides** `activate()` with its own specific behavior.
3. All device instances are added to one list, `traffic_devices`, regardless of their specific subclass.
4. The `for` loop calls `.activate()` on each object — Python automatically dispatches to the correct overridden method for each object's actual class.

This pattern makes the code **extensible**: new device types can be added later (e.g. `RailroadCrossing`) without changing the loop that activates them.

## Possible Extensions

- Convert `TrafficDevice` into an abstract base class (using Python's `abc` module) to enforce that every subclass must implement `activate()`.
- Add additional shared behavior or attributes (e.g. `device_id`, `location`, `status`) to the base class.
- Add a `deactivate()` method following the same polymorphic pattern.

## License

This example is provided for educational purposes and may be used or modified freely.
