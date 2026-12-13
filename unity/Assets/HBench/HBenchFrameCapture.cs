using System;
using System.IO;
using UnityEngine;

namespace HBench
{
    public sealed class HBenchFrameCapture : MonoBehaviour
    {
        public int fps = 30;
        public int width = 1280, height = 720;
        public string OutputDirectory { get; private set; }
        Camera cameraToCapture;
        Texture2D texture;
        float nextTime;
        int frame;
        public void Configure(bool enabledCapture, string directory, Camera camera)
        {
            OutputDirectory = null; nextTime = 0; frame = 0;
            if (!enabledCapture) return;
            if (camera == null) throw new Exception("Video requested: bind a captureCamera and enable graphics");
            if (fps <= 0 || width <= 0 || height <= 0) throw new Exception("Invalid capture configuration");
            if (string.IsNullOrEmpty(directory)) throw new Exception("Video requested without video_path");
            cameraToCapture = camera;
            OutputDirectory = Path.GetFullPath(directory);
            Directory.CreateDirectory(OutputDirectory);
        }
        public void Capture(float time)
        {
            if (OutputDirectory == null || time + 1e-6f < nextTime) return;
            // Explicit Camera.Render works during a synchronous Physics.Simulate loop.
            // For URP/HDRP replace this hook with the pipeline's render-request API.
            var rt = RenderTexture.GetTemporary(width, height, 24);
            var oldTarget = cameraToCapture.targetTexture;
            var oldActive = RenderTexture.active;
            // Reuse CPU texture: Destroy is deferred, so allocating one per frame
            // inside a whole-trial loop would retain hundreds of textures.
            if (texture == null || texture.width != width || texture.height != height)
            {
                if (texture != null) Destroy(texture);
                texture = new Texture2D(width, height, TextureFormat.RGB24, false);
            }
            try
            {
                cameraToCapture.targetTexture = rt;
                cameraToCapture.Render();
                RenderTexture.active = rt;
                texture.ReadPixels(new Rect(0, 0, width, height), 0, 0);
                texture.Apply();
                byte[] png = texture.EncodeToPNG();
                // Duplicate the current rendered pose when capture FPS exceeds tick rate.
                while (time + 1e-6f >= nextTime)
                {
                    File.WriteAllBytes(Path.Combine(OutputDirectory, "frame_" + frame.ToString("D6") + ".png"), png);
                    frame++; nextTime = (float)frame / fps;
                }
            }
            finally
            {
                cameraToCapture.targetTexture = oldTarget;
                RenderTexture.active = oldActive;
                RenderTexture.ReleaseTemporary(rt);
            }
        }
        void OnDestroy() { if (texture != null) Destroy(texture); }
    }
}
