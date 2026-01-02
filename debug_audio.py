import pyaudio

p = pyaudio.PyAudio()
print("Available Audio Devices:")
for i in range(p.get_device_count()):
    info = p.get_device_info_by_index(i)
    try:
        name = info['name'].encode('utf-8').decode('utf-8') # Handle potential encoding issues
    except:
        name = info['name']
    print(f"Index {i}: {name}, Input Channels: {info['maxInputChannels']}, Output Channels: {info['maxOutputChannels']}")
p.terminate()
