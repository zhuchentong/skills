---
name: sync-upstream-code
description: 同步上游仓库 upstream 的 master 分支到当前 origin 的 master 分支，智能处理 package.json 和 pnpm-lock.yaml 冲突。适用于：从 upstream 更新代码、处理依赖冲突、同步上游更新。
---

# 同步上游代码

此 Skill 用于同步上游仓库（upstream）的 master 分支到当前仓库（origin）的 master 分支，并智能处理常见的合并冲突。

## 使用场景

- 定期同步上游仓库的更新
- 处理 package.json 依赖项冲突
- 重新生成 pnpm-lock.yaml
- 从 upstream 更新到本地 master 分支

## 工作流程

### 阶段 1: 前置检查

在执行合并前，进行以下安全检查：

1. **检查当前分支**
   ```bash
   git branch --show-current
   ```
   - 必须在 `master` 分支
   - 否则提示错误并退出

2. **检查工作区状态**
   ```bash
   git status --porcelain
   ```
   - 工作区必须干净（无未提交更改）
   - 否则提示错误并退出

3. **检查 upstream remote**
   ```bash
   git remote get-url upstream
   ```
   - upstream remote 必须存在
   - 否则提示错误并退出

### 阶段 2: 拉取更新

执行合并操作：

```bash
git pull upstream master --no-edit
```

- 使用 `--no-edit` 避免自动生成提交信息
- 检测是否有冲突

### 阶段 3: 冲突检测与处理

#### 3.1 检测冲突

```bash
git status --porcelain | grep "^UU\|^AA\|^DD"
```

#### 3.2 自动处理冲突

**package.json 处理**：

如果检测到 `package.json` 冲突：

1. 执行冲突解决脚本
   ```bash
   node .agents/skills/sync-upstream-code/scripts/resolve-package-conflicts.js
   ```

2. 脚本处理逻辑：
   - **自动合并**：`dependencies`、`devDependencies`、`peerDependencies`
     - 优先使用 upstream 版本
     - 保留当前分支独有的依赖
   - **手动选择**：其他字段冲突（如 `scripts`、`version` 等）
     - 显示冲突详情
     - 提供选项：
       1. 使用当前分支版本
       2. 使用 upstream 版本
       3. 手动编辑

3. 暂存更改
   ```bash
   git add package.json
   ```

**pnpm-lock.yaml 处理**：

如果检测到 `pnpm-lock.yaml` 冲突：

1. 删除冲突文件
   ```bash
   rm pnpm-lock.yaml
   ```

2. 重新生成
   ```bash
   pnpm install --frozen-lockfile=false
   ```

3. 暂存更改
   ```bash
   git add pnpm-lock.yaml
   ```

#### 3.3 手动处理其他冲突

对于其他文件冲突：

1. 列出冲突文件
   ```bash
   git status --porcelain | grep "^UU"
   ```

2. 显示提示信息：
   ```
   检测到以下文件无法自动处理：
   - src/config.ts
   - src/utils/helper.ts
   
   请手动解决这些冲突：
   1. 使用编辑器打开文件
   2. 搜索 <<<<<<< 标记
   3. 选择保留的内容
   4. 删除冲突标记
   5. 完成后输入 'done' 继续
   ```

3. 等待用户确认
   - 用户输入 `done` 后继续
   - 暂存所有更改：`git add .`

### 阶段 4: 完成同步

1. **显示同步摘要**
   ```bash
   git log --oneline HEAD@{1}..HEAD
   ```
   - 显示更新的提交数
   - 显示更新的文件数
   - 显示冲突处理情况

2. **询问是否推送**
   ```
   同步摘要：
   - 更新提交数: 3
   - 更新文件数: 5
   - 冲突文件数: 2
     - package.json (已自动解决)
     - pnpm-lock.yaml (已重新生成)
   
   是否推送到 origin/master? [y/N]
   ```

3. **执行推送**（如果用户确认）
   ```bash
   git push origin master
   ```

## 冲突处理策略

### package.json 合并策略

