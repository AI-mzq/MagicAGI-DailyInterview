# MagicAGI-DailyInterview

每日一组 AI 岗位面经题：AI Agent · 具身智能 · 大模型 · 模型部署推理 · AI 图像与视频创作 · 多模态 · AI 数字人 等方向，每题附「面试速答」与「考点」。

素材来自《三年面试五年模拟》：[WeThinkIn/AIGC-Interview-Book](https://github.com/WeThinkIn/AIGC-Interview-Book)。

## 📚 目录

<!-- INDEX:START -->
### 🤖 AI Agent（`ai-agent/`）

- [第 8 天](ai-agent/2026-12-31.md) · Function Calling、MCP、A2A、工具治理
  - Function Calling、MCP、A2A 分别解决什么问题？
  - 模型提出的函数调用怎样进入执行链路？
  - MCP 的 Host、Client、Server 分别负责什么？
  - 什么时候不应该使用 MCP 或 A2A？
  - 企业内部 MCP Registry / Tool Gateway 应该如何设计？
- [第 1 天](ai-agent/2026-12-24.md) · Agent 概念、规划模式、上下文工程、企业架构
  - Agent、Chatbot、Workflow、Copilot 有什么区别？
  - ReAct、Plan-and-Execute、Reflection、Tree-of-Thought 分别适合什么任务，代价是什么？
  - 上下文窗口快溢出时怎么处理？
  - 如何设计一个企业级 AI Agent 系统？

### 🦾 具身智能（`embodied-ai/`）

- [第 9 天](embodied-ai/2027-01-01.md) · 具身感知、手眼标定、三维表示、抓取排查
  - 具身感知相对图像识别增加了哪些要求？
  - 相机内参、外参、手眼标定和时间同步分别解决什么问题？
  - 点云、Voxel、Occupancy、TSDF、ESDF 与 Mesh 应该怎样比较？
  - 机器人能识别对象却总抓偏，怎样排查感知链路？
- [第 2 天](embodied-ai/2026-12-25.md) · 具身智能概念、POMDP、动作块预测、架构选型
  - 什么是具身智能？它相对离线识别与生成任务增加了哪些要求？
  - 为什么具身任务常被建模为 POMDP？历史信息有什么作用？
  - 动作块预测如何影响闭环执行？为什么异步推理不能直接执行最新返回的动作？
  - 面对新任务，如何选择架构并证明复杂组件确实有用？

### 🧠 大模型（`llm/`）

- [第 10 天](llm/2027-01-02.md) · 损失掩码、LoRA、GRPO、评估体系
  - SFT 中为什么通常只对助手回复计算损失？损失掩码应该怎么设置？
  - LoRA 的原理是什么？为什么一个小低秩增量就够用？
  - GRPO 为什么能去掉价值网络（critic）？组内奖励归一化在做什么？
  - QLoRA 在 LoRA 基础上又省了哪部分显存？代价是什么？
  - 离线基准、自动评估、人工评估、LLM-as-a-Judge 和线上 A/B 各自解决什么问题？
- [第 3 天](llm/2026-12-26.md) · 词元与分词、因果掩码、MoE 稀疏路由、长上下文
  - 什么是词元（Token）？它为什么是大语言模型的基石概念？
  - 因果掩码如何兼顾并行训练和自回归生成？
  - 混合专家（MoE）与稠密模型的本质区别是什么？
  - MHA、MQA 和 GQA 有什么区别？为什么 GQA 能降低键值头数？
  - 标称上下文长度为什么不等于有效上下文长度？怎么验证？

### 🔧 模型部署推理（`ai-infra/`）

- [第 11 天](ai-infra/2027-01-03.md) · 量化、算子融合、性能瓶颈分析、推理服务评估
  - 量化如何把浮点数映射成低精度数值？scale 和 zero point 分别是什么？
  - 算子融合是什么？为什么能提升推理性能？
  - 如何判断推理瓶颈在计算、访存还是调度？计算强度和 Roofline 怎么看？
  - PTQ 和 QAT 有什么区别？实际项目里怎么选？
  - 评估推理服务为什么不能只看平均延迟？大模型推理服务还要看哪些指标？
- [第 4 天](ai-infra/2026-12-27.md) · 推理框架、PagedAttention、连续批处理、显存 OOM
  - 什么是推理框架？它的核心功能有哪些？
  - PagedAttention 的原理是什么？它解决了 KV Cache 的哪些浪费，又没解决什么？
  - Prefill 和 Decode 阶段的瓶颈分别是什么？为什么要把它们分开优化？
  - 连续批处理（Continuous Batching）解决了什么问题？和静态、动态批处理差在哪，代价是什么？
  - 大模型推理显存 OOM 怎么排查和解决？

### 🎨 AI 图像与视频创作（`ai-image-video/`）

- [第 5 天](ai-image-video/2026-12-28.md) · 视频生成、Video VAE、视频 DiT、推理延迟
  - 视频相对图像新增了哪些建模要求？为什么通常更难？
  - Video VAE 与逐帧 Image VAE 有什么区别？因果与非因果结构应如何选择？
  - 视频 DiT 如何处理时空潜变量？有哪些规模化优势与限制？
  - 为什么长视频生成不能简单理解为延长短视频模型的输出？
  - 视频生成请求的端到端延迟由哪些部分构成？如何定位瓶颈？

### 🌈 多模态（`multimodal/`）

- [第 6 天](multimodal/2026-12-29.md) · MLLM 架构、投影器、高分辨率视觉、语音前端
  - 多模态大模型（MLLM）与 LLM 在架构上有哪些关键差异？
  - 为什么多模态模型必须引入投影器？主流投影器有哪几类，各自如何取舍？
  - 高分辨率视觉输入为何对 ViT 构成挑战？动态分块如何工作，有何优缺点？
  - 语音前端该选 Whisper 编码器还是语音分词器？
  - 预训练与微调在通用性、成本、能力保持上有何权衡？垂直领域落地怎么选？

### 🧑‍💻 AI 数字人（`digital-human/`）

- [第 7 天](digital-human/2026-12-30.md) · 数字人分类、音频驱动、长视频生成、实时交互链路
  - 2D 数字人、3D 数字人和实时交互数字人有什么区别？
  - ReferenceNet、Pose Encoder、ControlNet、Motion Module 各自起什么作用？
  - 音频驱动说话人生成的一般 pipeline 是什么？
  - 长时长音频驱动视频如何避免漂移、闪烁和身份丢失？
  - 实时交互数字人的低延迟链路如何设计？
<!-- INDEX:END -->

## 许可

本仓库内容整理自 [WeThinkIn/AIGC-Interview-Book](https://github.com/WeThinkIn/AIGC-Interview-Book)（GPL-3.0），沿用 [GNU General Public License v3.0](LICENSE) 发布。
