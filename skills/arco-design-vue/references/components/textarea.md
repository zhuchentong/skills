# Textarea 文本域

用于输入多行文本。

## 何时使用

- 需要输入多行文本时。

## 代码示例

### 基础用法

基础文本域。

```vue
<script setup lang="ts">
const value = $ref('')
</script>

<template>
  <a-textarea v-model="value" placeholder="请输入文本" />
</template>
```

### 行数

设置行数。

```vue
<script setup lang="ts">
const value = $ref('')
</script>

<template>
  <a-space direction="vertical" fill>
    <a-textarea v-model="value" :auto-size="true" placeholder="自适应高度" />
    <a-textarea v-model="value" :auto-size="{ minRows: 2, maxRows: 5 }" placeholder="最小2行，最大5行" />
  </a-space>
</template>
```

### 限制字数

限制最大输入长度。

```vue
<script setup lang="ts">
const value = $ref('')
</script>

<template>
  <a-textarea
    v-model="value"
    :max-length="100"
    show-word-limit
    placeholder="最多输入100个字符"
  />
</template>
```

### 禁用

禁用状态。

```vue
<script setup lang="ts">
const value = $ref('这是禁用状态的文本')
</script>

<template>
  <a-textarea v-model="value" disabled />
</template>
```

### 只读

只读状态。

```vue
<script setup lang="ts">
const value = $ref('这是只读状态的文本')
</script>

<template>
  <a-textarea v-model="value" readonly />
</template>
```

### 状态

不同状态。

```vue
<script setup lang="ts">
const value = $ref('')
</script>

<template>
  <a-space direction="vertical" fill>
    <a-textarea v-model="value" status="warning" placeholder="警告状态" />
    <a-textarea v-model="value" status="error" placeholder="错误状态" />
  </a-space>
</template>
```

### 清除按钮

显示清除按钮。

```vue
<script setup lang="ts">
const value = $ref('')
</script>

<template>
  <a-textarea v-model="value" allow-clear placeholder="可清空" />
</template>
```

## API

### Textarea Props

| 参数 | 说明 | 类型 | 默认值 |
|------|------|------|--------|
| model-value / v-model | 绑定值 | `string` | `-` |
| default-value | 默认值 | `string` | `-` |
| placeholder | 输入提示 | `string` | `-` |
| disabled | 是否禁用 | `boolean` | `false` |
| error | 是否为错误状态 | `boolean` | `false` |
| readonly | 是否只读 | `boolean` | `false` |
| allow-clear | 是否允许清空 | `boolean` | `false` |
| max-length | 输入值的最大长度 | `number` | `-` |
| show-word-limit | 是否显示字数统计 | `boolean` | `false` |
| auto-size | 是否自动调整高度 | `boolean \| { minRows?: number; maxRows?: number }` | `false` |
| status | 状态 | `'warning' \| 'error' \| 'success'` | `-` |

### Textarea Events

| 事件名 | 说明 | 回调参数 |
|--------|------|----------|
| change | 值发生改变时触发 | value: `string`, ev: `Event` |
| input | 输入时触发 | value: `string`, ev: `Event` |
| focus | 聚焦时触发 | ev: `FocusEvent` |
| blur | 失焦时触发 | ev: `FocusEvent` |
| clear | 点击清除按钮时触发 | ev: `Event` |

### Textarea Methods

| 方法名 | 说明 | 参数 |
|--------|------|------|
| focus | 使输入框获取焦点 | - |
| blur | 使输入框失去焦点 | - |

## 最佳实践

### 1. 评论输入

```vue
<script setup lang="ts">
const comment = $ref('')

function submitComment() {
  if (!comment.value.trim()) {
    Message.warning('请输入评论内容')
    return
  }
  // 提交评论
  Message.success('评论成功')
  comment.value = ''
}
</script>

<template>
  <a-space direction="vertical" fill style="width: 100%">
    <a-textarea
      v-model="comment"
      placeholder="请输入评论..."
      :max-length="500"
      show-word-limit
      :auto-size="{ minRows: 3, maxRows: 6 }"
    />
    <a-button type="primary" @click="submitComment">发表评论</a-button>
  </a-space>
</template>
```

### 2. 备注输入

```vue
<script setup lang="ts">
const form = $ref({
  name: '',
  remark: '',
})
</script>

<template>
  <a-form :model="form" layout="vertical">
    <a-form-item label="名称">
      <a-input v-model="form.name" />
    </a-form-item>
    <a-form-item label="备注">
      <a-textarea
        v-model="form.remark"
        placeholder="请输入备注信息"
        :max-length="200"
        show-word-limit
      />
    </a-form-item>
  </a-form>
</template>
```