| 字段 | 策略 | 说明 |
|------|------|------|
| **name** | 保留当前项目 | 项目名称不变，始终使用 ours |
| **version** | 保留当前项目 | 版本号由项目维护，始终使用 ours |
| **dependencies** | 合并（优先 upstream） | 包含所有依赖，相同依赖以 upstream 为主 |
| **devDependencies** | 合并（优先 upstream） | 包含所有依赖，相同依赖以 upstream 为主 |
| **peerDependencies** | 合并（优先 upstream） | 包含所有依赖，相同依赖以 upstream 为主 |
| **scripts** | 使用 upstream | 构建脚本、开发脚本等使用 upstream |
| **其他字段** | 使用 upstream | description、config、engines 等 |

**合并规则说明**：

1. **name 和 version**: 始终保留当前项目的值，确保项目标识不变
2. **依赖项合并**:
   - 包含 upstream 和 origin 的所有依赖
   - 相同依赖优先使用 upstream 的版本
   - 保留当前项目独有的依赖
3. **其他字段**: 完全使用 upstream 的值

### 其他文件处理策略

| 文件类型 | 处理策略 | 说明 |
|---------|---------|------|
| **pnpm-lock.yaml** | 自动：重新生成 | 删除后运行 pnpm install |
| **代码文件** | 手动：用户处理 | 需要人工判断逻辑冲突 |

## 使用示例

### 示例 1: 无冲突的平滑同步

```bash
# 1. 前置检查
✓ 当前分支: master
✓ 工作区干净
✓ upstream remote 存在

# 2. 拉取更新
$ git pull upstream master --no-edit
From https://github.com/upstream/repo
 * branch            master     -> FETCH_HEAD
Updating abc1234..def5678
Fast-forward
 src/index.ts | 10 +++++-----
 1 file changed, 5 insertions(+), 5 deletions(-)

# 3. 检查冲突
✓ 无冲突

# 4. 完成同步
同步摘要：
- 更新提交数: 5
- 更新文件数: 1
- 冲突文件数: 0

是否推送到 origin/master? [y/N] y
✓ 已推送到 origin/master
```

### 示例 2: 依赖项冲突（全自动处理）

```bash
# 1. 前置检查
✓ 当前分支: master
✓ 工作区干净
✓ upstream remote 存在

# 2. 拉取更新
$ git pull upstream master --no-edit
CONFLICT (content): Merge conflict in package.json
Automatic merge failed; fix conflicts and then commit the result.

# 3. 处理冲突
正在检测合并状态...

正在读取 package.json...

合并策略:
  - name: 保留当前项目
  - version: 保留当前项目
  - dependencies/devDependencies/peerDependencies: 合并（优先 upstream）
  - 其他字段: 使用 upstream

依赖项变更详情:

  dependencies:
    + 添加 1 个依赖 (from upstream)
      + pinia: ^2.0.0
    - 保留 2 个独有依赖 (from ours)
      - vue-router: ^4.0.0
      - axios: ^1.0.0
    ↻ 更新 1 个依赖 (to upstream)
      ↻ vue: ^3.0.0 → ^3.1.0

✓ package.json 已合并完成

合并摘要:
  - name: my-project (保留当前项目)
  - version: 1.0.0 (保留当前项目)
  - dependencies: 4 个
  - devDependencies: 3 个
  - 其他字段: 使用 upstream

# 4. 完成同步
$ git add package.json

同步摘要：
- 更新提交数: 3
- 冲突文件数: 1
  - package.json (已自动解决：name/version 保留 + 依赖项合并 + 其他字段使用 upstream)

是否推送到 origin/master? [y/N] n
✓ 同步完成，未推送到远程
```

### 示例 3: 完整的 package.json 合并示例

**合并前的文件**：

```json
// 当前项目 {
  "name": "my-project",
  "version": "1.0.0",
  "scripts": {
    "dev": "vite",
    "build": "vite build"
  },
  "dependencies": {
    "vue": "^3.0.0",
    "vue-router": "^4.0.0",
    "axios": "^1.0.0"
  },
  "devDependencies": {
    "vite": "^4.0.0",
    "eslint": "^8.0.0"
  }
}

// upstream (theirs)
{
  "name": "upstream-project",
  "version": "2.0.0",
  "scripts": {
    "dev": "vite --host",
    "build": "vite build --mode production",
    "test": "vitest"
  },
  "dependencies": {
    "vue": "^3.1.0",
    "pinia": "^2.0.0"
  },
  "devDependencies": {
    "vite": "^5.0.0",
    "typescript": "^5.0.0"
  }
}
```

