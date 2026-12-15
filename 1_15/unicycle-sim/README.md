# unicycle-sim

A tiny HTTP service that simulates a 2D unicycle robot. You give it a linear velocity `v` and an angular velocity `w`, and it returns the robot's path (x, y, theta) over time as JSON. It is written in pure Python with no dependencies and runs on `python:3.12-alpine`.

## Run

```
docker run -p 8000:8000 johannesferm/unicycle-sim
```

Then open http://localhost:8000.

## Endpoints

| Path | Description |
|------|-------------|
| `/` | Info page with example links |
| `/health` | Returns `{"status": "ok"}` |
| `/simulate?v=1&w=0.5&dt=0.1&steps=20` | Simulates `steps` time steps of length `dt` seconds |

Example:

```
curl "http://localhost:8000/simulate?v=1&w=0.5&dt=0.1&steps=5"
```

## Configuration

To change the port the app listens on inside the container, set the `PORT` environment variable:

```
docker run -e PORT=9000 -p 9000:9000 johannesferm/unicycle-sim
```

## Build it yourself

```
docker build -t unicycle-sim .
```
