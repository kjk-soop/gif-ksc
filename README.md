# gif-ksc

## 팩킹 결과물 읽는 법

### 색상 방식
| 방식 | 설명 |
|---|---|
| **ic**<br>(indexed color) | 용량 작음, 화질 낮음. 팔레트 색상으로 줄인 방식임. 같은 크기에서 tc의 약 1/3 용량 |
| **tc**<br>(true color) | 용량 큼, 화질 높음. 양자화 전 원본 색상을 그대로 쓰는 방식 |

### 파일 종류
| 파일 | 용도 |
|---|---|
| `128_ic.webp` | 이모지용 |
| `240_ic.png` | 디스코드 스티커용 (APNG). (512 KB 제한) |
| `320_ic.webp` | 원본 사이즈 ic |
| `320_tc.webp` | 원본 사이즈 tc |

### 파일명
```
{이름}_{프레임 범위}_{프레임 수}_{재생속도}_{이미지 크기}_{색상 방식}.webp
예) apologize_007-097_54_0.087_320_ic.webp
```
| 항목 | 예 | 뜻 |
|---|---|---|
| 이름 | `apologize` | 포즈 이름 |
| 프레임 범위 | `007-097` | 원본 클립에서 잘라 쓴 프레임 번호 구간 |
| 프레임 수 | `54` | 파일에 실제로 들어간 프레임 수 (ic와 tc는 서로 다를 수 있음) |
| 재생속도 | `0.087` | 프레임 하나가 보이는 시간(초) |
| 이미지 크기 | `320` | 이미지 크기(px) |
| 색상 방식 | `ic` / `tc` | 위 표 참고 |

폴더의 `_config.json`은 그 포즈를 팩킹할 때 확정된 설정값

## discord/ham

