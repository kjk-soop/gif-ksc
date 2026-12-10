# gif-ksc

## 팩킹 결과물 읽는 법

### 색상 방식
| 방식 | 용량 | 화질 | 설명 |
|---|---|---|---|
| **ic** (indexed color) | ⬇️ 작음 | ⬇️ 낮음 | 팔레트 색상으로 줄인 방식. 같은 크기에서 tc의 약 1/3 용량 |
| **tc** (true color) | ⬆️ 큼 | ⬆️ 높음 | 양자화 전 원본 색상을 그대로 쓰는 방식 |

### 파일 종류
| 파일 | 용도 |
|---|---|
| `128_ic.webp` | 이모지용 |
| `240_ic.png` | 디스코드 스티커용 (APNG) |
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
| 재생속도 | `0.087` | 프레임 하나가 보이는 시간(초). 0.087 = 87ms |
| 이미지 크기 | `320` | px |
| 색상 방식 | `ic` / `tc` | 위 표 참고 |

폴더의 `_config.json`은 그 포즈를 팩킹할 때 확정된 설정값입니다.

## 320 미리보기 (ic / tc)

클릭하면 해당 팩킹 폴더로 이동합니다.

## discord/ham

| pose | ic | tc |
|---|---|---|
| [boo](discord/ham/pack/boo) | <a href="discord/ham/pack/boo"><img src="discord/ham/pack/boo/boo_058-097_40_0.052_320_ic.webp" width="160" alt="boo boo_058-097_40_0.052_320_ic.webp"></a> | <a href="discord/ham/pack/boo"><img src="discord/ham/pack/boo/boo_058-097_40_0.052_320_tc.webp" width="160" alt="boo boo_058-097_40_0.052_320_tc.webp"></a> |
| [button](discord/ham/pack/button) | <a href="discord/ham/pack/button"><img src="discord/ham/pack/button/button_063-097_35_0.059_320_ic.webp" width="160" alt="button button_063-097_35_0.059_320_ic.webp"></a> | <a href="discord/ham/pack/button"><img src="discord/ham/pack/button/button_063-097_35_0.059_320_tc.webp" width="160" alt="button button_063-097_35_0.059_320_tc.webp"></a> |
| [button_nuke](discord/ham/pack/button_nuke) | - | <a href="discord/ham/pack/button_nuke"><img src="discord/ham/pack/button_nuke/button_nuke_320_tc.webp" width="160" alt="button_nuke button_nuke_320_tc.webp"></a> |
| [clap](discord/ham/pack/clap) | <a href="discord/ham/pack/clap"><img src="discord/ham/pack/clap/clap_010-067_58_0.052_320_ic.webp" width="160" alt="clap clap_010-067_58_0.052_320_ic.webp"></a> | <a href="discord/ham/pack/clap"><img src="discord/ham/pack/clap/clap_010-067_58_0.052_320_tc.webp" width="160" alt="clap clap_010-067_58_0.052_320_tc.webp"></a> |
| [cry](discord/ham/pack/cry) | <a href="discord/ham/pack/cry"><img src="discord/ham/pack/cry/cry_010-077_52_0.067_320_ic.webp" width="160" alt="cry cry_010-077_52_0.067_320_ic.webp"></a> | <a href="discord/ham/pack/cry"><img src="discord/ham/pack/cry/cry_010-077_68_0.052_320_tc.webp" width="160" alt="cry cry_010-077_68_0.052_320_tc.webp"></a> |
| [despair](discord/ham/pack/despair) | <a href="discord/ham/pack/despair"><img src="discord/ham/pack/despair/despair_039-077_39_0.052_320_ic.webp" width="160" alt="despair despair_039-077_39_0.052_320_ic.webp"></a> | <a href="discord/ham/pack/despair"><img src="discord/ham/pack/despair/despair_039-077_39_0.052_320_tc.webp" width="160" alt="despair despair_039-077_39_0.052_320_tc.webp"></a> |
| [laugh](discord/ham/pack/laugh) | <a href="discord/ham/pack/laugh"><img src="discord/ham/pack/laugh/laugh_016-076_54_0.058_320_ic.webp" width="160" alt="laugh laugh_016-076_54_0.058_320_ic.webp"></a> | <a href="discord/ham/pack/laugh"><img src="discord/ham/pack/laugh/laugh_016-076_60_0.052_320_tc.webp" width="160" alt="laugh laugh_016-076_60_0.052_320_tc.webp"></a> |
| [money_gun](discord/ham/pack/money_gun) | <a href="discord/ham/pack/money_gun"><img src="discord/ham/pack/money_gun/money_gun_012-097_38_0.117_320_ic.webp" width="160" alt="money_gun money_gun_012-097_38_0.117_320_ic.webp"></a> | <a href="discord/ham/pack/money_gun"><img src="discord/ham/pack/money_gun/money_gun_012-097_60_0.074_320_tc.webp" width="160" alt="money_gun money_gun_012-097_60_0.074_320_tc.webp"></a> |
| [movie](discord/ham/pack/movie) | <a href="discord/ham/pack/movie"><img src="discord/ham/pack/movie/movie_063-097_35_0.052_320_ic.webp" width="160" alt="movie movie_063-097_35_0.052_320_ic.webp"></a> | <a href="discord/ham/pack/movie"><img src="discord/ham/pack/movie/movie_063-097_35_0.052_320_tc.webp" width="160" alt="movie movie_063-097_35_0.052_320_tc.webp"></a> |
| [nuke_mushroom](discord/ham/pack/nuke_mushroom) | <a href="discord/ham/pack/nuke_mushroom"><img src="discord/ham/pack/nuke_mushroom/nuke_mushroom_001-121_50_0.100_320_ic.webp" width="160" alt="nuke_mushroom nuke_mushroom_001-121_50_0.100_320_ic.webp"></a> | <a href="discord/ham/pack/nuke_mushroom"><img src="discord/ham/pack/nuke_mushroom/nuke_mushroom_001-121_60_0.104_320_tc.webp" width="160" alt="nuke_mushroom nuke_mushroom_001-121_60_0.104_320_tc.webp"></a> |
| [search](discord/ham/pack/search) | <a href="discord/ham/pack/search"><img src="discord/ham/pack/search/search_005-095_56_0.084_320_ic.webp" width="160" alt="search search_005-095_56_0.084_320_ic.webp"></a> | <a href="discord/ham/pack/search"><img src="discord/ham/pack/search/search_005-095_60_0.078_320_tc.webp" width="160" alt="search search_005-095_60_0.078_320_tc.webp"></a> |
| [think](discord/ham/pack/think) | <a href="discord/ham/pack/think"><img src="discord/ham/pack/think/think_044-097_54_0.052_320_ic.webp" width="160" alt="think think_044-097_54_0.052_320_ic.webp"></a> | <a href="discord/ham/pack/think"><img src="discord/ham/pack/think/think_044-097_54_0.052_320_tc.webp" width="160" alt="think think_044-097_54_0.052_320_tc.webp"></a> |
| [wave](discord/ham/pack/wave) | <a href="discord/ham/pack/wave"><img src="discord/ham/pack/wave/wave_011-081_60_0.061_320_ic.webp" width="160" alt="wave wave_011-081_60_0.061_320_ic.webp"></a> | <a href="discord/ham/pack/wave"><img src="discord/ham/pack/wave/wave_011-081_60_0.061_320_tc.webp" width="160" alt="wave wave_011-081_60_0.061_320_tc.webp"></a> |

