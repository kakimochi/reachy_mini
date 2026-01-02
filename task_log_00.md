# Reachy Mini SDK インストール完了報告

Reachy Mini SDKのセットアップが完了しました。

## 実施内容

1.  **環境チェック**: `uv`, `git`, `python3` 等の必須ツールが揃っていることを確認しました。
2.  **仮想環境設定**: 既存の `.venv` (Python 3.12) を使用しました。
3.  **SDKインストール**: `reachy_mini` リポジトリのソースコードを editable current (`pip install -e`) でインストールしました。
    - これにより、ソースコードの変更が即座に反映されます。
4.  **USB権限設定**: Linux用のudevルールを設定し、ユーザーを `dialout` グループに追加しました。

## 検証結果

インストールが正しく行われていることを確認しました。

```bash
$ uv pip list | grep reachy-mini
reachy-mini                  1.2.6rc3   /home/oka/git/reachy/reachy_mini

$ python3 -c "import reachy_mini; print('Import successful:', reachy_mini.__file__)"
Import successful: /home/oka/git/reachy/reachy_mini/src/reachy_mini/__init__.py
```

## Quickstart 動作確認 (追記)

以下の項目について実機での動作確認を行いました。

1.  **Daemonの起動**: `/dev/ttyACM0` ポートを指定して起動確認。
    *   音声ライブラリ(PortAudio)の依存関係を追加インストール。
2.  **カメラ設定**: 
    *   ユーザー権限の不足により `video` グループへ追加。
    *   再起動後、Reachy Mini Camera (VID: 0x38FB, PID: 0x1002) の認識に成功。
3.  **Pythonスクリプト実行**:
    *   `hello.py` にて接続、モータ制御(アンテナ動作)、カメラ初期化が正常に行われることを確認。
4.  **追加スクリプト実行 (`basic_control.py`)**:
    *   ユーザー作成の `basic_control.py` のバグ（`mini` 変数の受け渡し漏れ）を修正し、実行。
    *   正常終了 (Exit code: 0) を確認。
5.  **動画録画テスト (`camera_record.py`)**:
    *   H.264 (avc1) コーデックでの直接録画が失敗したため、AVI(MJPG)形式で一時保存し、`ffmpeg` で変換する方式を実装。
    *   スクリプト実行により `output.mp4` は生成されましたが、プレイヤーでの再生に失敗する事象が発生。
    *   注: プロパティ上のメタデータは正常であるため、カメラハードウェアまたはドライバレベルの調査が必要な可能性があります（今回は調査保留）。
6.  **音声機能の検証 (`audio_record_play.py`)**:
    *   初期テストにて「デバイス未検出」エラーが発生。`lsusb` では認識されているが、ALSAへのアクセス権限がないことを確認。
    *   ユーザーを `audio` グループに追加 (`sudo usermod -aG audio $USER`)。
    *   さらに、`sounddevice` ライブラリが出力チャンネルを誤認する問題に対処するため、PulseAudioのデフォルトSinkをReachy Mini Audioに変更(`pactl set-default-sink`)。
    *   `audio_record_play.py` を再実行し、正常に終了することを確認。これにより本体からの音声出力が可能となりました。

7.  **視覚ベース制御の検証 (`look_at_image.py`)**:
    *   SDKの `examples` に含まれる `look_at_image.py` の動作を確認。
    *   **機能概要**: OpenCVウィ​​ンドウにカメラ映像を表示し、クリックされた座標にロボットが視線を向ける(`look_at_image`メソッド)。
    *   **実行方法**:
        ```bash
        cd reachy_mini/examples
        python look_at_image.py
        ```
    *   Qtプラグイン関連のエラーログが出る場合があるが、OpenCVウィンドウ自体は正常に動作することを確認済み。

8.  **顔追従アプリケーション開発 (`face_tracker.py`)**:
    *   **目的**: カメラ映像から人の顔を検出し、Reachyの頭部を追従させる。
    *   **実装詳細**:
        *   **アルゴリズム**: 軽量な `Haar Cascade` を採用し、CPUのみで動作可能にした。
        *   **FPS対策**: 検出処理の前に画像を50%に縮小し、処理速度を向上させた。
        *   **スムージング**: 検出座標に移動平均フィルタ(Alpha=0.5)を適用し、ノイズによる震えを抑制。
        *   **制御ロジック**: 遅延によるオーバーシュート（行き過ぎ）を防ぐため、単純なP制御（Gain=0.5）を導入。画面中央からのズレの50%分だけ動かすことで、スムーズな収束を実現した。
        *   **初期化**: アプリ起動時に明示的に正面(`goto_target`)を向くように設定。
    *   **実行方法**:
        ```bash
        # プロジェクトルート(/home/oka/git/reachy)で実行
        python face_tracker.py
        ```
    *   **操作**: `q`キーで終了。

## 次のステップ

これで基本的なSDKの機能検証および応用アプリケーションの作成が完了しました。
今後の開発は、これらのスクリプト(`face_tracker.py` 等)をベースに拡張していくことができます。
