# Popover 气泡卡片

点击/鼠标移入元素，弹出气泡式的卡片浮层。

## 何时使用

与 `Tooltip` 相比，`Popover` 可以承载更复杂的内容及交互，可以对内容进行样式的自定义。

## 代码示例

### 基础用法

基础的触发式气泡卡片。

```vue
<template>
  <a-popover content="这是内容">
    <a-button>鼠标移入</a-button>
  </a-popover>
</template>
```

### 触发方式

支持 `hover`、`click`、`focus` 触发方式。

```vue
<template>
  <a-space>
    <a-popover trigger="hover" content="悬停触发">
      <a-button>悬停触发</a-button>
    </a-popover>

    <a-popover trigger="click" content="点击触发">
      <a-button>点击触发</a-button>
    </a-popover>

    <a-popover trigger="focus" content="聚焦触发">
      <a-input placeholder="聚焦触发" />
    </a-popover>
  </a-space>
</template>
```

### 位置

支持 12 个不同的方位。

```vue
<template>
  <div class="popover-demo">
    <div class="row">
      <a-popover position="tl" content="Top Left">
        <a-button>TL</a-button>
      </a-popover>
      <a-popover position="top" content="Top">
        <a-button>Top</a-button>
      </a-popover>
      <a-popover position="tr" content="Top Right">
        <a-button>TR</a-button>
      </a-popover>
    </div>
    <div class="row">
      <a-popover position="lt" content="Left Top">
        <a-button>LT</a-button>
      </a-popover>
      <a-popover position="rt" content="Right Top">
        <a-button>RT</a-button>
      </a-popover>
    </div>
    <div class="row">
      <a-popover position="left" content="Left">
        <a-button>Left</a-button>
      </a-popover>
      <a-popover position="right" content="Right">
        <a-button>Right</a-button>
      </a-popover>
    </div>
    <div class="row">
      <a-popover position="lb" content="Left Bottom">
        <a-button>LB</a-button>
      </a-popover>
      <a-popover position="rb" content="Right Bottom">
        <a-button>RB</a-button>
      </a-popover>
    </div>
    <div class="row">
      <a-popover position="bl" content="Bottom Left">
        <a-button>BL</a-button>
      </a-popover>
      <a-popover position="bottom" content="Bottom">
        <a-button>Bottom</a-button>
      </a-popover>
      <a-popover position="br" content="Bottom Right">
        <a-button>BR</a-button>
      </a-popover>
    </div>
  </div>
</template>

<style scoped>
.popover-demo {
  display: flex;
  flex-direction: column;
  gap: 16px;
  align-items: center;
}

.row {
  display: flex;
  gap: 16px;
}
</style>
```

### 标题和内容

使用 `title` 和 `content` 属性，或使用插槽。

```vue
<template>
  <a-space>
    <!-- 使用属性 -->
    <a-popover title="标题" content="这是内容">
      <a-button>属性方式</a-button>
    </a-popover>

    <!-- 使用插槽 -->
    <a-popover>
      <a-button>插槽方式</a-button>
      <template #title>
        <span style="color: rgb(var(--primary-6))">自定义标题</span>
      </template>
      <template #content>
        <div>
          <p>第一行内容</p>
          <p>第二行内容</p>
        </div>
      </template>
    </a-popover>
  </a-space>
</template>
```

### 复杂内容

展示更复杂的内容和交互。

```vue
<template>
  <a-popover trigger="click" position="bottom">
    <a-button>复杂内容</a-button>
    <template #content>
      <div style="width: 300px;">
        <a-form :model="form" layout="vertical" size="small">
          <a-form-item label="名称">
            <a-input v-model="form.name" />
          </a-form-item>
          <a-form-item label="类型">
            <a-select v-model="form.type">
              <a-option value="1">类型 1</a-option>
              <a-option value="2">类型 2</a-option>
            </a-select>
          </a-form-item>
          <a-form-item>
            <a-space>
              <a-button type="primary" size="small">确定</a-button>
              <a-button size="small">取消</a-button>
            </a-space>
          </a-form-item>
        </a-form>
      </div>
    </template>
  </a-popover>
</template>

<script setup lang="ts">
const form = reactive({
  name: '',
  type: '1',
})
</script>
```

### 用户信息卡片

展示用户信息的气泡卡片。

