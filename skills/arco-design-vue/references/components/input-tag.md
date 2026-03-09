# InputTag 标签输入框组件

InputTag 组件用于输入标签，支持标签的添加、删除和编辑。

## 目录

- [基础用法](#基础用法)
- [标签数据](#标签数据)
- [输入验证](#输入验证)
- [最佳实践](#最佳实践)

## 基础用法

### 简单标签输入

```vue
<template>
  <a-input-tag v-model="tags" placeholder="输入后按回车添加" />
</template>

<script setup lang="ts">
const tags = ref(['标签1', '标签2'])
</script>
```

### 带清除按钮

```vue
<template>
  <a-input-tag v-model="tags" allow-clear placeholder="可清除所有标签" />
</template>
```

### 禁用状态

```vue
<template>
  <a-input-tag v-model="tags" disabled placeholder="禁用状态" />
</script>
```

### 只读状态

```vue
<template>
  <a-input-tag v-model="tags" readonly placeholder="只读状态" />
</template>
```

## 标签数据

### 对象数组

```vue
<template>
  <a-input-tag v-model="tags" placeholder="输入标签" />
</template>

<script setup lang="ts">
interface TagItem {
  value: string
  label: string
}

const tags = ref<TagItem[]>([
  { value: 'vue', label: 'Vue' },
  { value: 'react', label: 'React' }
])
</script>
```

### 自定义字段名

```vue
<template>
  <a-input-tag
    v-model="tags"
    :field-names="{ value: 'id', label: 'name' }"
    placeholder="输入标签"
  />
</template>

<script setup lang="ts">
const tags = ref([
  { id: '1', name: '前端' },
  { id: '2', name: '后端' }
])
</script>
```

### 标签属性

```vue
<template>
  <a-input-tag v-model="tags" placeholder="输入标签" />
</template>

<script setup lang="ts">
const tags = ref([
  {
    value: 'important',
    label: '重要',
    closable: true,
    tagProps: { color: 'red' }
  },
  {
    value: 'normal',
    label: '普通',
    closable: true,
    tagProps: { color: 'blue' }
  }
])
</script>
```

## 输入验证

### 唯一性验证

```vue
<template>
  <a-input-tag
    v-model="tags"
    :unique-tag="true"
    placeholder="标签不能重复"
  />
</template>
```

### 自定义验证

```vue
<template>
  <a-input-tag
    v-model="tags"
    placeholder="输入邮箱标签"
    @input-value-change="handleInput"
  />
</template>

<script setup lang="ts">
const tags = ref([])

const handleInput = (value: string) => {
  // 验证邮箱格式
  const emailRegex = /^[^\s@]+@[^\s@]+\.[^\s@]+$/
  if (!emailRegex.test(value)) {
    Message.warning('请输入有效的邮箱地址')
    return false
  }
  return true
}
</script>
```

### 最大标签数

```vue
<template>
  <a-input-tag
    v-model="tags"
    :max-tag-count="5"
    placeholder="最多5个标签"
  />
</template>
```

## 最佳实践

### 1. 文章标签

```vue
<template>
  <div class="article-tags">
    <a-form :model="form" layout="vertical">
      <a-form-item label="文章标签">
        <a-input-tag
          v-model="form.tags"
          placeholder="输入标签后按回车"
          allow-clear
        >
          <template #tag="{ data }">
            <a-tag :color="getTagColor(data.value)" closable>
              {{ data.label }}
            </a-tag>
          </template>
        </a-input-tag>
      </a-form-item>
      
      <a-form-item label="推荐标签">
        <a-space wrap>
          <a-tag
            v-for="tag in recommendedTags"
            :key="tag"
            clickable
            @click="addTag(tag)"
          >
            {{ tag }}
          </a-tag>
        </a-space>
      </a-form-item>
    </a-form>
  </div>
</template>

<script setup lang="ts">
const form = reactive({
  tags: [] as string[]
})

const recommendedTags = ['前端', 'Vue', 'React', 'TypeScript', 'CSS']

const colors = ['arcoblue', 'green', 'orange', 'purple', 'cyan']

const getTagColor = (tag: string) => {
  const index = recommendedTags.indexOf(tag)
  return colors[index % colors.length] || 'gray'
}

const addTag = (tag: string) => {
  if (!form.tags.includes(tag)) {
    form.tags.push(tag)
  }
}
</script>
```

### 2. 用户技能标签

```vue
<template>
  <div class="skill-tags">
    <a-input-tag
      v-model="skills"
      placeholder="输入技能"
      allow-clear
    >
      <template #tag="{ data }">
        <a-tag
          :color="getSkillLevel(data).color"
          closable
        >
          <a-space :size="4">
            <span>{{ data }}</span>
            <a-tooltip :content="getSkillLevel(data).level">
              <i class="icon-park-outline:star" />
            </a-tooltip>
          </a-space>
        </a-tag>
      </template>
    </a-input-tag>
    
    <div class="skill-list">
      <a-descriptions :column="1" bordered>
        <a-descriptions-item
          v-for="skill in skills"
          :key="skill"
          :label="skill"
        >
          <a-rate v-model="skillLevels[skill]" />
        </a-descriptions-item>
      </a-descriptions>
    </div>
  </div>
</template>

<script setup lang="ts">
const skills = ref(['Vue', 'React', 'TypeScript'])
const skillLevels = reactive({
  Vue: 5,
  React: 4,
  TypeScript: 4
})

const getSkillLevel = (skill: string) => {
  const level = skillLevels[skill] || 0
  if (level >= 5) return { level: '精通', color: 'green' }
  if (level >= 4) return { level: '熟练', color: 'blue' }
  if (level >= 3) return { level: '掌握', color: 'orange' }
  return { level: '了解', color: 'gray' }
}

watch(skills, (newSkills) => {
  newSkills.forEach(skill => {
    if (!skillLevels[skill]) {
      skillLevels[skill] = 3
    }
  })
}, { deep: true })
</script>
```

### 3. 邮箱收件人

```vue
<template>
  <div class="email-recipients">
    <a-form :model="email" layout="vertical">
      <a-form-item label="收件人">
        <a-input-tag
          v-model="email.to"
          placeholder="输入邮箱后按回车"
          allow-clear
        >
          <template #tag="{ data }">
            <a-tag color="arcoblue" closable>
              <a-space :size="4">
                <a-avatar :size="16">
                  {{ data.charAt(0).toUpperCase() }}
                </a-avatar>
                {{ data }}
              </a-space>
            </a-tag>
          </template>
        </a-input-tag>
      </a-form-item>
      
      <a-form-item label="抄送">
        <a-input-tag v-model="email.cc" placeholder="抄送邮箱" />
      </a-form-item>
      
      <a-form-item label="密送">
        <a-input-tag v-model="email.bcc" placeholder="密送邮箱" />
      </a-form-item>
    </a-form>
  </div>
</template>

<script setup lang="ts">
const email = reactive({
  to: ['user1@example.com', 'user2@example.com'],
  cc: [] as string[],
  bcc: [] as string[]
})
</script>
```

### 4. 表单集成

```vue
<template>
  <a-form ref="formRef" :model="form" :rules="rules">
    <a-form-item field="keywords" label="关键词">
      <a-input-tag
        v-model="form.keywords"
        placeholder="输入关键词"
        :max-tag-count="10"
      />
    </a-form-item>
    
    <a-form-item>
      <a-space>
        <a-button type="primary" @click="handleSubmit">提交</a-button>
        <a-button @click="handleReset">重置</a-button>
      </a-space>
    </a-form-item>
  </a-form>
</template>

<script setup lang="ts">
import type { FormInstance } from '@arco-design/web-vue'

const formRef = ref<FormInstance>()
const form = reactive({
  keywords: [] as string[]
})

const rules = {
  keywords: [{
    required: true,
    validator: (value: string[], callback: (error?: string) => void) => {
      if (!value || value.length === 0) {
        callback('请至少添加一个关键词')
      } else {
        callback()
      }
    }
  }]
}

const handleSubmit = async () => {
  try {
    await formRef.value?.validate()
    console.log('提交:', form)
    Message.success('提交成功')
  } catch (error) {
    console.error('验证失败:', error)
  }
}

const handleReset = () => {
  formRef.value?.resetFields()
}
</script>
```

## API

### Props

| 参数 | 说明 | 类型 | 默认值 |
|------|------|------|--------|
| v-model | 绑定值 | `(string \| TagData)[]` | `-` |
| default-value | 默认值 | `(string \| TagData)[]` | `[]` |
| placeholder | 占位符 | `string` | `-` |
| disabled | 是否禁用 | `boolean` | `false` |
| readonly | 是否只读 | `boolean` | `false` |
| allow-clear | 允许清除 | `boolean` | `false` |
| unique-tag | 标签唯一 | `boolean` | `false` |
| max-tag-count | 最大标签数 | `number` | `-` |
| field-names | 字段名映射 | `InputTagFieldNames` | `-` |
| size | 尺寸 | `'mini' \| 'small' \| 'medium' \| 'large'` | `'medium'` |

### Events

| 事件名 | 说明 | 参数 |
|--------|------|------|
| change | 值变化时触发 | `tags: (string \| TagData)[]` |
| input-value-change | 输入值变化时触发 | `value: string` |
| press-enter | 按回车时触发 | `value: string` |
| clear | 清除时触发 | `-` |
| focus | 聚焦时触发 | `ev: FocusEvent` |
| blur | 失焦时触发 | `ev: FocusEvent` |

### Slots

| 插槽名 | 说明 |
|--------|------|
| tag | 标签内容 |
| prefix | 前缀 |
| suffix | 后缀 |

## 相关资源

- [官方文档](https://arco.design/vue/component/input-tag)
