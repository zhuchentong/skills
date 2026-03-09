# uni-app 项目模板

本文档提供 uni-app 项目的文档生成指南。uni-app 是基于 Vue.js 的跨平台开发框架，一套代码可发布到多端。

## 项目特征识别

### 关键文件

| 文件 | 说明 | 检测内容 |
|------|------|----------|
| `manifest.json` | 应用配置 | uni-app 配置 |
| `pages.json` | 页面配置 | 页面路由和样式 |
| `@dcloudio/vite-plugin-uni` | 构建插件 | uni-app 依赖 |

### uni-app 检测

**特征**:
- `@dcloudio/vite-plugin-uni` 或 `@dcloudio/webpack-uni-pages-loader`
- `manifest.json` 和 `pages.json` 配置
- `uni.scss` 全局样式文件
- 使用 `uni.*` API

## 核心功能

### 跨平台特性

- **一套代码，多端发布**: 支持微信小程序、App、H5 等多端
- **Vue 语法**: 基于 Vue.js，使用熟悉的 Vue 语法
- **条件编译**: 通过 `#ifdef` 实现平台差异化
- **统一 API**: `uni.*` API 跨平台兼容

### 目录结构

```
uniapp-project/
├── src/
│   ├── pages/         # 页面
│   ├── components/    # 组件
│   ├── static/        # 静态资源
│   ├── api/          # API 接口
│   ├── utils/        # 工具函数
│   ├── store/        # 状态管理
│   ├── App.vue       # 应用入口
│   ├── main.js       # 主入口
│   ├── manifest.json # 应用配置
│   ├── pages.json    # 页面配置
│   └── uni.scss      # 全局样式
└── dist/             # 打包输出
```

### 配置文件

#### manifest.json

```json
{
  "name": "应用名称",
  "appid": "__UNI__XXXXXX",
  "versionName": "1.0.0",
  "mp-weixin": {
    "appid": "wx1234567890"
  }
}
```

#### pages.json

```json
{
  "pages": [
    {
      "path": "pages/index/index",
      "style": {
        "navigationBarTitleText": "首页"
      }
    }
  ]
}
```

## 开发模式

### 页面开发

```vue
<template>
  <view class="container">
    <text>{{ message }}</text>
  </view>
</template>

<script>
export default {
  data() {
    return {
      message: 'Hello uni-app'
    }
  },
  onLoad() {
    console.log('页面加载')
  }
}
</script>

<style scoped>
.container {
  padding: 20rpx;
}
</style>
```

### API 调用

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
```

### 条件编译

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

## 最佳实践

### 性能优化

- 避免频繁调用 `setData`
- 使用虚拟列表处理长列表
- 图片懒加载
- 分包加载

### 多端适配

- 使用 rpx 单位（响应式像素）
- 使用条件编译处理平台差异
- 测试多端兼容性

### 代码规范

- 页面使用 kebab-case 命名
- 组件使用 PascalCase 命名
- 使用统一的 API 封装
- 避免使用浏览器特有 API

## 检查清单

- [ ] 识别 uni-app 版本
- [ ] 识别目标平台
- [ ] 包含条件编译说明
- [ ] 包含多端适配指南
- [ ] 包含性能优化建议