```vue
<template>
  <a-popover position="bottom" trigger="click">
    <a-avatar :style="{ backgroundColor: '#3370ff', cursor: 'pointer' }">
      <i class="icon-park-outline:user" />
    </a-avatar>
    <template #content>
      <div class="user-card">
        <a-avatar :size="48" :style="{ backgroundColor: '#3370ff' }">
          <i class="icon-park-outline:user" />
        </a-avatar>
        <div class="user-info">
          <div class="user-name">张三</div>
          <div class="user-email">zhangsan@example.com</div>
        </div>
        <a-divider />
        <a-space direction="vertical" fill>
          <a-button type="text" long>
            <template #icon><i class="icon-park-outline:user" /></template>
            个人中心
          </a-button>
          <a-button type="text" long status="danger">
            <template #icon><i class="icon-park-outline:logout" /></template>
            退出登录
          </a-button>
        </a-space>
      </div>
    </template>
  </a-popover>
</template>

<style scoped>
.user-card {
  width: 200px;
  text-align: center;
  padding: 8px 0;
}

.user-info {
  margin-top: 8px;
}

.user-name {
  font-weight: 500;
  font-size: 14px;
}

.user-email {
  color: var(--color-text-3);
  font-size: 12px;
  margin-top: 2px;
}
</style>
```

### 嵌套操作

在气泡卡片中嵌套确认操作。

```vue
<template>
  <a-popover trigger="click">
    <a-button status="danger">删除</a-button>
    <template #content>
      <div class="confirm-popover">
        <p>确定要删除此项吗？</p>
        <a-space>
          <a-button size="small" @click="handleCancel">取消</a-button>
          <a-button type="primary" size="small" status="danger" @click="handleConfirm">
            确定
          </a-button>
        </a-space>
      </div>
    </template>
  </a-popover>
</template>

<script setup lang="ts">
let visible = $ref(false)

function handleCancel() {
  visible = false
}

function handleConfirm() {
  visible = false
  // 执行删除操作
}
</script>

<style scoped>
.confirm-popover {
  text-align: center;
}
</style>
```

## API

### Popover Props

| 参数 | 说明 | 类型 | 默认值 |
|------|------|------|--------|
| popup-visible / v-model:popup-visible | 是否显示气泡 | `boolean` | `-` |
| default-popup-visible | 默认是否显示气泡 | `boolean` | `false` |
| title | 标题 | `string` | `-` |
| content | 内容 | `string` | `-` |
| trigger | 触发方式 | `'hover' \| 'click' \| 'focus' \| ('hover' \| 'click' \| 'focus')[]` | `'hover'` |
| position | 弹出位置 | `'top' \| 'tl' \| 'tr' \| 'bottom' \| 'bl' \| 'br' \| 'left' \| 'lt' \| 'lb' \| 'right' \| 'rt' \| 'rb'` | `'top'` |
| disabled | 是否禁用 | `boolean` | `false` |
| popup-container | 弹出层挂载的容器 | `string \| HTMLElement` | `-` |
| show-arrow | 是否显示箭头 | `boolean` | `true` |
| popup-class | 弹出层类名 | `string \| array \| object` | `-` |
| popup-style | 弹出层样式 | `string \| array \| object` | `-` |
| content-class | 内容类名 | `string \| array \| object` | `-` |
| content-style | 内容样式 | `string \| array \| object` | `-` |
| arrow-class | 箭头类名 | `string \| array \| object` | `-` |
| arrow-style | 箭头样式 | `string \| array \| object` | `-` |

### Popover Events

| 事件名 | 说明 | 回调参数 |
|--------|------|----------|
| popup-visible-change | 显示状态改变时触发 | visible: `boolean` |

### Popover Slots

| 插槽名 | 说明 | 参数 |
|--------|------|------|
| title | 标题 | - |
| content | 内容 | - |
| default | 触发元素 | - |

## 最佳实践

### 1. 何时使用 Popover vs Tooltip

```vue
<!-- ✅ Tooltip：简单的文本提示 -->
<a-tooltip content="这是一个提示">
  <a-button>按钮</a-button>
</a-tooltip>

<!-- ✅ Popover：复杂内容和交互 -->
<a-popover>
  <a-button>按钮</a-button>
  <template #content>
    <a-form>
      <!-- 表单内容 -->
    </a-form>
  </template>
</a-popover>
```

### 2. 合理的内容宽度

```vue
<!-- ✅ 推荐：设置合适的宽度 -->
<a-popover>
  <a-button>按钮</a-button>
  <template #content>
    <div style="width: 300px;">
      <!-- 内容 -->
    </div>
  </template>
</a-popover>

<!-- ❌ 不推荐：内容过宽 -->
<a-popover>
  <a-button>按钮</a-button>
  <template #content>
    <div style="width: 800px;">
      <!-- 内容 -->
    </div>
  </template>
</a-popover>
```

### 3. 适当的触发方式

