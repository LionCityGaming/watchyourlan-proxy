# WatchYourLAN Proxy

Stats aggregation proxy for WatchYourLAN to provide Homepage-compatible API endpoints.

## Usage
```yaml
services:
  watchyourlan-proxy:
    image: ghcr.io/yourusername/watchyourlan-proxy:latest
    container_name: watchyourlan-proxy
    environment:
      - WYL_URL=http://192.168.1.88:8840
    ports:
      - "8841:5000"
    restart: unless-stopped
```

## Endpoints

- `GET /stats` - Returns aggregated device statistics
- `GET /health` - Health check endpoint

## Example Response
```json
{
  "online": 25,
  "known": 8,
  "unknown": 28,
  "total": 36,
  "offline": 11
}
```