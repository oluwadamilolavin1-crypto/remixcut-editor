import json
from scenedetect import ContentDetector, SceneManager, open_video


def analyze_cuts(video_path: str, threshold: float = 27.0) -> dict:
  video = open_video(video_path)
  manager = SceneManager()
  manager.add_detector(ContentDetector(threshold=threshold))
  manager.detect_scenes(video, show_progress=False)
  scene_list = manager.get_scene_list()

  clips = []
  for idx, (start_tc, end_tc) in enumerate(scene_list, start=1):
    clips.append({
        "id": f"clip-{idx}",
        "startSec": round(start_tc.get_seconds(), 3),
        "endSec": round(end_tc.get_seconds(), 3),
        "type": "scene_cut",
        "motionLevel": "unknown",
        "mediaType": "video",
        "textOverlays": [],
    })

  return {"clips": clips}


if __name__ == "__main__":
  result = analyze_cuts("sample.mp4")
  print(json.dumps(result, indent=2))