```vue
<!-- ✅ 查看/展示：使用 hover -->
<a-popover trigger="hover" title="详情">
  <a-button type="text">
    <i class="icon-park-outline:eye" />
  </a-button>
  <template #content>
    <!-- 查看内容 -->
  </template>
</a-popover>

<!-- ✅ 操作/交互：使用 click -->
<a-popover trigger="click" title="编辑">
  <a-button type="text">
    <i class="icon-park-outline:edit" />
  </a-button>
  <template #content>
    <a-form>
      <!-- 编辑表单 -->
    </a-form>
  </template>
</a-popover>
```

### 4. 控制关闭时机

```vue
<script setup lang="ts">
let visible = $ref(false)

function handleSubmit() {
  // 提交逻辑
  visible = false // 提交后关闭
}

function handleCancel() {
  visible = false // 取消时关闭
}
</script>

<template>
  <a-popover v-model:popup-visible="visible" trigger="click">
    <a-button>操作</a-button>
    <template #content>
      <div style="width: 200px;">
        <p>确定执行操作？</p>
        <a-space>
          <a-button size="small" @click="handleCancel">取消</a-button>
          <a-button type="primary" size="small" @click="handleSubmit">确定</a-button>
        </a-space>
      </div>
    </template>
  </a-popover>
</template>
```

## 常见问题

### 1. 如何手动控制显示/隐藏？

```vue
<script setup lang="ts">
let visible = $ref(false)

function showPopover() {
  visible = true
}

function hidePopover() {
  visible = false
}
</script>

<template>
  <a-space>
    <a-button @click="showPopover">显示</a-button>
    <a-button @click="hidePopover">隐藏</a-button>
    <a-popover v-model:popup-visible="visible" content="内容">
      <a-button>目标元素</a-button>
    </a-popover>
  </a-space>
</template>
```

### 2. Popover 内容中点击不会关闭？

```vue
<script setup lang="ts">
let visible = $ref(false)
</script>

<template>
  <a-popover v-model:popup-visible="visible" trigger="click">
    <a-button>点击</a-button>
    <template #content>
      <div @click.stop>
        <!-- 阻止事件冒泡 -->
        <a-button @click="visible = false">关闭</a-button>
      </div>
    </template>
  </a-popover>
</template>
```

### 3. 如何在 Popover 中使用表单？

```vue
<script setup lang="ts">
import { Form } from '@arco-design/web-vue'

const form = reactive({
  name: '',
  email: '',
})

const formRef = ref<InstanceType<typeof Form>>()

let visible = $ref(false)

async function handleSubmit() {
  try {
    await formRef.value?.validate()
    // 提交逻辑
    visible = false
  }
  catch (error) {
    // 验证失败
  }
}
</script>

<template>
  <a-popover v-model:popup-visible="visible" trigger="click" position="bottom">
    <a-button>编辑</a-button>
    <template #content>
      <div style="width: 300px;">
        <a-form ref="formRef" :model="form" layout="vertical" size="small">
          <a-form-item field="name" label="名称" :rules="[{ required: true, message: '请输入名称' }]">
            <a-input v-model="form.name" />
          </a-form-item>
          <a-form-item field="email" label="邮箱" :rules="[{ required: true, message: '请输入邮箱' }]">
            <a-input v-model="form.email" />
          </a-form-item>
          <a-form-item>
            <a-space>
              <a-button type="primary" size="small" @click="handleSubmit">保存</a-button>
              <a-button size="small" @click="visible = false">取消</a-button>
            </a-space>
          </a-form-item>
        </a-form>
      </div>
    </template>
  </a-popover>
</template>
```

### 4. Popover 被遮挡怎么办？

设置 `popup-container` 挂载到 body：

```vue
<template>
  <a-popover content="内容" popup-container="body">
    <a-button>按钮</a-button>
  </a-popover>
</template>
```

## 与其他组件的配合

### 配合表格使用

```vue
<template>
  <a-table :data="data">
    <template #operation="{ record }">
      <a-popover trigger="click" position="left">
        <a-button type="text" size="small">
          <template #icon><i class="icon-park-outline:more" /></template>
        </a-button>
        <template #content>
          <a-space direction="vertical">
            <a-button type="text" long @click="handleEdit(record)">编辑</a-button>
            <a-button type="text" long status="danger" @click="handleDelete(record)">删除</a-button>
          </a-space>
        </template>
      </a-popover>
    </template>
  </a-table>
</template>
```

### 配合头像使用

```vue
<template>
  <a-popover trigger="hover" position="bottom">
    <a-avatar :style="{ cursor: 'pointer' }">
      <i class="icon-park-outline:user" />
    </a-avatar>
    <template #content>
      <div style="text-align: center; min-width: 150px;">
        <div style="font-weight: 500;">张三</div>
        <div style="color: var(--color-text-3); font-size: 12px;">技术部</div>
      </div>
    </template>
  </a-popover>
</template>
```