### 3. 自适应高度

```vue
<script setup lang="ts">
const content = $ref('')
</script>

<template>
  <a-textarea
    v-model="content"
    placeholder="自适应高度，最少3行，最多10行"
    :auto-size="{ minRows: 3, maxRows: 10 }"
  />
</template>
```

### 4. 文章编辑

```vue
<script setup lang="ts">
const article = $ref({
  title: '',
  content: '',
  summary: '',
})
</script>

<template>
  <a-form :model="article" layout="vertical">
    <a-form-item label="标题">
      <a-input v-model="article.title" />
    </a-form-item>
    <a-form-item label="摘要">
      <a-textarea
        v-model="article.summary"
        placeholder="请输入文章摘要"
        :max-length="200"
        show-word-limit
        :auto-size="{ minRows: 2, maxRows: 4 }"
      />
    </a-form-item>
    <a-form-item label="内容">
      <a-textarea
        v-model="article.content"
        placeholder="请输入文章内容"
        :auto-size="{ minRows: 10, maxRows: 20 }"
      />
    </a-form-item>
  </a-form>
</template>
```

## 常见问题

### 1. 如何限制最小和最大行数？

使用 `auto-size`：

```vue
<template>
  <a-textarea
    v-model="value"
    :auto-size="{ minRows: 3, maxRows: 8 }"
  />
</template>
```

### 2. 如何显示字数统计？

设置 `show-word-limit` 和 `max-length`：

```vue
<template>
  <a-textarea
    v-model="value"
    :max-length="100"
    show-word-limit
  />
</template>
```

### 3. 如何禁止输入但可以复制？

设置 `readonly`：

```vue
<template>
  <a-textarea v-model="value" readonly />
</template>
```

### 4. 如何自适应高度但不限制最大行数？

设置 `auto-size` 为 `true`：

```vue
<template>
  <a-textarea v-model="value" :auto-size="true" />
</template>
```

## 与其他组件的配合

### 配合表单使用

```vue
<script setup lang="ts">
const form = $ref({
  title: '',
  description: '',
  content: '',
})

const rules = {
  title: [{ required: true, message: '请输入标题' }],
  content: [{ required: true, message: '请输入内容' }],
}
</script>

<template>
  <a-form :model="form" :rules="rules" layout="vertical">
    <a-form-item field="title" label="标题">
      <a-input v-model="form.title" />
    </a-form-item>
    <a-form-item label="描述">
      <a-textarea
        v-model="form.description"
        :max-length="200"
        show-word-limit
      />
    </a-form-item>
    <a-form-item field="content" label="内容">
      <a-textarea
        v-model="form.content"
        :auto-size="{ minRows: 5, maxRows: 15 }"
      />
    </a-form-item>
  </a-form>
</template>
```

### 配合模态框使用

```vue
<script setup lang="ts">
let visible = $ref(false)
const reason = $ref('')

function handleOk() {
  if (!reason.value.trim()) {
    Message.warning('请输入原因')
    return
  }
  Message.success('提交成功')
  visible.value = false
  reason.value = ''
}
</script>

<template>
  <a-button @click="visible = true">填写原因</a-button>
  
  <a-modal v-model:visible="visible" title="填写原因" @ok="handleOk">
    <a-textarea
      v-model="reason"
      placeholder="请输入原因"
      :max-length="500"
      show-word-limit
      :auto-size="{ minRows: 4, maxRows: 8 }"
    />
  </a-modal>
</template>
```

### 配合抽屉使用

```vue
<script setup lang="ts">
let visible = $ref(false)
const feedback = $ref('')

function submitFeedback() {
  if (!feedback.value.trim()) {
    Message.warning('请输入反馈内容')
    return
  }
  Message.success('提交成功')
  visible.value = false
  feedback.value = ''
}
</script>

<template>
  <a-button @click="visible = true">意见反馈</a-button>
  
  <a-drawer v-model:visible="visible" title="意见反馈" width="500px">
    <a-space direction="vertical" fill style="width: 100%">
      <a-textarea
        v-model="feedback"
        placeholder="请输入您的意见或建议..."
        :max-length="1000"
        show-word-limit
        :auto-size="{ minRows: 6, maxRows: 12 }"
      />
      <a-button type="primary" long @click="submitFeedback">提交</a-button>
    </a-space>
  </a-drawer>
</template>
```