## discord/ksc

| pose | ic | tc |
|---|---|---|
| [apologize](discord/ksc/pack/apologize) | <a href="discord/ksc/pack/apologize"><img src="discord/ksc/pack/apologize/apologize_007-097_54_0.087_320_ic.webp" width="160" alt="apologize apologize_007-097_54_0.087_320_ic.webp"></a> | <a href="discord/ksc/pack/apologize"><img src="discord/ksc/pack/apologize/apologize_007-097_60_0.078_320_tc.webp" width="160" alt="apologize apologize_007-097_60_0.078_320_tc.webp"></a> |
| [awkward](discord/ksc/pack/awkward) | <a href="discord/ksc/pack/awkward"><img src="discord/ksc/pack/awkward/awkward_38-97_40_0.077_320_ic.webp" width="160" alt="awkward awkward_38-97_40_0.077_320_ic.webp"></a> | <a href="discord/ksc/pack/awkward"><img src="discord/ksc/pack/awkward/awkward_38-97_40_0.077_320_tc.webp" width="160" alt="awkward awkward_38-97_40_0.077_320_tc.webp"></a> |
| [bed_goodnight](discord/ksc/pack/bed_goodnight) | <a href="discord/ksc/pack/bed_goodnight"><img src="discord/ksc/pack/bed_goodnight/bed_goodnight_023-097_40_0.097_320_ic.webp" width="160" alt="bed_goodnight bed_goodnight_023-097_40_0.097_320_ic.webp"></a> | <a href="discord/ksc/pack/bed_goodnight"><img src="discord/ksc/pack/bed_goodnight/bed_goodnight_023-097_40_0.097_320_tc.webp" width="160" alt="bed_goodnight bed_goodnight_023-097_40_0.097_320_tc.webp"></a> |
| [bed_jump](discord/ksc/pack/bed_jump) | <a href="discord/ksc/pack/bed_jump"><img src="discord/ksc/pack/bed_jump/bed_jump_014-097_40_0.108_320_ic.webp" width="160" alt="bed_jump bed_jump_014-097_40_0.108_320_ic.webp"></a> | <a href="discord/ksc/pack/bed_jump"><img src="discord/ksc/pack/bed_jump/bed_jump_014-097_40_0.108_320_tc.webp" width="160" alt="bed_jump bed_jump_014-097_40_0.108_320_tc.webp"></a> |
| [bed_launch](discord/ksc/pack/bed_launch) | <a href="discord/ksc/pack/bed_launch"><img src="discord/ksc/pack/bed_launch/bed_launch_001-097_40_0.125_320_ic.webp" width="160" alt="bed_launch bed_launch_001-097_40_0.125_320_ic.webp"></a> | <a href="discord/ksc/pack/bed_launch"><img src="discord/ksc/pack/bed_launch/bed_launch_001-097_40_0.125_320_tc.webp" width="160" alt="bed_launch bed_launch_001-097_40_0.125_320_tc.webp"></a> |
| [chase](discord/ksc/pack/chase) | <a href="discord/ksc/pack/chase"><img src="discord/ksc/pack/chase/chase_025-094_48_0.075_320_ic.webp" width="160" alt="chase chase_025-094_48_0.075_320_ic.webp"></a> | <a href="discord/ksc/pack/chase"><img src="discord/ksc/pack/chase/chase_025-094_60_0.060_320_tc.webp" width="160" alt="chase chase_025-094_60_0.060_320_tc.webp"></a> |
| [clap_thumbsup](discord/ksc/pack/clap_thumbsup) | <a href="discord/ksc/pack/clap_thumbsup"><img src="discord/ksc/pack/clap_thumbsup/clap_thumbsup_09-97_40_0.115_320_ic.webp" width="160" alt="clap_thumbsup clap_thumbsup_09-97_40_0.115_320_ic.webp"></a> | <a href="discord/ksc/pack/clap_thumbsup"><img src="discord/ksc/pack/clap_thumbsup/clap_thumbsup_09-97_40_0.115_320_tc.webp" width="160" alt="clap_thumbsup clap_thumbsup_09-97_40_0.115_320_tc.webp"></a> |
| [clap_wtp](discord/ksc/pack/clap_wtp) | <a href="discord/ksc/pack/clap_wtp"><img src="discord/ksc/pack/clap_wtp/clap_wtp_09-73_40_0.084_320_ic.webp" width="160" alt="clap_wtp clap_wtp_09-73_40_0.084_320_ic.webp"></a> | <a href="discord/ksc/pack/clap_wtp"><img src="discord/ksc/pack/clap_wtp/clap_wtp_09-73_40_0.084_320_tc.webp" width="160" alt="clap_wtp clap_wtp_09-73_40_0.084_320_tc.webp"></a> |
| [clock_me_out_bridge](discord/ksc/pack/clock_me_out_bridge) | <a href="discord/ksc/pack/clock_me_out_bridge"><img src="discord/ksc/pack/clock_me_out_bridge/clock_me_out_bridge_001-145_145_0.034_320_ic.webp" width="160" alt="clock_me_out_bridge clock_me_out_bridge_001-145_145_0.034_320_ic.webp"></a> | <a href="discord/ksc/pack/clock_me_out_bridge"><img src="discord/ksc/pack/clock_me_out_bridge/clock_me_out_bridge_001-145_145_0.034_320_tc.webp" width="160" alt="clock_me_out_bridge clock_me_out_bridge_001-145_145_0.034_320_tc.webp"></a> |
| [clock_me_out_combine](discord/ksc/pack/clock_me_out_combine) | <a href="discord/ksc/pack/clock_me_out_combine"><img src="discord/ksc/pack/clock_me_out_combine/clock_me_out_combine_001-239_239_0.047_320_ic.webp" width="160" alt="clock_me_out_combine clock_me_out_combine_001-239_239_0.047_320_ic.webp"></a> | <a href="discord/ksc/pack/clock_me_out_combine"><img src="discord/ksc/pack/clock_me_out_combine/clock_me_out_combine_001-239_239_0.047_320_tc.webp" width="160" alt="clock_me_out_combine clock_me_out_combine_001-239_239_0.047_320_tc.webp"></a> |
| [club_dance](discord/ksc/pack/club_dance) | - | - |
| [coffee](discord/ksc/pack/coffee) | <a href="discord/ksc/pack/coffee"><img src="discord/ksc/pack/coffee/coffee_23-97_40_0.097_320_ic.webp" width="160" alt="coffee coffee_23-97_40_0.097_320_ic.webp"></a> | <a href="discord/ksc/pack/coffee"><img src="discord/ksc/pack/coffee/coffee_23-97_40_0.097_320_tc.webp" width="160" alt="coffee coffee_23-97_40_0.097_320_tc.webp"></a> |
| [crazy_glasses](discord/ksc/pack/crazy_glasses) | <a href="discord/ksc/pack/crazy_glasses"><img src="discord/ksc/pack/crazy_glasses/crazy_glasses_028-097_34_0.106_320_ic.webp" width="160" alt="crazy_glasses crazy_glasses_028-097_34_0.106_320_ic.webp"></a> | <a href="discord/ksc/pack/crazy_glasses"><img src="discord/ksc/pack/crazy_glasses/crazy_glasses_028-097_60_0.060_320_tc.webp" width="160" alt="crazy_glasses crazy_glasses_028-097_60_0.060_320_tc.webp"></a> |
| [gimme_mallet](discord/ksc/pack/gimme_mallet) | <a href="discord/ksc/pack/gimme_mallet"><img src="discord/ksc/pack/gimme_mallet/gimme_mallet_016-055_40_0.052_320_ic.webp" width="160" alt="gimme_mallet gimme_mallet_016-055_40_0.052_320_ic.webp"></a> | <a href="discord/ksc/pack/gimme_mallet"><img src="discord/ksc/pack/gimme_mallet/gimme_mallet_016-055_40_0.052_320_tc.webp" width="160" alt="gimme_mallet gimme_mallet_016-055_40_0.052_320_tc.webp"></a> |
| [gimme_money](discord/ksc/pack/gimme_money) | <a href="discord/ksc/pack/gimme_money"><img src="discord/ksc/pack/gimme_money/gimme_money_019-066_40_0.062_320_ic.webp" width="160" alt="gimme_money gimme_money_019-066_40_0.062_320_ic.webp"></a> | <a href="discord/ksc/pack/gimme_money"><img src="discord/ksc/pack/gimme_money/gimme_money_019-066_40_0.062_320_tc.webp" width="160" alt="gimme_money gimme_money_019-066_40_0.062_320_tc.webp"></a> |
| [handstand_bow](discord/ksc/pack/handstand_bow) | <a href="discord/ksc/pack/handstand_bow"><img src="discord/ksc/pack/handstand_bow/handstand_bow_009-097_60_0.076_320_ic.webp" width="160" alt="handstand_bow handstand_bow_009-097_60_0.076_320_ic.webp"></a> | <a href="discord/ksc/pack/handstand_bow"><img src="discord/ksc/pack/handstand_bow/handstand_bow_009-097_60_0.076_320_tc.webp" width="160" alt="handstand_bow handstand_bow_009-097_60_0.076_320_tc.webp"></a> |
| [hospital_cold](discord/ksc/pack/hospital_cold) | <a href="discord/ksc/pack/hospital_cold"><img src="discord/ksc/pack/hospital_cold/hospital_cold_024-193_170_0.035_320_ic.webp" width="160" alt="hospital_cold hospital_cold_024-193_170_0.035_320_ic.webp"></a> | <a href="discord/ksc/pack/hospital_cold"><img src="discord/ksc/pack/hospital_cold/hospital_cold_024-193_170_0.035_320_tc.webp" width="160" alt="hospital_cold hospital_cold_024-193_170_0.035_320_tc.webp"></a> |
| [hospital_cry](discord/ksc/pack/hospital_cry) | <a href="discord/ksc/pack/hospital_cry"><img src="discord/ksc/pack/hospital_cry/hospital_cry_105-193_40_0.115_320_ic.webp" width="160" alt="hospital_cry hospital_cry_105-193_40_0.115_320_ic.webp"></a> | <a href="discord/ksc/pack/hospital_cry"><img src="discord/ksc/pack/hospital_cry/hospital_cry_105-193_40_0.115_320_tc.webp" width="160" alt="hospital_cry hospital_cry_105-193_40_0.115_320_tc.webp"></a> |
| [kick_out](discord/ksc/pack/kick_out) | <a href="discord/ksc/pack/kick_out"><img src="discord/ksc/pack/kick_out/kick_out_014-097_44_0.098_320_ic.webp" width="160" alt="kick_out kick_out_014-097_44_0.098_320_ic.webp"></a> | <a href="discord/ksc/pack/kick_out"><img src="discord/ksc/pack/kick_out/kick_out_014-097_60_0.072_320_tc.webp" width="160" alt="kick_out kick_out_014-097_60_0.072_320_tc.webp"></a> |
| [mischief_wind_up](discord/ksc/pack/mischief_wind_up) | <a href="discord/ksc/pack/mischief_wind_up"><img src="discord/ksc/pack/mischief_wind_up/mischief_wind_up_001-030_30_0.052_320_ic.webp" width="160" alt="mischief_wind_up mischief_wind_up_001-030_30_0.052_320_ic.webp"></a> | <a href="discord/ksc/pack/mischief_wind_up"><img src="discord/ksc/pack/mischief_wind_up/mischief_wind_up_001-030_30_0.052_320_tc.webp" width="160" alt="mischief_wind_up mischief_wind_up_001-030_30_0.052_320_tc.webp"></a> |
| [robber](discord/ksc/pack/robber) | <a href="discord/ksc/pack/robber"><img src="discord/ksc/pack/robber/robber_08-97_40_0.116_320_ic.webp" width="160" alt="robber robber_08-97_40_0.116_320_ic.webp"></a> | <a href="discord/ksc/pack/robber"><img src="discord/ksc/pack/robber/robber_08-97_40_0.116_320_tc.webp" width="160" alt="robber robber_08-97_40_0.116_320_tc.webp"></a> |
| [work_sigh](discord/ksc/pack/work_sigh) | <a href="discord/ksc/pack/work_sigh"><img src="discord/ksc/pack/work_sigh/work_sigh_012-097_40_0.111_320_ic.webp" width="160" alt="work_sigh work_sigh_012-097_40_0.111_320_ic.webp"></a> | <a href="discord/ksc/pack/work_sigh"><img src="discord/ksc/pack/work_sigh/work_sigh_012-097_40_0.111_320_tc.webp" width="160" alt="work_sigh work_sigh_012-097_40_0.111_320_tc.webp"></a> |
| [work_think](discord/ksc/pack/work_think) | <a href="discord/ksc/pack/work_think"><img src="discord/ksc/pack/work_think/work_think_051-097_45_0.054_320_ic.webp" width="160" alt="work_think work_think_051-097_45_0.054_320_ic.webp"></a> | <a href="discord/ksc/pack/work_think"><img src="discord/ksc/pack/work_think/work_think_051-097_47_0.052_320_tc.webp" width="160" alt="work_think work_think_051-097_47_0.052_320_tc.webp"></a> |
| [yawn](discord/ksc/pack/yawn) | <a href="discord/ksc/pack/yawn"><img src="discord/ksc/pack/yawn/yawn_18-82_40_0.084_320_ic.webp" width="160" alt="yawn yawn_18-82_40_0.084_320_ic.webp"></a> | <a href="discord/ksc/pack/yawn"><img src="discord/ksc/pack/yawn/yawn_18-82_40_0.084_320_tc.webp" width="160" alt="yawn yawn_18-82_40_0.084_320_tc.webp"></a> |

