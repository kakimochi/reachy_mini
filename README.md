# Reachy Mini Development Environment

このディレクトリには、Reachy Mini SDKの開発環境と検証用スクリプトが含まれています。

## 前提条件

全ての手順は、以下の仮想環境を有効化した状態で実行してください。

```bash
source .venv/bin/activate
```

## 1. Daemonの起動 (必須)

Reachy Miniを制御するには、バックグラウンドでデーモンプロセスが動作している必要があります。

```bash
# ポートを指定して起動 (/dev/ttyACM0 は環境によって変わる場合があります)
reachy-mini-daemon --serialport /dev/ttyACM0
```

正常に起動すると、コンソールに `Daemon started successfully` と表示され、HTTPサーバー (`http://0.0.0.0:8000`) が待機状態になります。

## 2. 動作確認スクリプト

以下のスクリプトを実行して、各機能を確認できます。

### 基本動作 (Motor)
*   **`hello.py`**: アンテナを動かす単純なテスト。
*   **`basic_control.py`**: 複数のポーズ遷移を行う制御テスト。

```bash
python hello.py
python basic_control.py
```

### カメラ (Camera)
*   **`camera_record.py`**: カメラ映像を5秒間録画し、`output.mp4` として保存します。
    *   AVI(MJPG)形式で録画後、ffmpegでMP4(H.264)に変換するため、高い再生互換性があります。

```bash
python camera_record.py
```

### 音声 (Audio)
*   **`audio_record_play.py`**: マイク入力の録音と、スピーカーからの再生を行います。

```bash
python audio_record_play.py
```

## トラブルシューティング

### カメラ・マイクが認識されない
Linuxの権限グループ設定が必要です。以下のコマンド実行後、再ログインしてください。
```bash
sudo usermod -aG video,audio $USER
```

### 音が出ない (Reachy Mini Audio)
SDKが音声デバイスを出力用として認識しない場合があります。その場合、OSのデフォルト出力を強制的にReachy Miniに変更してください。

```bash
# 出力デバイス(Sink)を確認
pactl list short sinks

# デフォルトSinkを設定 (例)
pactl set-default-sink alsa_output.usb-Pollen_Robotics_Reachy_Mini_Audio_...
```
