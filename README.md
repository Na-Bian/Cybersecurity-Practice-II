# Cybersecurity Practice II

网络空间安全综合实践 II

## 主要工具

* Python 3
* Scapy
* DVWA / Web 安全实验环境
* Wireshark
* SageMath / Python 数学库
* Microsoft Word
* OpenAI / AI 辅助报告整理

© 2026 那，边。版权所有。仅供参考。

## 实践内容

本仓库整理《网络空间安全综合实践 II》课程材料、实验代码、截图素材和实验报告。实践内容覆盖 Web 安全、ARP 缓存中毒、Diffie-Hellman 中间人攻击、信息隐藏和密码学分析等模块。

主要内容包括：

* Web 安全与 SQL 盲注实验
* ARP 数据包嗅探、欺骗与缓存中毒实验
* Diffie-Hellman 密钥交换中间人攻击实验
* BMP 图像信息隐藏实验
* 古典密码分析、离散对数、大整数分解、背包加密与 LLL 实验
* 实验报告草稿、截图与最终报告

## 目录说明

```text
.
├── Web安全
│   ├── 截图
│   ├── SQL盲注
│   └── WEB渗透与安全DVWA学习手册（一）.pdf
├── ARP中毒
│   ├── 嗅探
│   ├── ARP毒化实验.docx
│   └── 实验指导材料
├── DH中间人攻击
│   ├── client.py
│   ├── server.py
│   ├── mitm.py
│   ├── utils.py
│   └── 截图
├── 信息隐藏
│   ├── hide.py
│   ├── gui.py
│   ├── BMP 示例图片
│   └── 实验材料
├── 密码学
│   ├── 代码
│   └── 课程材料与截图
├── 报告草稿
└── 2026年春《网络空间安全综合实践II》报告-学号-姓名.docx
```

## 模块说明

### Web 安全

包含 DVWA 学习材料、Web 实验截图，以及 SQL 盲注补充实验中的 payload、截图和分析素材。

### ARP 中毒

包含 ARP 请求、ARP 响应、免费 ARP、ARP poisoning MITM、ICMP spoofing 等实验代码和报告材料。

### DH 中间人攻击

包含 Diffie-Hellman 密钥交换场景下的客户端、服务端、中间人攻击脚本和实验截图。

### 信息隐藏

包含 BMP 图像最低有效位信息隐藏相关代码、GUI 程序、测试图片和实验材料。

### 密码学

包含代换密码、仿射密码、维吉尼亚密码、Hill 密码、离散对数、大整数分解、子集和背包与 LLL 等实验代码和分析材料。

## 注意事项

* 仓库内容仅供课程学习、复现实验过程和报告写作参考，请勿直接抄袭提交。
* 部分代码涉及网络攻击与安全实验，只能在授权实验环境中运行。
* 仓库已排除 `.idea`、`__pycache__`、`.DS_Store` 等本地环境文件。