## discord/letter

| pose | ic | tc |
|---|---|---|
| [ex](discord/letter/pack/ex) | <a href="discord/letter/pack/ex"><img src="discord/letter/pack/ex/ex_045-097_53_0.052_320_ic.webp" width="160" alt="ex ex_045-097_53_0.052_320_ic.webp"></a> | <a href="discord/letter/pack/ex"><img src="discord/letter/pack/ex/ex_045-097_53_0.052_320_tc.webp" width="160" alt="ex ex_045-097_53_0.052_320_tc.webp"></a> |
| [ksc](discord/letter/pack/ksc) | <a href="discord/letter/pack/ksc"><img src="discord/letter/pack/ksc/ksc_047-097_51_0.052_320_ic.webp" width="160" alt="ksc ksc_047-097_51_0.052_320_ic.webp"></a> | <a href="discord/letter/pack/ksc"><img src="discord/letter/pack/ksc/ksc_047-097_51_0.052_320_tc.webp" width="160" alt="ksc ksc_047-097_51_0.052_320_tc.webp"></a> |
| [kscex](discord/letter/pack/kscex) | <a href="discord/letter/pack/kscex"><img src="discord/letter/pack/kscex/kscex_045-097_53_0.052_320_ic.webp" width="160" alt="kscex kscex_045-097_53_0.052_320_ic.webp"></a> | <a href="discord/letter/pack/kscex"><img src="discord/letter/pack/kscex/kscex_045-097_53_0.052_320_tc.webp" width="160" alt="kscex kscex_045-097_53_0.052_320_tc.webp"></a> |

