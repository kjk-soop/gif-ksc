"""13_brighten extra filter (per-item script, ls_packing 규약).

clock_me_out_bridge 마지막 프레임(.step/13_brighten 출력, 역재생后 경계 프레임 =
생성된 work_think/051 사본)을 참조 이미지 output/discord/ksc/00_resource/02_video/
work_think/frame/051.png 에 맞추는 채널별 게인을 계산해 전 프레임에 적용한다.
컷아웃은 work_think 아이템과 동일한 12_cutout 유효 설정(기본 크로마키 마진)으로
수행해 알파 기준(불투상 중심) mean color 비교를 맞춘다.

실행 (repo root에서):
  .venv/Scripts/python.exe output/discord/ksc/10_postprocess/.step/13_brighten/clock_me_out_bridge/color_match.py
필요 선행: 10_postprocess --debug가 .step/13_brighten/clock_me_out_bridge를 써둔 상태.
"""
import os
import sys

REPO_ROOT = os.path.abspath(
    os.path.join(os.path.dirname(os.path.abspath(__file__)), *[os.pardir] * 7)
)
sys.path.insert(0, REPO_ROOT)
os.environ.setdefault("PIPELINE_ROOT", "output/discord/ksc")

import numpy as np
from PIL import Image

from src.common.config import load_effective_config_at
from src.common.frames import frame_names
from src.steps.s12_cutout import cutout_frame
from src.steps.s13_brighten import apply_gain, brighten_frame, color_match_gain

BRIDGE_DIR = os.path.dirname(os.path.abspath(__file__))
REF_PNG = os.path.join(
    REPO_ROOT, "output", "discord", "ksc", "00_resource", "02_video", "work_think", "frame", "051.png"
)


def opaque_mean(rgba: np.ndarray, mask: np.ndarray) -> np.ndarray:
    sel = rgba[:, :, :3][mask]
    return sel.mean(axis=0)


def main() -> None:
    files = frame_names(BRIDGE_DIR)
    assert files, f"no stage-13 frames in {BRIDGE_DIR}"

    # ref는 work_think 세그먼트와 동일한 12_cutout/13_brighten 처리를 통과해야
    # 합쳐진 결과물에서 같은 '보정 후' 색을 기준으로 삼는다.
    ref_rgba = cutout_frame(
        np.array(Image.open(REF_PNG).convert("RGB")),
        load_effective_config_at("10_postprocess", "12_cutout", "work_think"),
    )
    ref_rgba = brighten_frame(
        ref_rgba, load_effective_config_at("10_postprocess", "13_brighten", "work_think")["brighten_factor"]
    )

    last_name = files[-1]
    last = np.array(Image.open(os.path.join(BRIDGE_DIR, last_name)).convert("RGBA"))
    before = opaque_mean(last, last[:, :, 3] > 0)
    gain = color_match_gain(last, ref_rgba)
    print(f"color_match: gain {np.round(gain, 4).tolist()}", flush=True)
    print(f"color_match: before(generated boundary) {np.round(before, 2).tolist()}", flush=True)

    for name in files:
        arr = np.array(Image.open(os.path.join(BRIDGE_DIR, name)).convert("RGBA"))
        Image.fromarray(apply_gain(arr, gain), "RGBA").save(os.path.join(BRIDGE_DIR, name))

    after = np.array(Image.open(os.path.join(BRIDGE_DIR, last_name)).convert("RGBA"))
    both_shape = (last.shape[1], last.shape[0])
    ref_sized = np.array(Image.fromarray(ref_rgba, "RGBA").resize(both_shape, Image.NEAREST))
    both = (last[:, :, 3] > 0) & (ref_sized[:, :, 3] > 0)
    after_mean = opaque_mean(last, both)
    ref_mean = opaque_mean(ref_sized, both)
    print(f"color_match: after {np.round(after_mean, 2).tolist()} ref {np.round(ref_mean, 2).tolist()}", flush=True)
    drift = np.abs(apply_gain(last, gain)[:, :, :3][both].mean(axis=0) - ref_mean)
    print(f"color_match: residual drift per channel (both-opaque region) {np.round(drift, 2).tolist()}", flush=True)
    assert np.all(drift < 8.0), f"color match residual too large: {drift.tolist()}"
    print("color_match: ok", flush=True)


if __name__ == "__main__":
    main()
