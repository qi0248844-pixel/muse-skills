# muse-skills

张齐的 Muse 个人技能库。做任务前先在这里找现成的技能和方法，找不到再新建；新建或改进的技能沉淀回这里。

## 技能索引

| 技能 | 用途 |
|---|---|
| [account_eligibility_verification](skills/account_eligibility_verification/SKILL.md) | 账号资格/验证/地区拦截的诊断与修复顺序（Gemini、Claude、Telegram 等） |
| [animation_style_conversion](skills/animation_style_conversion/SKILL.md) | 把美术图转成锁定的 2D 动画风格，派生线稿/色稿/提色稿 |
| [continuous_shot_video](skills/continuous_shot_video/SKILL.md) | 由首帧生成单镜头连续视频（锁定机位与主体规格、验收、降级方案） |
| [douyin_account_operation](skills/douyin_account_operation/SKILL.md) | 运营抖音账号：趋势研究、生成作品、经批准发布、回复与数据汇报 |
| [line_color_extraction](skills/line_color_extraction/SKILL.md) | 像素级提线稿/提色稿（v20 调色板量化法，含脚本） |
| [makefun](skills/makefun/SKILL.md) | make.fun agent 操作参考（官方 skill 存档，使用前做安全检查） |
| [real_place_reconstruction](skills/real_place_reconstruction/SKILL.md) | 从卫星图/航拍/视频重建真实地点布局并做成可漫游 3D |
| [third_party_tool_audit](skills/third_party_tool_audit/SKILL.md) | 第三方工具/仓库/教程的静态安全审计（登录或运行之前） |
| [voice_note_conversation](skills/voice_note_conversation/SKILL.md) | 实时语音不可用时用语音条对话，并用短样音选定语言匹配的声音 |
| [nuwa_skill](skills/nuwa_skill/SKILL.md) | 女娲：蒸馏任何人的思维方式生成人物视角技能（第三方 alchaincyf/nuwa-skill，MIT，2026-12-20 审计通过安装） |
| [last30days](skills/last30days/SKILL.md) | Last30Days：近30天多源调研（第三方 mvanhorn/last30days-skill v5.1.0，MIT，2026-12-20 审计后按零配置免费源安装） |
| [voice-clone-tts](skills/voice-clone-tts/SKILL.md) | 声音克隆 TTS：3–10 秒参考音频克隆音色朗读任意文本（第三方 x-half/voice-clone-tts，VoxCPM2 公开演示，2026-12-21 审计后经用户确认安装；参考音频会上传公开演示服务） |
| [muse-active-learning](skills/muse-active-learning/SKILL.md) | 主动学习：任务卡壳时先查记忆、再检索新方法、确认后沉淀（第三方 shuo4476-ship-it/muse-active-learning，2026-12-21 静态审计后安装） |
| [better-ui](skills/better-ui/SKILL.md) | UI 细节打磨：圆角/光学对齐/阴影/图标状态的精确数值规范（第三方 jakubkrehel/skills，2026-12-21 静态审计后安装） |
| [muse-video-prompt-skill](skills/muse-video-prompt-skill/SKILL.md) | 内置视频实战闭环：六段式提示词→生成→分段拼接→抽帧验证（第三方 masonmosen/muse-video-prompt-skill，MIT，2026-12-21 静态审计后安装） |
| [muse-animated-short-film](skills/muse-animated-short-film/SKILL.md) | 动画短片八阶段流水线：角色表→故事圣经→关键帧→逐段生成→配音→成片（第三方 sonlovinbot-team/Muse-animated-short-film，2026-12-21 静态审计后安装） |
| [stickman-video-director](skills/stickman-video-director/SKILL.md) | 火柴人视频导演：20 种画风、模型引擎分镜提示词（第三方 kaomei/stickman-video-director，MIT，2026-12-21 静态审计后仅装文本，代码引擎脚本与 API 推广文件未装，见其 INSTALL-NOTE.md） |

| [ffmpeg_video_post](skills/ffmpeg_video_post/SKILL.md) | FFmpeg 视频后期：probe→dry-run→执行→验证→抽帧检查、9:16/字幕/响度配方（流程摘自 kajisho5/ffmpeg-skill，MIT，2026-12-24 审计后改写安装，原包未装） |
| [web_design_checklist](skills/web_design_checklist/SKILL.md) | 网页设计检查清单：设计系统四件套+交付前优先级检查，针对闲鱼定制网页（清单摘自 nextlevelbuilder/ui-ux-pro-max 主技能，MIT，2026-12-24 审计后改写安装，原包/子技能未装） |
| [muse-xkit](skills/muse-xkit/SKILL.md) | 免登录读 X：帖子/评论/时间线/搜索/趋势（第三方 Jonnyhlkw/muse-xkit v3.0.1，2026-12-24 用户知情同意后静态审计安装；Keenable 只是其内一条搜索腿、默认关，Tavily 免 Key 默认开，付费腿保持关，见其 INSTALL-NOTE.md） |
| [x_post_fetch](skills/x_post_fetch/SKILL.md) | 读单个 X 链接全文/整串/回复（第三方 nyanshiba/muse-tan，2026-12-24 审计安装；依赖连接器 [custom.x_thread](connectors/custom.x_thread/CONNECTOR.md)，须一并装到 custom-connectors） |

## 使用约定

- 新任务开始时，先按关键词检索本仓库的技能索引和 SKILL.md，有现成的就按它做。
- 技能内容以仓库版本为准；本地 `~/workspace/custom-skills/` 是工作副本，改动后同步回仓库。
- 仓库不存放任何密钥、令牌、账号凭据或个人信息。