## hd_size/ksc

| pose | ic | tc |
|---|---|---|
| [background](hd_size/ksc/pack/background) | - | - |
| [gaming_room](hd_size/ksc/pack/gaming_room) | - | - |
| [op_stylemorph_zoom](hd_size/ksc/pack/op_stylemorph_zoom) | - | - |

## weflab/base

| pose | ic | tc |
|---|---|---|
| [angry](weflab/base/pack/angry) | <a href="weflab/base/pack/angry"><img src="weflab/base/pack/angry/angry_043-097_55_0.059_320_ic.webp" width="160" alt="angry angry_043-097_55_0.059_320_ic.webp"></a> | <a href="weflab/base/pack/angry"><img src="weflab/base/pack/angry/angry_043-097_55_0.059_320_tc.webp" width="160" alt="angry angry_043-097_55_0.059_320_tc.webp"></a> |
| [happy](weflab/base/pack/happy) | <a href="weflab/base/pack/happy"><img src="weflab/base/pack/happy/happy_006-095_90_0.056_320_ic.webp" width="160" alt="happy happy_006-095_90_0.056_320_ic.webp"></a> | <a href="weflab/base/pack/happy"><img src="weflab/base/pack/happy/happy_006-095_90_0.056_320_tc.webp" width="160" alt="happy happy_006-095_90_0.056_320_tc.webp"></a> |
| [sad](weflab/base/pack/sad) | <a href="weflab/base/pack/sad"><img src="weflab/base/pack/sad/sad_023-097_75_0.059_320_ic.webp" width="160" alt="sad sad_023-097_75_0.059_320_ic.webp"></a> | <a href="weflab/base/pack/sad"><img src="weflab/base/pack/sad/sad_023-097_75_0.059_320_tc.webp" width="160" alt="sad sad_023-097_75_0.059_320_tc.webp"></a> |
| [stay](weflab/base/pack/stay) | <a href="weflab/base/pack/stay"><img src="weflab/base/pack/stay/stay_031-097_67_0.059_320_ic.webp" width="160" alt="stay stay_031-097_67_0.059_320_ic.webp"></a> | <a href="weflab/base/pack/stay"><img src="weflab/base/pack/stay/stay_031-097_67_0.059_320_tc.webp" width="160" alt="stay stay_031-097_67_0.059_320_tc.webp"></a> |
| [walk_2legs](weflab/base/pack/walk_2legs) | <a href="weflab/base/pack/walk_2legs"><img src="weflab/base/pack/walk_2legs/walk_2legs_015-095_81_0.060_320_ic.webp" width="160" alt="walk_2legs walk_2legs_015-095_81_0.060_320_ic.webp"></a> | <a href="weflab/base/pack/walk_2legs"><img src="weflab/base/pack/walk_2legs/walk_2legs_015-095_81_0.060_320_tc.webp" width="160" alt="walk_2legs walk_2legs_015-095_81_0.060_320_tc.webp"></a> |
| [walk_4legs](weflab/base/pack/walk_4legs) | <a href="weflab/base/pack/walk_4legs"><img src="weflab/base/pack/walk_4legs/walk_4legs_050-095_46_0.060_320_ic.webp" width="160" alt="walk_4legs walk_4legs_050-095_46_0.060_320_ic.webp"></a> | <a href="weflab/base/pack/walk_4legs"><img src="weflab/base/pack/walk_4legs/walk_4legs_050-095_46_0.060_320_tc.webp" width="160" alt="walk_4legs walk_4legs_050-095_46_0.060_320_tc.webp"></a> |

