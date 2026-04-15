import subprocess
from pathlib import Path

class PiperTTS:
    def __init__(self, piper_exe_path: str, model_path: str):
        self.piper_exe = Path(piper_exe_path)
        self.model = Path(model_path)
        
        if not self.piper_exe.exists():
            raise FileNotFoundError(f"Piper exe not found: {self.piper_exe}")
        if not self.model.exists():
            raise FileNotFoundError(f"Model not found: {self.model}")

    def speak(self, text: str, output_wav: str = "output.wav") -> str:
        """Generate speech and save to WAV file"""
        if not text.strip():
            raise ValueError("Text cannot be empty")

        cmd = [
            str(self.piper_exe),
            "--model", str(self.model),
            "--output_file", output_wav
        ]

        try:
            result = subprocess.run(
                cmd,
                input=text.encode("utf-8"),   # Send text via stdin
                capture_output=True,
                text=False,
                check=True,
                timeout=30                    # Safety timeout
            )
            
            output_path = Path(output_wav)
            if output_path.exists() and output_path.stat().st_size > 1000:  # >1KB means real audio
                print(f"✅ Success! Audio saved to: {output_wav}")
                return str(output_path)
            else:
                raise RuntimeError("Piper generated empty audio file")
                
        except subprocess.CalledProcessError as e:
            print("❌ Piper error:", e.stderr.decode())
            raise
        except Exception as e:
            print("Error:", e)
            raise

if __name__ == "__main__":
    tts = PiperTTS(
        piper_exe_path=r"D:\Workspace\piper\piper.exe",
        model_path=r"D:\Workspace\piper\en_US-lessac-medium.onnx"
    )
    
    tts.speak("Hello! This is Piper wrapped nicely in Python. It works great on 8GB RAM.", 
              output_wav="hello_test.wav")