**合并后的文件**：

```json
{
  "name": "my-project",              // ✅ 保留当前项目
  "version": "1.0.0",                // ✅ 保留当前项目
  "scripts": {                       // ✅ 使用 upstream
    "dev": "vite --host",
    "build": "vite build --mode production",
    "test": "vitest"
  },
  "dependencies": {                  // ✅ 合并依赖项
    "vue": "^3.1.0",                 // ↻ 更新到 upstream
    "vue-router": "^4.0.0",          // - 保留当前项目独有
    "axios": "^1.0.0",               // - 保留当前项目独有
    "pinia": "^2.0.0"                // + 添加 upstream 独有
  },
  "devDependencies": {               // ✅ 合并依赖项
    "vite": "^5.0.0",                // ↻ 更新到 upstream
    "eslint": "^8.0.0",              // - 保留当前项目独有
    "typescript": "^5.0.0"           // + 添加 upstream 独有
  }
}
```

**合并摘要**：
- ✅ name: my-project（保留当前项目）
- ✅ version: 1.0.0（保留当前项目）
- ✅ dependencies: 4 个（1 个更新 + 2 个保留 + 1 个添加）
- ✅ devDependencies: 3 个（1 个更新 + 1 个保留 + 1 个添加）
- ✅ scripts: 使用 upstream（包含新增的 test 脚本）

### 示例 4: 包含代码冲突（需手动处理）

```bash
# 1-2. (前置检查和拉取同上)

# 3. 处理冲突
检测到冲突文件：
- package.json
- src/config.ts

正在处理 package.json...
✓ package.json 已合并完成

合并摘要:
  - name: my-project (保留当前项目)
  - version: 1.0.0 (保留当前项目)
  - dependencies: 4 个
  - devDependencies: 3 个
  - 其他字段: 使用 upstream

检测到以下文件无法自动处理：
- src/config.ts

请手动解决这些冲突：
1. 使用编辑器打开文件
2. 搜索 <<<<<<< 标记
3. 选择保留的内容
4. 删除冲突标记
5. 完成后输入 'done' 继续

等待冲突解决... (输入 'done' 继续)
> done

✓ 已暂存所有更改

同步摘要：
- 更新提交数: 2
- 冲突文件数: 2
  - package.json (已自动解决)
  - src/config.ts (已手动解决)

是否推送到 origin/master? [y/N]
```

## 错误处理

### 错误 1: 不在 master 分支

```
✗ 当前分支: feature/new-feature
✗ 必须在 master 分支上执行此操作

请切换到 master 分支：
$ git checkout master
```

**处理方式**: 不执行合并，提示用户切换分支

### 错误 2: 工作区不干净

```
✗ 工作区有未提交的更改：
- M src/index.ts
- ?? temp.txt

请先提交或暂存更改：
$ git status
$ git add .
$ git commit -m "保存当前工作"
```

**处理方式**: 不执行合并，提示用户先提交更改

### 错误 3: upstream remote 不存在

```
✗ 未找到 upstream remote

请先添加 upstream：
$ git remote add upstream https://github.com/original/repo.git
```

**处理方式**: 不执行合并，提示用户添加 remote

### 错误 4: 合并失败

```
✗ 合并过程中出现错误

当前状态：MERGING
建议操作：
1. 查看冲突文件: git status
2. 手动解决冲突
3. 提交更改: git commit
4. 或取消合并: git merge --abort
```

**处理方式**: 保留失败状态，提供恢复建议

### 错误 5: 脚本执行失败

```
✗ package.json 冲突解决脚本执行失败

错误原因: 文件格式不正确

建议操作：
1. 手动编辑 package.json
2. 删除冲突标记 (<<<<<<<, =======, >>>>>>>)
3. 保存文件
4. 运行: git add package.json
```