## weflab/blue_ninja

| pose | ic | tc |
|---|---|---|
| [angry](weflab/blue_ninja/pack/angry) | <a href="weflab/blue_ninja/pack/angry"><img src="weflab/blue_ninja/pack/angry/angry_039-097_59_0.059_320_ic.webp" width="160" alt="angry angry_039-097_59_0.059_320_ic.webp"></a> | <a href="weflab/blue_ninja/pack/angry"><img src="weflab/blue_ninja/pack/angry/angry_039-097_59_0.059_320_tc.webp" width="160" alt="angry angry_039-097_59_0.059_320_tc.webp"></a> |
| [cry](weflab/blue_ninja/pack/cry) | <a href="weflab/blue_ninja/pack/cry"><img src="weflab/blue_ninja/pack/cry/cry_012-097_60_0.083_320_ic.webp" width="160" alt="cry cry_012-097_60_0.083_320_ic.webp"></a> | <a href="weflab/blue_ninja/pack/cry"><img src="weflab/blue_ninja/pack/cry/cry_012-097_60_0.083_320_tc.webp" width="160" alt="cry cry_012-097_60_0.083_320_tc.webp"></a> |
| [happy](weflab/blue_ninja/pack/happy) | <a href="weflab/blue_ninja/pack/happy"><img src="weflab/blue_ninja/pack/happy/happy_046-097_52_0.059_320_ic.webp" width="160" alt="happy happy_046-097_52_0.059_320_ic.webp"></a> | <a href="weflab/blue_ninja/pack/happy"><img src="weflab/blue_ninja/pack/happy/happy_046-097_52_0.059_320_tc.webp" width="160" alt="happy happy_046-097_52_0.059_320_tc.webp"></a> |
| [stay](weflab/blue_ninja/pack/stay) | <a href="weflab/blue_ninja/pack/stay"><img src="weflab/blue_ninja/pack/stay/stay_051-097_47_0.059_320_ic.webp" width="160" alt="stay stay_051-097_47_0.059_320_ic.webp"></a> | <a href="weflab/blue_ninja/pack/stay"><img src="weflab/blue_ninja/pack/stay/stay_051-097_47_0.059_320_tc.webp" width="160" alt="stay stay_051-097_47_0.059_320_tc.webp"></a> |
| [walk_2legs](weflab/blue_ninja/pack/walk_2legs) | <a href="weflab/blue_ninja/pack/walk_2legs"><img src="weflab/blue_ninja/pack/walk_2legs/walk_2legs_039-097_59_0.059_320_ic.webp" width="160" alt="walk_2legs walk_2legs_039-097_59_0.059_320_ic.webp"></a> | <a href="weflab/blue_ninja/pack/walk_2legs"><img src="weflab/blue_ninja/pack/walk_2legs/walk_2legs_039-097_59_0.059_320_tc.webp" width="160" alt="walk_2legs walk_2legs_039-097_59_0.059_320_tc.webp"></a> |

