import sounddevice as sd

print(f"PortAudio version: {sd.get_portaudio_version()}")
print("Available Audio Devices:")
print(sd.query_devices())

print("\nDetailed Info:")
for i, dev in enumerate(sd.query_devices()):
    print(f"Index {i}: {dev['name']}, In: {dev['max_input_channels']}, Out: {dev['max_output_channels']}")
