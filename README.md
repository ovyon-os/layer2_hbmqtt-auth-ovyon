# HBMQTT auth plugin for OVYON OS

This is a plugin for the [HBMQTT MQTT broker](https://github.com/beerfactory/hbmqtt) to allow authentication against the OVYON OS auth system.

```python
# Example broker configuration
# hass = OVYON OS instance
{
    'listeners': {
        'default': {
            'max-connections': 50000,
            'bind': '0.0.0.0:1883',
            'type': 'tcp',
        },
        'ws-1': {
            'bind': '0.0.0.0:8080',
            'type': 'ws',
        },
    },
    'topic-check': {},
    'auth': {
        'ovyon': hass,
        'plugins': ['auth_ovyon']
    },
}
```