## weflab/gray_pirate

| pose | ic | tc |
|---|---|---|
| [angry](weflab/gray_pirate/pack/angry) | <a href="weflab/gray_pirate/pack/angry"><img src="weflab/gray_pirate/pack/angry/angry_019-046_28_0.059_320_ic.webp" width="160" alt="angry angry_019-046_28_0.059_320_ic.webp"></a> | <a href="weflab/gray_pirate/pack/angry"><img src="weflab/gray_pirate/pack/angry/angry_019-046_28_0.059_320_tc.webp" width="160" alt="angry angry_019-046_28_0.059_320_tc.webp"></a> |
| [cry](weflab/gray_pirate/pack/cry) | <a href="weflab/gray_pirate/pack/cry"><img src="weflab/gray_pirate/pack/cry/cry_025-097_73_0.059_320_ic.webp" width="160" alt="cry cry_025-097_73_0.059_320_ic.webp"></a> | <a href="weflab/gray_pirate/pack/cry"><img src="weflab/gray_pirate/pack/cry/cry_025-097_73_0.059_320_tc.webp" width="160" alt="cry cry_025-097_73_0.059_320_tc.webp"></a> |
| [happy](weflab/gray_pirate/pack/happy) | <a href="weflab/gray_pirate/pack/happy"><img src="weflab/gray_pirate/pack/happy/happy_007-097_91_0.055_320_ic.webp" width="160" alt="happy happy_007-097_91_0.055_320_ic.webp"></a> | <a href="weflab/gray_pirate/pack/happy"><img src="weflab/gray_pirate/pack/happy/happy_007-097_91_0.055_320_tc.webp" width="160" alt="happy happy_007-097_91_0.055_320_tc.webp"></a> |
| [stay](weflab/gray_pirate/pack/stay) | <a href="weflab/gray_pirate/pack/stay"><img src="weflab/gray_pirate/pack/stay/stay_020-097_78_0.059_320_ic.webp" width="160" alt="stay stay_020-097_78_0.059_320_ic.webp"></a> | <a href="weflab/gray_pirate/pack/stay"><img src="weflab/gray_pirate/pack/stay/stay_020-097_78_0.059_320_tc.webp" width="160" alt="stay stay_020-097_78_0.059_320_tc.webp"></a> |
| [walk_2legs](weflab/gray_pirate/pack/walk_2legs) | <a href="weflab/gray_pirate/pack/walk_2legs"><img src="weflab/gray_pirate/pack/walk_2legs/walk_2legs_022-097_76_0.059_320_ic.webp" width="160" alt="walk_2legs walk_2legs_022-097_76_0.059_320_ic.webp"></a> | <a href="weflab/gray_pirate/pack/walk_2legs"><img src="weflab/gray_pirate/pack/walk_2legs/walk_2legs_022-097_76_0.059_320_tc.webp" width="160" alt="walk_2legs walk_2legs_022-097_76_0.059_320_tc.webp"></a> |

