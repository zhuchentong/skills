# Mention 提及组件

Mention 组件用于在输入中提及用户或其他内容，常用于评论、消息等场景。

## 目录

- [基础用法](#基础用法)
- [数据配置](#数据配置)
- [自定义渲染](#自定义渲染)
- [最佳实践](#最佳实践)

## 基础用法

### 简单提及

```vue
<template>
  <a-mention
    v-model="value"
    :data="users"
    placeholder="输入 @ 提及用户"
    @search="handleSearch"
  />
</template>

<script setup lang="ts">
const value = ref('')
const users = ref([
  { value: 'zhangsan', label: '张三' },
  { value: 'lisi', label: '李四' },
  { value: 'wangwu', label: '王五' }
])

const handleSearch = (value: string) => {
  console.log('搜索:', value)
}
</script>
```

### 带头像的提及

```vue
<template>
  <a-mention
    v-model="value"
    :data="users"
    placeholder="输入 @ 提及用户"
  >
    <template #option="{ data }">
      <a-space>
        <a-avatar :size="24">{{ data.label.charAt(0) }}</a-avatar>
        <span>{{ data.label }}</span>
      </a-space>
    </template>
  </a-mention>
</template>

<script setup lang="ts">
const value = ref('')
const users = ref([
  { value: 'zhangsan', label: '张三' },
  { value: 'lisi', label: '李四' }
])
</script>
```

### 指定触发字符

```vue
<template>
  <a-mention
    v-model="value"
    :data="users"
    :prefix="'@'"
    placeholder="输入 @ 提及用户"
  />
</template>
```

### 多个触发字符

```vue
<template>
  <a-mention
    v-model="value"
    :data="items"
    :prefix="['@', '#']"
    placeholder="输入 @ 提及用户，# 提及话题"
  />
</template>
```

## 数据配置

### 基础数据

```vue
<template>
  <a-mention v-model="value" :data="options" placeholder="输入 @" />
</template>

<script setup lang="ts">
const value = ref('')
const options = ref([
  { value: 'vue', label: 'Vue' },
  { value: 'react', label: 'React' },
  { value: 'angular', label: 'Angular' }
])
</script>
```

### 动态数据

```vue
<template>
  <a-mention
    v-model="value"
    :data="filteredUsers"
    placeholder="输入 @ 搜索用户"
    @search="handleSearch"
  />
</template>

<script setup lang="ts">
const value = ref('')
const allUsers = ref([
  { value: 'zhangsan', label: '张三' },
  { value: 'lisi', label: '李四' },
  { value: 'wangwu', label: '王五' }
])
const filteredUsers = ref(allUsers.value)

const handleSearch = (searchValue: string) => {
  if (!searchValue) {
    filteredUsers.value = allUsers.value
    return
  }
  
  filteredUsers.value = allUsers.value.filter(user =>
    user.label.includes(searchValue) || user.value.includes(searchValue)
  )
}
</script>
```

### 异步搜索

```vue
<template>
  <a-mention
    v-model="value"
    :data="users"
    placeholder="输入 @ 搜索用户"
    @search="handleSearch"
  />
</template>

<script setup lang="ts">
import { debounce } from 'radashi'

const value = ref('')
const users = ref([])

const handleSearch = debounce(async (searchValue: string) => {
  if (!searchValue) {
    users.value = []
    return
  }
  
  // 模拟 API 请求
  users.value = await searchUsers(searchValue)
}, 300)

const searchUsers = async (keyword: string) => {
  return [
    { value: 'user1', label: `用户1 (${keyword})` },
    { value: 'user2', label: `用户2 (${keyword})` }
  ]
}
</script>
```

## 自定义渲染

### 自定义选项

```vue
<template>
  <a-mention
    v-model="value"
    :data="users"
    placeholder="输入 @"
  >
    <template #option="{ data }">
      <div class="mention-option">
        <a-avatar :size="24" :style="{ backgroundColor: data.color }">
          {{ data.label.charAt(0) }}
        </a-avatar>
        <div class="mention-info">
          <div class="mention-name">{{ data.label }}</div>
          <div class="mention-email">{{ data.email }}</div>
        </div>
      </div>
    </template>
  </a-mention>
</template>

<script setup lang="ts">
const value = ref('')
const users = ref([
  { value: 'zhangsan', label: '张三', email: 'zhang@example.com', color: '#3370ff' },
  { value: 'lisi', label: '李四', email: 'li@example.com', color: '#00b42a' }
])
</script>

<style scoped>
.mention-option {
  display: flex;
  align-items: center;
  gap: 8px;
}

.mention-info {
  flex: 1;
}

.mention-name {
  font-weight: 500;
}

.mention-email {
  font-size: 12px;
  color: var(--color-text-3);
}
</style>
```

### 自定义提及标签

```vue
<template>
  <a-mention v-model="value" :data="users" placeholder="输入 @">
    <template #label="{ data }">
      <a-tag color="arcoblue" size="small">@{{ data.label }}</a-tag>
    </template>
  </a-mention>
</template>
```

## 最佳实践

### 1. 评论系统

```vue
<template>
  <div class="comment-editor">
    <a-mention
      v-model="comment"
      :data="users"
      placeholder="输入评论，@ 提及用户..."
      :auto-size="{ minRows: 3, maxRows: 6 }"
    >
      <template #option="{ data }">
        <a-space>
          <a-avatar :size="24">{{ data.label.charAt(0) }}</a-avatar>
          <span>{{ data.label }}</span>
        </a-space>
      </template>
    </a-mention>
    
    <div class="comment-actions">
      <a-space>
        <a-button type="primary" @click="submitComment">
          发表评论
        </a-button>
      </a-space>
    </div>
  </div>
</template>

<script setup lang="ts">
const comment = ref('')
const users = ref([
  { value: 'zhangsan', label: '张三' },
  { value: 'lisi', label: '李四' }
])

const submitComment = () => {
  if (!comment.value.trim()) {
    Message.warning('请输入评论内容')
    return
  }
  
  console.log('提交评论:', comment.value)
  Message.success('评论发表成功')
  comment.value = ''
}
</script>

<style scoped>
.comment-editor {
  display: flex;
  flex-direction: column;
  gap: 12px;
}

.comment-actions {
  display: flex;
  justify-content: flex-end;
}
</style>
```

### 2. 消息发送

```vue
<template>
  <div class="message-input">
    <a-mention
      v-model="message"
      :data="members"
      placeholder="输入消息，@ 提及成员..."
      @press-enter="sendMessage"
    >
      <template #option="{ data }">
        <a-space>
          <a-avatar :size="24" :style="{ backgroundColor: data.color }">
            {{ data.label.charAt(0) }}
          </a-avatar>
          <span>{{ data.label }}</span>
        </a-space>
      </template>
    </a-mention>
    
    <a-button type="primary" @click="sendMessage">
      <template #icon><i class="icon-park-outline:send" /></template>
    </a-button>
  </div>
</template>

<script setup lang="ts">
const message = ref('')
const members = ref([
  { value: 'member1', label: '成员1', color: '#3370ff' },
  { value: 'member2', label: '成员2', color: '#00b42a' }
])

const sendMessage = () => {
  if (!message.value.trim()) return
  
  console.log('发送消息:', message.value)
  message.value = ''
}
</script>

<style scoped>
.message-input {
  display: flex;
  gap: 8px;
}
</style>
```

### 3. 富文本提及

```vue
<template>
  <div class="rich-mention">
    <a-mention
      v-model="content"
      :data="users"
      :prefix="['@', '#']"
      placeholder="输入 @ 提及用户，# 提及话题"
    />
    
    <div class="mention-tips">
      <a-space>
        <a-tag size="small">@ 提及用户</a-tag>
        <a-tag size="small"># 提及话题</a-tag>
      </a-space>
    </div>
  </div>
</template>

<script setup lang="ts">
const content = ref('')
const users = ref([
  { value: 'zhangsan', label: '张三' },
  { value: 'lisi', label: '李四' }
])
</script>
```

### 4. 表单集成

```vue
<template>
  <a-form :model="form" :rules="rules">
    <a-form-item field="content" label="内容">
      <a-mention
        v-model="form.content"
        :data="users"
        placeholder="输入内容，@ 提及用户"
      />
    </a-form-item>
    
    <a-form-item>
      <a-button type="primary" @click="handleSubmit">提交</a-button>
    </a-form-item>
  </a-form>
</template>

<script setup lang="ts">
const form = reactive({
  content: ''
})

const rules = {
  content: [{ required: true, message: '请输入内容' }]
}

const users = ref([
  { value: 'zhangsan', label: '张三' }
])

const handleSubmit = () => {
  console.log('提交:', form)
}
</script>
```

## API

### Props

| 参数 | 说明 | 类型 | 默认值 |
|------|------|------|--------|
| v-model | 绑定值 | `string` | `-` |
| data | 选项数据 | `SelectOptionData[]` | `[]` |
| prefix | 触发字符 | `string \| string[]` | `'@'` |
| placeholder | 占位符 | `string` | `-` |
| disabled | 是否禁用 | `boolean` | `false` |
| auto-size | 自适应高度 | `object` | `-` |
| popup-container | 弹出容器 | `string \| HTMLElement` | `-` |

### Events

| 事件名 | 说明 | 参数 |
|--------|------|------|
| change | 值变化时触发 | `value: string` |
| search | 搜索时触发 | `value: string` |
| select | 选择时触发 | `value: string` |
| press-enter | 按回车时触发 | `ev: KeyboardEvent` |
| focus | 聚焦时触发 | `ev: FocusEvent` |
| blur | 失焦时触发 | `ev: FocusEvent` |

### Slots

| 插槽名 | 说明 |
|--------|------|
| option | 选项内容 |
| label | 提及标签 |

## 相关资源

- [官方文档](https://arco.design/vue/component/mention)
