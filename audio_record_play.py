from reachy_mini import ReachyMini
from scipy.signal import resample
import time

with ReachyMini(media_backend="default") as mini:
    # initialize
    print("Initializing Reachy Mini...")
    mini.media.start_recording()
    mini.media.start_playing()

    # record 
    print("Recording...")
    samples = mini.media.get_audio_sample()

    # play
    print("Playing...")
    mini.media.push_audio_sample(samples)
    time.sleep(len(samples) / mini.media.get_output_audio_samplerate())

    # release
    print("Finished.")
    mini.media.stop_recording()
    mini.media.stop_playing()