## weflab/lightblue_student

| pose | ic | tc |
|---|---|---|
| [angry](weflab/lightblue_student/pack/angry) | <a href="weflab/lightblue_student/pack/angry"><img src="weflab/lightblue_student/pack/angry/angry_swing_060-097_38_0.059_320_ic.webp" width="160" alt="angry angry_swing_060-097_38_0.059_320_ic.webp"></a> | <a href="weflab/lightblue_student/pack/angry"><img src="weflab/lightblue_student/pack/angry/angry_swing_060-097_38_0.059_320_tc.webp" width="160" alt="angry angry_swing_060-097_38_0.059_320_tc.webp"></a> |
| [cry](weflab/lightblue_student/pack/cry) | <a href="weflab/lightblue_student/pack/cry"><img src="weflab/lightblue_student/pack/cry/cry_071-097_27_0.059_320_ic.webp" width="160" alt="cry cry_071-097_27_0.059_320_ic.webp"></a> | <a href="weflab/lightblue_student/pack/cry"><img src="weflab/lightblue_student/pack/cry/cry_071-097_27_0.059_320_tc.webp" width="160" alt="cry cry_071-097_27_0.059_320_tc.webp"></a> |
| [happy](weflab/lightblue_student/pack/happy) | <a href="weflab/lightblue_student/pack/happy"><img src="weflab/lightblue_student/pack/happy/happy_040-097_58_0.059_320_ic.webp" width="160" alt="happy happy_040-097_58_0.059_320_ic.webp"></a> | <a href="weflab/lightblue_student/pack/happy"><img src="weflab/lightblue_student/pack/happy/happy_040-097_58_0.059_320_tc.webp" width="160" alt="happy happy_040-097_58_0.059_320_tc.webp"></a> |
| [stay](weflab/lightblue_student/pack/stay) | <a href="weflab/lightblue_student/pack/stay"><img src="weflab/lightblue_student/pack/stay/stay_051-097_47_0.059_320_ic.webp" width="160" alt="stay stay_051-097_47_0.059_320_ic.webp"></a> | <a href="weflab/lightblue_student/pack/stay"><img src="weflab/lightblue_student/pack/stay/stay_051-097_47_0.059_320_tc.webp" width="160" alt="stay stay_051-097_47_0.059_320_tc.webp"></a> |
| [walk_2legs](weflab/lightblue_student/pack/walk_2legs) | <a href="weflab/lightblue_student/pack/walk_2legs"><img src="weflab/lightblue_student/pack/walk_2legs/walk_2legs_032-097_66_0.059_320_ic.webp" width="160" alt="walk_2legs walk_2legs_032-097_66_0.059_320_ic.webp"></a> | <a href="weflab/lightblue_student/pack/walk_2legs"><img src="weflab/lightblue_student/pack/walk_2legs/walk_2legs_032-097_66_0.059_320_tc.webp" width="160" alt="walk_2legs walk_2legs_032-097_66_0.059_320_tc.webp"></a> |

## weflab/red_crab

