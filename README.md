# Cybersecurity Practice II

网络空间安全综合实践 II

## 主要工具

* 实验环境与靶场：DVWA、Ubuntu 22.04、Docker 自定义桥接网络、学院 VPN，用于 Web 漏洞复现、ARP/DH 容器网络搭建与靶机访问。
* Web 渗透与请求分析：Burp Suite、sqlmap、浏览器开发者工具、弱口令字典，用于暴力破解、命令注入、CSRF、文件包含/上传和 SQL/SQL 盲注实验。
* 抓包与网络调试：Wireshark、netcat、Linux 网络命令（ip、arp、route 等），用于观察 ARP/ICMP/TCP/UDP 报文、验证中间人转发与流量篡改结果。
* Python 3：主要脚本语言，用于 Scapy 报文构造、DH 客户端/服务端/中间人脚本、BMP 信息隐藏和密码学算法实现。
* Scapy：用于数据包嗅探、ICMP spoofing、ARP Request/Reply/Gratuitous ARP 构造、ARP poisoning MITM 和 DH 协商报文篡改。
* Python 密码学与数学库：gmpy2、SymPy、NumPy、PyCryptodome、Jupyter Notebook/SageMath 等，用于大整数分解、素数计数、RSA、离散对数、LLL/背包和古典密码分析。
* 信息隐藏与 GUI：BMP 文件处理、PyQt6，用于实现最低有效位信息隐藏、信息提取和图形化操作界面。
* 文档与 AI 辅助：Microsoft Word、OpenAI Codex / AI 工具，用于实验记录、报告草稿整合、问题分析和文字润色。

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
