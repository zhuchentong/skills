# Agent Coding Guidelines

## 📂 文件加载规则

遇到 `@` 引用时，**必须**使用 Read 工具按以下规则加载：

### 自动加载规则（强制性）

以下文件在**任何任务开始前**必须自动加载，因为它们包含强制性约束：

@.agents-context/07-reference/04.ref-constraints.md
@.agents-context/03-coding-standards/04.std-naming.md
@.agents-context/03-coding-standards/05.std-vue.md
@.agents-context/03-coding-standards/01.std-code-style.md

### 按需加载规则（场景触发）

以下文件**仅在相关任务时**加载：

**页面开发**：
@.agents-context/04-development-patterns/01.dev-page-creation.md

**组件开发**：
@.agents-context/04-development-patterns/02.dev-component-patterns.md

**API 集成**：
@.agents-context/04-development-patterns/04.dev-api-integration.md

**状态管理**：
@.agents-context/04-development-patterns/03.dev-state-management.md

## ⚠️ 核心约束摘要

> 以下内容已通过 `@` 引用自动加载，此处仅作快速参考

- **包管理器**: 必须使用 {PACKAGE_MANAGER} {PACKAGE_MANAGER_VERSION}
- **Node 版本**: 需要 Node.js {NODE_VERSION}
- **uni-app 版本**: {UNIAPP_VERSION}
- **Vue 版本**: {VUE_VERSION}
- **提交前检查**: 必须运行 `{LINT_COMMAND}`
- **目标平台**: {TARGET_PLATFORMS}
- **UI 组件库**: {UI_LIBRARY}

## 🔑 核心编码实践

> 以下规范已通过 `@` 引用自动加载，此处仅作快速参考

- **页面命名**: 使用 kebab-case（如 `user-list.vue`）
- **组件命名**: 使用 PascalCase（如 `UserCard`）
- **文件命名**: 使用 kebab-case（如 `user-list.vue`）
- **变量命名**: 使用 camelCase（如 `const userName = 'John'`）
- **API 调用**: 使用 `uni.request()` 或封装的请求方法
- **路由跳转**: 使用 `uni.navigateTo()` 等 API
- **数据存储**: 使用 `uni.setStorage()` 或 Vuex/Pinia
- **条件编译**: 使用 `#ifdef` / `#ifndef` 进行平台差异化处理
- **注释规范**: 必须使用中文
- **禁止事项**: 禁止使用 `any` 类型、尾随空格、省略文件末尾空行、使用浏览器特有 API

## 📚 参考文档索引

> 以下文档可通过 Read 工具手动加载

### 📦 项目概览

- [架构设计](.agents-context/01-project-overview/01.ref-architecture.md) - uni-app 架构和跨平台特性
- [环境要求](.agents-context/01-project-overview/02.ref-environment.md) - Node.js 和包管理器版本

### ⌨️ 命令参考

- [开发命令](.agents-context/02-commands-reference/01.cmd-dev.md) - 开发服务器和多端调试
- [构建命令](.agents-context/02-commands-reference/02.cmd-build.md) - 多端构建和发布
- [代码质量](.agents-context/02-commands-reference/03.cmd-lint.md) - 类型检查和代码检查
- [其他命令](.agents-context/02-commands-reference/04.cmd-other.md) - 其他常用命令
- [环境变量](.agents-context/02-commands-reference/05.cmd-environment.md) - 环境变量配置

### 📝 编码规范

- [代码风格](.agents-context/03-coding-standards/01.std-code-style.md) - 格式化、注释、换行符
- [导入规范](.agents-context/03-coding-standards/02.std-imports.md) - 导入顺序和组织
- [TypeScript](.agents-context/03-coding-standards/03.std-typescript.md) - TypeScript 使用规范
- [命名约定](.agents-context/03-coding-standards/04.std-naming.md) - 文件和变量命名规范
- [Vue 组件规范](.agents-context/03-coding-standards/05.std-vue.md) - Vue 组件开发规范
- [UI 组件库](.agents-context/03-coding-standards/11.std-component-library.md) - {UI_LIBRARY_NAME} 组件使用规范

### 🎨 开发模式

- [页面创建](.agents-context/04-development-patterns/01.dev-page-creation.md) - 创建新页面
- [组件开发](.agents-context/04-development-patterns/02.dev-component-patterns.md) - 组件开发模式
- [状态管理](.agents-context/04-development-patterns/03.dev-state-management.md) - 状态管理模式
- [API 集成](.agents-context/04-development-patterns/04.dev-api-integration.md) - API 调用模式

### 🧪 测试指南

- [测试指南](.agents-context/05-testing-guide/README.md) - 测试策略和最佳实践

### 🔄 工作流程

- [开发流程](.agents-context/06-workflows/01.flow-development.md) - 日常开发工作流
- [提交流程](.agents-context/06-workflows/04.flow-commit.md) - Git 提交规范

### 📖 参考文档

- [组件库](.agents-context/07-reference/01.ref-component-library.md) - {UI_LIBRARY_NAME} 使用指南
- [项目结构](.agents-context/07-reference/03.ref-project-structure.md) - 目录结构说明
- [重要约束](.agents-context/07-reference/04.ref-constraints.md) - 强制性约束（已自动加载）

## 💡 常见任务

### 开发指南

- [创建新页面](.agents-context/04-development-patterns/01.dev-page-creation.md)
- [创建新组件](.agents-context/04-development-patterns/02.dev-component-patterns.md)
- [集成 API](.agents-context/04-development-patterns/04.dev-api-integration.md)
- [状态管理](.agents-context/04-development-patterns/03.dev-state-management.md)

## 🚀 uni-app 特性

### 跨平台 API

uni-app 提供统一的跨平台 API：

```javascript
// 网络请求
uni.request({
  url: 'https://api.example.com/data',
  success: (res) => {
    console.log(res.data)
  }
})

// 路由跳转
uni.navigateTo({
  url: '/pages/user/detail?id=123'
})

// 数据存储
uni.setStorage({
  key: 'token',
  data: 'xxx'
})

// 获取用户信息
uni.getUserInfo({
  success: (res) => {
    console.log(res.userInfo)
  }
})
```

### 条件编译

使用条件编译实现平台差异化：

```vue
<template>
  <view>
    <!-- #ifdef MP-WEIXIN -->
    <text>仅微信小程序显示</text>
    <!-- #endif -->
    
    <!-- #ifdef H5 -->
    <text>仅 H5 显示</text>
    <!-- #endif -->
    
    <!-- #ifndef MP-ALIPAY -->
    <text>除支付宝小程序外都显示</text>
    <!-- #endif -->
  </view>
</template>

<script>
export default {
  onLoad() {
    // #ifdef MP-WEIXIN
    console.log('微信小程序平台')
    // #endif
  }
}
</script>
```

### 样式单位

使用 rpx 作为响应式单位：

```css
.container {
  width: 750rpx;  /* 全屏宽度 */
  padding: 20rpx;
  font-size: 28rpx;
}
```

### 页面生命周期

```javascript
export default {
  onLoad(options) {
    // 页面加载
    console.log(options.id)
  },
  onShow() {
    // 页面显示
  },
  onReady() {
    // 页面初次渲染完成
  },
  onHide() {
    // 页面隐藏
  },
  onUnload() {
    // 页面卸载
  }
}
```

### 多端适配

- **使用 rpx 单位**: 自动适配不同屏幕尺寸
- **条件编译**: 处理平台差异
- **避免浏览器特有 API**: 不要使用 window、document 等
- **测试多端**: 在不同平台测试兼容性

---

**最后更新**: {DATE}