| pose | ic | tc |
|---|---|---|
| [angry](weflab/red_crab/pack/angry) | <a href="weflab/red_crab/pack/angry"><img src="weflab/red_crab/pack/angry/angry_018-046_29_0.081_320_ic.webp" width="160" alt="angry angry_018-046_29_0.081_320_ic.webp"></a> | <a href="weflab/red_crab/pack/angry"><img src="weflab/red_crab/pack/angry/angry_018-046_29_0.081_320_tc.webp" width="160" alt="angry angry_018-046_29_0.081_320_tc.webp"></a> |
| [happy](weflab/red_crab/pack/happy) | <a href="weflab/red_crab/pack/happy"><img src="weflab/red_crab/pack/happy/happy_045-097_53_0.059_320_ic.webp" width="160" alt="happy happy_045-097_53_0.059_320_ic.webp"></a> | <a href="weflab/red_crab/pack/happy"><img src="weflab/red_crab/pack/happy/happy_045-097_53_0.059_320_tc.webp" width="160" alt="happy happy_045-097_53_0.059_320_tc.webp"></a> |
| [sad](weflab/red_crab/pack/sad) | <a href="weflab/red_crab/pack/sad"><img src="weflab/red_crab/pack/sad/sad_059-097_39_0.059_320_ic.webp" width="160" alt="sad sad_059-097_39_0.059_320_ic.webp"></a> | <a href="weflab/red_crab/pack/sad"><img src="weflab/red_crab/pack/sad/sad_059-097_39_0.059_320_tc.webp" width="160" alt="sad sad_059-097_39_0.059_320_tc.webp"></a> |
| [stay](weflab/red_crab/pack/stay) | <a href="weflab/red_crab/pack/stay"><img src="weflab/red_crab/pack/stay/stay_050-097_48_0.059_320_ic.webp" width="160" alt="stay stay_050-097_48_0.059_320_ic.webp"></a> | <a href="weflab/red_crab/pack/stay"><img src="weflab/red_crab/pack/stay/stay_050-097_48_0.059_320_tc.webp" width="160" alt="stay stay_050-097_48_0.059_320_tc.webp"></a> |
| [walk_2legs](weflab/red_crab/pack/walk_2legs) | <a href="weflab/red_crab/pack/walk_2legs"><img src="weflab/red_crab/pack/walk_2legs/walk_2legs_031-097_67_0.059_320_ic.webp" width="160" alt="walk_2legs walk_2legs_031-097_67_0.059_320_ic.webp"></a> | <a href="weflab/red_crab/pack/walk_2legs"><img src="weflab/red_crab/pack/walk_2legs/walk_2legs_031-097_67_0.059_320_tc.webp" width="160" alt="walk_2legs walk_2legs_031-097_67_0.059_320_tc.webp"></a> |

## weflab/white_gentleman

| pose | ic | tc |
|---|---|---|
| [angry](weflab/white_gentleman/pack/angry) | <a href="weflab/white_gentleman/pack/angry"><img src="weflab/white_gentleman/pack/angry/angry_051-097_47_0.059_320_ic.webp" width="160" alt="angry angry_051-097_47_0.059_320_ic.webp"></a> | <a href="weflab/white_gentleman/pack/angry"><img src="weflab/white_gentleman/pack/angry/angry_051-097_47_0.059_320_tc.webp" width="160" alt="angry angry_051-097_47_0.059_320_tc.webp"></a> |
| [happy](weflab/white_gentleman/pack/happy) | <a href="weflab/white_gentleman/pack/happy"><img src="weflab/white_gentleman/pack/happy/happy_040-097_58_0.059_320_ic.webp" width="160" alt="happy happy_040-097_58_0.059_320_ic.webp"></a> | <a href="weflab/white_gentleman/pack/happy"><img src="weflab/white_gentleman/pack/happy/happy_040-097_58_0.059_320_tc.webp" width="160" alt="happy happy_040-097_58_0.059_320_tc.webp"></a> |
| [sad](weflab/white_gentleman/pack/sad) | <a href="weflab/white_gentleman/pack/sad"><img src="weflab/white_gentleman/pack/sad/sad_054-097_44_0.059_320_ic.webp" width="160" alt="sad sad_054-097_44_0.059_320_ic.webp"></a> | <a href="weflab/white_gentleman/pack/sad"><img src="weflab/white_gentleman/pack/sad/sad_054-097_44_0.059_320_tc.webp" width="160" alt="sad sad_054-097_44_0.059_320_tc.webp"></a> |
| [stay](weflab/white_gentleman/pack/stay) | <a href="weflab/white_gentleman/pack/stay"><img src="weflab/white_gentleman/pack/stay/stay_025-095_60_0.070_320_ic.webp" width="160" alt="stay stay_025-095_60_0.070_320_ic.webp"></a> | <a href="weflab/white_gentleman/pack/stay"><img src="weflab/white_gentleman/pack/stay/stay_025-095_60_0.070_320_tc.webp" width="160" alt="stay stay_025-095_60_0.070_320_tc.webp"></a> |
| [walk_2legs](weflab/white_gentleman/pack/walk_2legs) | <a href="weflab/white_gentleman/pack/walk_2legs"><img src="weflab/white_gentleman/pack/walk_2legs/walk_2legs_040-097_58_0.059_320_ic.webp" width="160" alt="walk_2legs walk_2legs_040-097_58_0.059_320_ic.webp"></a> | <a href="weflab/white_gentleman/pack/walk_2legs"><img src="weflab/white_gentleman/pack/walk_2legs/walk_2legs_040-097_58_0.059_320_tc.webp" width="160" alt="walk_2legs walk_2legs_040-097_58_0.059_320_tc.webp"></a> |