**处理方式**: 不中断流程，提示用户手动处理

## 常见问题

### Q1: 如何回滚到合并前的状态？

```bash
# 查看操作历史
git reflog

# 回滚到合并前
git reset --hard HEAD@{1}

# 或者取消正在进行的合并
git merge --abort
```

### Q2: 如果 upstream remote 配置错误怎么办？

```bash
# 查看当前 remote
git remote -v

# 更新 upstream URL
git remote set-url upstream https://github.com/correct/repo.git

# 或删除重新添加
git remote remove upstream
git remote add upstream https://github.com/correct/repo.git
```

### Q3: package.json 冲突解决脚本依赖什么？

- **运行环境**: Node.js（项目已有）
- **依赖包**: 无（仅使用 Node.js 内置模块）
- **兼容性**: Windows/Mac/Linux 跨平台

### Q4: 为什么不自动处理所有冲突？

- 代码逻辑冲突需要人工判断
- 项目配置可能包含特殊定制
- 避免自动合并导致业务逻辑错误
- 保留用户对代码的完全控制

### Q5: 可以同步其他分支吗？

当前版本仅支持 `master` 分支。如需同步其他分支（如 `develop`），请手动执行：

```bash
git checkout develop
git pull upstream develop
```

## 最佳实践

### 1. 定期同步

建议每周或每次重大更新前同步 upstream：

```bash
# 建立定期同步习惯
# 每周一同步
0 9 * * 1 cd /path/to/repo && git pull upstream master
```

### 2. 提交前检查

同步后推送前，务必检查：

```bash
# 查看更改
git log HEAD@{1}..HEAD
git diff HEAD@{1} HEAD

# 运行测试
pnpm test

# 本地验证
pnpm dev
```

### 3. 保持工作区干净

同步前确保工作区干净：

```bash
# 保存当前工作
git stash

# 同步 upstream
# ... 执行同步流程 ...

# 恢复工作
git stash pop
```

### 4. 检查 package.json

同步后检查 `package.json` 中的关键配置：

- `scripts` 命令是否符合预期
- `config` 配置是否正确
- `engines` 版本要求是否兼容

### 5. 团队协作

在团队中推广此 Skill：

- 统一上游同步流程
- 减少手动操作错误
- 提高协作效率

## 技术细节

### Git 命令说明

- `git pull upstream master --no-edit`: 拉取并合并，不自动生成提交信息
- `git status --porcelain`: 获取简洁的状态输出
- `git merge --abort`: 取消正在进行的合并
- `git reflog`: 查看操作历史，用于回滚

### Node.js 脚本说明

`resolve-package-conflicts.js` 脚本：

- **输入**: 包含冲突标记的 `package.json`
- **输出**: 合并后的 `package.json`
- **逻辑**: 
  - 解析 Git 冲突标记
  - 分类依赖项和其他字段
  - 自动合并依赖项
  - 询问用户处理其他字段
- **格式**: 2 空格缩进，保留换行符

### pnpm-lock.yaml 处理说明

重新生成 lock 文件：

```bash
pnpm install --frozen-lockfile=false
```

- `--frozen-lockfile=false`: 允许更新 lock 文件
- 确保依赖版本与 `package.json` 一致
- 保持依赖树的确定性

## 故障排除

### 问题 1: 脚本权限错误

```bash
# Windows: 无需特殊处理
# Mac/Linux: 添加执行权限
chmod +x .agents/skills/sync-upstream-code/scripts/resolve-package-conflicts.js
```

### 问题 2: Node.js 版本不兼容

```bash
# 检查 Node.js 版本
node --version

# 要求: Node.js >= 14.0.0
```

### 问题 3: pnpm 命令不存在

```bash
# 安装 pnpm
npm install -g pnpm

# 或使用 corepack
corepack enable
corepack prepare pnpm@latest --activate
```

### 问题 4: Git 配置问题

```bash
# 确保 Git 配置正确
git config user.name
git config user.email

# 如果使用 GPG 签名
git config commit.gpgsign
```

---

**最后更新**: 2026-03-09
**版本**: 1.0.0
