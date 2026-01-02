from reachy_mini import ReachyMini
import cv2
import time
import numpy as np

def main():
    # 一時ファイル(AVI/MJPG)設定
    temp_filename = 'temp_record.avi'
    output_filename = 'output.mp4'
    fps = 30.0
    duration = 5.0  # 秒 (確実に再生できるよう長めに)
    
    print("Initializing Reachy Mini...")
    with ReachyMini(media_backend="default") as mini:
        print("Camera initialized.")
        
        # 最初のフレームを取得してサイズを決定
        # カメラのウォームアップのために数フレーム捨てる
        for _ in range(10):
            mini.media.get_frame()
            time.sleep(0.01)

        frame = mini.media.get_frame()
        if frame is None:
            print("Error: Could not get frame.")
            return

        height, width, layers = frame.shape
        size = (width, height)
        print(f"Frame size: {size}")
        
        # VideoWriter設定 (AVI形式/MJPGは信頼性が高い)
        fourcc = cv2.VideoWriter_fourcc(*'MJPG')
        out = cv2.VideoWriter(temp_filename, fourcc, fps, size)
        
        print(f"Recording for {duration} seconds to temp file...")
        start_time = time.time()
        frame_count = 0
        
        while (time.time() - start_time) < duration:
            frame = mini.media.get_frame()
            if frame is not None:
                # BGR形式（OpenCV標準）であることを確認
                # Reachy Mini SDKのget_frame()がRGBかBGRか要確認だが、
                # 通常OpenCVベースならBGR。
                out.write(frame)
                frame_count += 1
                
                # FPS調整: 単純なsleepだとズレるが、今回は簡易実装
                time.sleep(1.0/fps * 0.8) 
            else:
                print("Warning: Empty frame received.")
        
    out.release()
    print(f"Recording finished. Saved to {temp_filename}")
    print(f"Total frames: {frame_count}")
    print(f"Average FPS: {frame_count / duration:.2f}")
    
    # ffmpegを使用してMP4へ変換 (H.264+AAC)
    import subprocess
    print("Converting to MP4...")
    try:
        # -r 30: フレームレートを強制
        cmd = [
            'ffmpeg', '-y', 
            '-r', str(int(fps)), 
            '-i', temp_filename,
            '-c:v', 'libx264', '-pix_fmt', 'yuv420p',
            '-an',
            output_filename
        ]
        subprocess.run(cmd, check=True)
        print(f"Conversion successful. Saved to {output_filename}")
        
        # 一時ファイル削除
        import os
        if os.path.exists(temp_filename):
            os.remove(temp_filename)
    except Exception as e:
        print(f"Conversion failed: {e}")
        print(f"Original recording kept at {temp_filename}")

if __name__ == "__main__":
    main()