[pack 폴더 zip 다운로드](https://download-directory.github.io/?url=https%3A%2F%2Fgithub.com%2Fkjk-soop%2Fgif-ksc%2Ftree%2Fmaster%2Fdiscord%2Fham%2Fpack)

|   |   |   |
|---|---|---|
| <a href="discord/ham/pack/boo"><img src="discord/ham/pack/boo/boo_058-097_40_0.052_320_ic.webp" width="160" alt="boo"></a> | <a href="discord/ham/pack/button"><img src="discord/ham/pack/button/button_001-097_60_0.071_320_ic.webp" width="160" alt="button"></a> | <a href="discord/ham/pack/button_nuke"><img src="discord/ham/pack/button_nuke/button_nuke_320_tc.webp" width="160" alt="button_nuke"></a> |
| <a href="discord/ham/pack/clap"><img src="discord/ham/pack/clap/clap_010-067_58_0.052_320_ic.webp" width="160" alt="clap"></a> | <a href="discord/ham/pack/cry"><img src="discord/ham/pack/cry/cry_010-077_52_0.067_320_ic.webp" width="160" alt="cry"></a> | <a href="discord/ham/pack/despair"><img src="discord/ham/pack/despair/despair_039-077_39_0.052_320_ic.webp" width="160" alt="despair"></a> |
| <a href="discord/ham/pack/laugh"><img src="discord/ham/pack/laugh/laugh_016-076_54_0.058_320_ic.webp" width="160" alt="laugh"></a> | <a href="discord/ham/pack/movie"><img src="discord/ham/pack/movie/movie_063-097_35_0.052_320_ic.webp" width="160" alt="movie"></a> | <a href="discord/ham/pack/nuke_mushroom"><img src="discord/ham/pack/nuke_mushroom/nuke_mushroom_001-121_50_0.100_320_ic.webp" width="160" alt="nuke_mushroom"></a> |
| <a href="discord/ham/pack/search"><img src="discord/ham/pack/search/search_005-095_56_0.084_320_ic.webp" width="160" alt="search"></a> | <a href="discord/ham/pack/think"><img src="discord/ham/pack/think/think_044-097_54_0.052_320_ic.webp" width="160" alt="think"></a> | <a href="discord/ham/pack/wave"><img src="discord/ham/pack/wave/wave_011-081_60_0.061_320_ic.webp" width="160" alt="wave"></a> |

## discord/ksc

[pack 폴더 zip 다운로드](https://download-directory.github.io/?url=https%3A%2F%2Fgithub.com%2Fkjk-soop%2Fgif-ksc%2Ftree%2Fmaster%2Fdiscord%2Fksc%2Fpack)

|   |   |   |
|---|---|---|
| <a href="discord/ksc/pack/apologize"><img src="discord/ksc/pack/apologize/apologize_007-097_54_0.087_320_ic.webp" width="160" alt="apologize"></a> | <a href="discord/ksc/pack/awkward"><img src="discord/ksc/pack/awkward/awkward_38-97_40_0.077_320_ic.webp" width="160" alt="awkward"></a> | <a href="discord/ksc/pack/bed_goodnight"><img src="discord/ksc/pack/bed_goodnight/bed_goodnight_023-097_40_0.097_320_ic.webp" width="160" alt="bed_goodnight"></a> |
| <a href="discord/ksc/pack/bed_jump"><img src="discord/ksc/pack/bed_jump/bed_jump_014-097_40_0.108_320_ic.webp" width="160" alt="bed_jump"></a> | <a href="discord/ksc/pack/bed_launch"><img src="discord/ksc/pack/bed_launch/bed_launch_001-097_40_0.125_320_ic.webp" width="160" alt="bed_launch"></a> | <a href="discord/ksc/pack/chase"><img src="discord/ksc/pack/chase/chase_025-094_48_0.075_320_ic.webp" width="160" alt="chase"></a> |
| <a href="discord/ksc/pack/clap_thumbsup"><img src="discord/ksc/pack/clap_thumbsup/clap_thumbsup_09-97_40_0.115_320_ic.webp" width="160" alt="clap_thumbsup"></a> | <a href="discord/ksc/pack/clap_wtp"><img src="discord/ksc/pack/clap_wtp/clap_wtp_09-73_40_0.084_320_ic.webp" width="160" alt="clap_wtp"></a> | <a href="discord/ksc/pack/clock_me_out_combine"><img src="discord/ksc/pack/clock_me_out_combine/clock_me_out_combine_001-239_239_0.047_320_ic.webp" width="160" alt="clock_me_out_combine"></a> |
| <a href="discord/ksc/pack/club_dance"><img src="discord/ksc/pack/club_dance/club_dance_015-145_260_0.041_279_tc.webp" width="160" alt="club_dance"></a> | <a href="discord/ksc/pack/coffee"><img src="discord/ksc/pack/coffee/coffee_23-97_40_0.097_320_ic.webp" width="160" alt="coffee"></a> | <a href="discord/ksc/pack/crazy_glasses"><img src="discord/ksc/pack/crazy_glasses/crazy_glasses_028-097_34_0.106_320_ic.webp" width="160" alt="crazy_glasses"></a> |
| <a href="discord/ksc/pack/gimme_mallet"><img src="discord/ksc/pack/gimme_mallet/gimme_mallet_016-055_40_0.052_320_ic.webp" width="160" alt="gimme_mallet"></a> | <a href="discord/ksc/pack/gimme_money"><img src="discord/ksc/pack/gimme_money/gimme_money_019-066_40_0.062_320_ic.webp" width="160" alt="gimme_money"></a> | <a href="discord/ksc/pack/handstand_bow"><img src="discord/ksc/pack/handstand_bow/handstand_bow_009-097_60_0.076_320_ic.webp" width="160" alt="handstand_bow"></a> |
| <a href="discord/ksc/pack/hospital_cold"><img src="discord/ksc/pack/hospital_cold/hospital_cold_024-193_170_0.035_320_ic.webp" width="160" alt="hospital_cold"></a> | <a href="discord/ksc/pack/hospital_cry"><img src="discord/ksc/pack/hospital_cry/hospital_cry_105-193_40_0.115_320_ic.webp" width="160" alt="hospital_cry"></a> | <a href="discord/ksc/pack/kick_out"><img src="discord/ksc/pack/kick_out/kick_out_014-097_44_0.098_320_ic.webp" width="160" alt="kick_out"></a> |
| <a href="discord/ksc/pack/robber"><img src="discord/ksc/pack/robber/robber_08-97_40_0.116_320_ic.webp" width="160" alt="robber"></a> | <a href="discord/ksc/pack/work_sigh"><img src="discord/ksc/pack/work_sigh/work_sigh_012-097_40_0.111_320_ic.webp" width="160" alt="work_sigh"></a> | <a href="discord/ksc/pack/work_think"><img src="discord/ksc/pack/work_think/work_think_051-097_45_0.054_320_ic.webp" width="160" alt="work_think"></a> |
| <a href="discord/ksc/pack/yawn"><img src="discord/ksc/pack/yawn/yawn_18-82_40_0.084_320_ic.webp" width="160" alt="yawn"></a> |   |   |

## discord/letter

[pack 폴더 zip 다운로드](https://download-directory.github.io/?url=https%3A%2F%2Fgithub.com%2Fkjk-soop%2Fgif-ksc%2Ftree%2Fmaster%2Fdiscord%2Fletter%2Fpack)

|   |   |   |
|---|---|---|
| <a href="discord/letter/pack/ex"><img src="discord/letter/pack/ex/ex_045-097_53_0.052_320_ic.webp" width="160" alt="ex"></a> | <a href="discord/letter/pack/ksc"><img src="discord/letter/pack/ksc/ksc_047-097_51_0.052_320_ic.webp" width="160" alt="ksc"></a> | <a href="discord/letter/pack/kscex"><img src="discord/letter/pack/kscex/kscex_045-097_53_0.052_320_ic.webp" width="160" alt="kscex"></a> |

## hd_size/ksc

[pack 폴더 zip 다운로드](https://download-directory.github.io/?url=https%3A%2F%2Fgithub.com%2Fkjk-soop%2Fgif-ksc%2Ftree%2Fmaster%2Fhd_size%2Fksc%2Fpack)

|   |   |   |
|---|---|---|
| <a href="hd_size/ksc/pack/background"><img src="hd_size/ksc/pack/background/background_111-241_260_0.104_640x360.webp" width="160" alt="background"></a> | <a href="hd_size/ksc/pack/gaming_room"><img src="hd_size/ksc/pack/gaming_room/gaming_room_028-121_94_0.042_hold10_640x360.webp" width="160" alt="gaming_room"></a> | <a href="hd_size/ksc/pack/op_stylemorph_zoom"><img src="hd_size/ksc/pack/op_stylemorph_zoom/op_stylemorph_zoom_009-241_233_0.042_640x360.webp" width="160" alt="op_stylemorph_zoom"></a> |

## weflab/base

[pack 폴더 zip 다운로드](https://download-directory.github.io/?url=https%3A%2F%2Fgithub.com%2Fkjk-soop%2Fgif-ksc%2Ftree%2Fmaster%2Fweflab%2Fbase%2Fpack)

|   |   |   |
|---|---|---|
| <a href="weflab/base/pack/angry"><img src="weflab/base/pack/angry/angry_043-097_55_0.059_320_ic.webp" width="160" alt="angry"></a> | <a href="weflab/base/pack/happy"><img src="weflab/base/pack/happy/happy_006-095_90_0.056_320_ic.webp" width="160" alt="happy"></a> | <a href="weflab/base/pack/sad"><img src="weflab/base/pack/sad/sad_023-097_75_0.059_320_ic.webp" width="160" alt="sad"></a> |
| <a href="weflab/base/pack/stay"><img src="weflab/base/pack/stay/stay_031-097_67_0.059_320_ic.webp" width="160" alt="stay"></a> | <a href="weflab/base/pack/walk_2legs"><img src="weflab/base/pack/walk_2legs/walk_2legs_015-095_81_0.060_320_ic.webp" width="160" alt="walk_2legs"></a> | <a href="weflab/base/pack/walk_4legs"><img src="weflab/base/pack/walk_4legs/walk_4legs_050-095_46_0.060_320_ic.webp" width="160" alt="walk_4legs"></a> |

## weflab/blue_ninja

[pack 폴더 zip 다운로드](https://download-directory.github.io/?url=https%3A%2F%2Fgithub.com%2Fkjk-soop%2Fgif-ksc%2Ftree%2Fmaster%2Fweflab%2Fblue_ninja%2Fpack)

|   |   |   |
|---|---|---|
| <a href="weflab/blue_ninja/pack/angry"><img src="weflab/blue_ninja/pack/angry/angry_039-097_59_0.059_320_ic.webp" width="160" alt="angry"></a> | <a href="weflab/blue_ninja/pack/cry"><img src="weflab/blue_ninja/pack/cry/cry_012-097_60_0.083_320_ic.webp" width="160" alt="cry"></a> | <a href="weflab/blue_ninja/pack/happy"><img src="weflab/blue_ninja/pack/happy/happy_046-097_52_0.059_320_ic.webp" width="160" alt="happy"></a> |
| <a href="weflab/blue_ninja/pack/stay"><img src="weflab/blue_ninja/pack/stay/stay_051-097_47_0.059_320_ic.webp" width="160" alt="stay"></a> | <a href="weflab/blue_ninja/pack/walk_2legs"><img src="weflab/blue_ninja/pack/walk_2legs/walk_2legs_039-097_59_0.059_320_ic.webp" width="160" alt="walk_2legs"></a> |   |

## weflab/gray_pirate

[pack 폴더 zip 다운로드](https://download-directory.github.io/?url=https%3A%2F%2Fgithub.com%2Fkjk-soop%2Fgif-ksc%2Ftree%2Fmaster%2Fweflab%2Fgray_pirate%2Fpack)

|   |   |   |
|---|---|---|
| <a href="weflab/gray_pirate/pack/angry"><img src="weflab/gray_pirate/pack/angry/angry_019-046_28_0.059_320_ic.webp" width="160" alt="angry"></a> | <a href="weflab/gray_pirate/pack/cry"><img src="weflab/gray_pirate/pack/cry/cry_025-097_73_0.059_320_ic.webp" width="160" alt="cry"></a> | <a href="weflab/gray_pirate/pack/happy"><img src="weflab/gray_pirate/pack/happy/happy_007-097_91_0.055_320_ic.webp" width="160" alt="happy"></a> |
| <a href="weflab/gray_pirate/pack/stay"><img src="weflab/gray_pirate/pack/stay/stay_020-097_78_0.059_320_ic.webp" width="160" alt="stay"></a> | <a href="weflab/gray_pirate/pack/walk_2legs"><img src="weflab/gray_pirate/pack/walk_2legs/walk_2legs_022-097_76_0.059_320_ic.webp" width="160" alt="walk_2legs"></a> |   |

## weflab/lightblue_student

[pack 폴더 zip 다운로드](https://download-directory.github.io/?url=https%3A%2F%2Fgithub.com%2Fkjk-soop%2Fgif-ksc%2Ftree%2Fmaster%2Fweflab%2Flightblue_student%2Fpack)

|   |   |   |
|---|---|---|
| <a href="weflab/lightblue_student/pack/angry"><img src="weflab/lightblue_student/pack/angry/angry_swing_060-097_38_0.059_320_ic.webp" width="160" alt="angry"></a> | <a href="weflab/lightblue_student/pack/cry"><img src="weflab/lightblue_student/pack/cry/cry_071-097_27_0.059_320_ic.webp" width="160" alt="cry"></a> | <a href="weflab/lightblue_student/pack/happy"><img src="weflab/lightblue_student/pack/happy/happy_040-097_58_0.059_320_ic.webp" width="160" alt="happy"></a> |
| <a href="weflab/lightblue_student/pack/stay"><img src="weflab/lightblue_student/pack/stay/stay_051-097_47_0.059_320_ic.webp" width="160" alt="stay"></a> | <a href="weflab/lightblue_student/pack/walk_2legs"><img src="weflab/lightblue_student/pack/walk_2legs/walk_2legs_032-097_66_0.059_320_ic.webp" width="160" alt="walk_2legs"></a> |   |

## weflab/red_crab

[pack 폴더 zip 다운로드](https://download-directory.github.io/?url=https%3A%2F%2Fgithub.com%2Fkjk-soop%2Fgif-ksc%2Ftree%2Fmaster%2Fweflab%2Fred_crab%2Fpack)

|   |   |   |
|---|---|---|
| <a href="weflab/red_crab/pack/angry"><img src="weflab/red_crab/pack/angry/angry_015-097_60_0.081_320_ic.webp" width="160" alt="angry"></a> | <a href="weflab/red_crab/pack/happy"><img src="weflab/red_crab/pack/happy/happy_045-097_53_0.059_320_ic.webp" width="160" alt="happy"></a> | <a href="weflab/red_crab/pack/sad"><img src="weflab/red_crab/pack/sad/sad_059-097_39_0.059_320_ic.webp" width="160" alt="sad"></a> |
| <a href="weflab/red_crab/pack/stay"><img src="weflab/red_crab/pack/stay/stay_050-097_48_0.059_320_ic.webp" width="160" alt="stay"></a> | <a href="weflab/red_crab/pack/walk_2legs"><img src="weflab/red_crab/pack/walk_2legs/walk_2legs_031-097_67_0.059_320_ic.webp" width="160" alt="walk_2legs"></a> |   |

## weflab/white_gentleman

[pack 폴더 zip 다운로드](https://download-directory.github.io/?url=https%3A%2F%2Fgithub.com%2Fkjk-soop%2Fgif-ksc%2Ftree%2Fmaster%2Fweflab%2Fwhite_gentleman%2Fpack)

|   |   |   |
|---|---|---|
| <a href="weflab/white_gentleman/pack/angry"><img src="weflab/white_gentleman/pack/angry/angry_051-097_47_0.059_320_ic.webp" width="160" alt="angry"></a> | <a href="weflab/white_gentleman/pack/happy"><img src="weflab/white_gentleman/pack/happy/happy_040-097_58_0.059_320_ic.webp" width="160" alt="happy"></a> | <a href="weflab/white_gentleman/pack/sad"><img src="weflab/white_gentleman/pack/sad/sad_054-097_44_0.059_320_ic.webp" width="160" alt="sad"></a> |
| <a href="weflab/white_gentleman/pack/stay"><img src="weflab/white_gentleman/pack/stay/stay_025-095_60_0.070_320_ic.webp" width="160" alt="stay"></a> | <a href="weflab/white_gentleman/pack/walk_2legs"><img src="weflab/white_gentleman/pack/walk_2legs/walk_2legs_040-097_58_0.059_320_ic.webp" width="160" alt="walk_2legs"></a> |   |
