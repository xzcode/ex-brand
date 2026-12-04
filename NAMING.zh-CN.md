# EX 系列统一命名规范 V1.0

状态：**N1 命名规范已确认，尚未执行实际迁移**（2026-12-01）。

统一来源：[英文规范](NAMING.md)、[机器可读映射](naming/products.json)、[迁移验收规范](naming/MIGRATION.md)。

- 主品牌 EX，软件生态 EX Series，官网 EX Zone，品牌资源中心 EX Brand。
- 正式显示名为 EX + 一个空格 + 产品名（EX Shell、EX DB、EX CDC 等）。产品名称不翻译，缩写保持大写。
- 新仓库与新技术标识使用小写短横线形式 ex-xxxx。未来安装包优先采用 EX-Product-版本-平台-架构.扩展名，实际打包与升级兼容优先；现有命令保留，新增别名须验收。
- 当前地址与目标地址分开；旧名称保留为兼容别名及历史标识。

| 旧名称 | 目标名称 | 旧仓库 → 目标仓库 |
| --- | --- | --- |
| Shell EX | EX Shell | shell-ex → ex-shell |
| DB EX | EX DB | db-ex → ex-db |
| Toolbox EX | EX Toolbox | toolbox-ex → ex-toolbox |
| Diff EX | EX Diff | diff-ex → ex-diff |
| CDC EX | EX CDC | cdc-ex → ex-cdc |
| Office EX | EX Office | office-ex → ex-office |
| Mail EX | EX Mail | mail-ex → ex-mail |
| Remote EX | EX Remote | remote-ex → ex-remote |
| Network EX | EX Network | network-ex → ex-network |
| Battle EX | EX Battle | battle-ex → ex-battle |
| Design EX | EX Design | design-ex → ex-design |
| Execvori EX | EX Pilot | execvori-ex → ex-pilot |
| Network Core EX | EX Network Core | network-core-ex → ex-network-core |
| EX Brand | EX Brand | ex-brand（不变） |
| EX Zone | EX Zone | ex-zone（不变） |

## 兼容性约束

显示名不等于应用身份。现有 Application ID、Bundle ID、安装器升级标识、用户配置与数据库路径、凭据及加密标识、CLI 命令、服务名、协议、Maven 坐标、Rust/npm 包名及自动更新身份默认保持原值。不得全局替换；只有单独批准并通过覆盖安装、升级及数据保留验证后才考虑迁移。原 Release、Tag、安装包文件名、校验值、许可证、仓库 ID、所有者、Git 历史、分支和保护规则保持不变。

## 图标和网站

现有 14 套项目图标与 EX 主字标完全不变。原目录如 approved/v1.0/icons/shell-ex/ 继续使用；映射表记录固定素材提交和 SHA-256。新增产品候选目录使用 ex-*，不能复用已登记名称或历史别名，仍须依照既定视觉模板确认。

N5 验证新旧产品、下载、文档及版本路径在英文、简中、繁中均兼容，保留查询参数，核对 SEO 和搜索。官网域名不变。N1 不修改任何软件、外部仓库名、线上官网或历史发布。

## 验收与后续

运行 python3 naming/validate.py 和 python3 -m unittest discover -s naming -p 'test_*.py'。新产品先查重、确认名称与图标，再纳入中央映射。N2–N6 另行推进。仓库管理权限和名称可用性须在 N2 复核；商标及授权决定不在本阶段。

## EX Pilot — 2026-12-02

用户确认原 Execvori EX 改为 EX Pilot；此前拟定的 EX Execvori / ex-execvori 不再作为正式目标，仅用于查询兼容。已核验仓库原地改名为 ex-pilot，仓库 ID 1477618665 不变。稳定产品 ID、旧别名、素材路径和哈希保持不变。

## EX Office 子应用（V2.5）

统一使用 EX DOC（DOC/DOCX）、EX XLS（XLS/XLSX）、EX PPT（PPT/PPTX），均为独立编辑器产品名，不另建仓库。EX Office 保留套件名称。[V2.5 品牌资源](design/v2.0/rollout/v2.5/manifest.json)。
