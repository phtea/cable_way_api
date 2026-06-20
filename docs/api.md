# API

## GET /status

Returns the latest cableway status calculated by the monitoring service.

### Response

```json
{
  "id": 42,
  "status": "running",
  "motion_score": 0.014381,
  "reason": "motion_detected",
  "checked_at": "2026-06-20T15:21:32.194518",
  "last_request_at": "2026-06-20T15:25:01.038812"
}
```

### Response Fields

| Field           | Type              | Description                              |
| --------------- | ----------------- | ---------------------------------------- |
| id              | integer           | Check identifier                         |
| status          | string            | Current cableway status                  |
| motion_score    | float             | Motion score inside configured ROI       |
| reason          | string            | Status explanation                       |
| checked_at      | string (ISO 8601) | Time when the status was calculated      |
| last_request_at | string (ISO 8601) | Time when the API response was generated |

### Status Values

| Value   | Description                     |
| ------- | ------------------------------- |
| running | Motion detected above threshold |
| stopped | Motion below threshold          |
| unknown | Failed to grab frames           |

### Error Responses

#### 503 Service Unavailable

Returned when no status has been calculated yet.

```json
{
  "detail": "No cableway checks available yet"
}
```

## GET /health

Returns the service health status.

This endpoint can be used for uptime monitoring, load balancer health checks, Docker health checks, and deployment verification.

### Response

```json
{
  "status": "ok",
  "database": "ok",
  "timestamp": "2026-06-20T13:23:03.518104"
}
```

### Response Fields

| Field     | Type              | Description                   |
| --------- | ----------------- | ----------------------------- |
| status    | string            | Overall service status        |
| database  | string            | Database connectivity status  |
| timestamp | string (ISO 8601) | Response generation timestamp |

### Status Values

| Field    | Value       | Description                 |
| -------- | ----------- | --------------------------- |
| status   | ok          | Service is healthy          |
| status   | error       | Service health check failed |
| database | ok          | Database is accessible      |
| database | unavailable | Database is unavailable     |

### Error Response Example

```json
{
  "status": "error",
  "database": "unavailable",
  "error": "unable to open database file",
  "timestamp": "2026-06-20T13:22:42.419263"
}
```

### Notes

* HTTP status code is always `200 OK`.
* Health status is determined by a successful database connection and execution of a simple query (`SELECT 1`).
* The endpoint does not perform cableway status analysis.
* The endpoint does not access the video stream.
