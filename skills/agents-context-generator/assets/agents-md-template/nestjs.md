# Agent Coding Guidelines

## 📂 文件加载规则

遇到 `@` 引用时，**必须**使用 Read 工具按以下规则加载：

### 自动加载规则（强制性）

以下文件在**任何任务开始前**必须自动加载，因为它们包含强制性约束：

@.agents-context/07-reference/04.ref-constraints.md
@.agents-context/03-coding-standards/04.std-naming.md
@.agents-context/03-coding-standards/03.std-typescript.md
@.agents-context/03-coding-standards/01.std-code-style.md

### 按需加载规则（场景触发）

以下文件**仅在相关任务时**加载：

**创建模块**：
@.agents-context/04-development-patterns/12.dev-module-patterns.md

**创建控制器**：
@.agents-context/04-development-patterns/13.dev-controller-patterns.md

**创建服务**：
@.agents-context/04-development-patterns/14.dev-service-patterns.md

**创建中间件**：
@.agents-context/04-development-patterns/15.dev-middleware-patterns.md

**数据库集成**：
@.agents-context/04-development-patterns/16.dev-database-patterns.md

**API 集成**：
@.agents-context/04-development-patterns/04.dev-api-integration.md

## ⚠️ 核心约束摘要

> 以下内容已通过 `@` 引用自动加载，此处仅作快速参考

- **包管理器**: 必须使用 {PACKAGE_MANAGER} {PACKAGE_MANAGER_VERSION}
- **Node 版本**: 需要 Node.js {NODE_VERSION}
- **NestJS 版本**: {NESTJS_VERSION}
- **TypeScript**: 必须使用 TypeScript
- **提交前检查**: 必须运行 `{LINT_COMMAND}`
- **测试框架**: Jest (NestJS 默认)
- **数据库**: {DATABASE_TYPE}

## 🔑 核心编码实践

> 以下规范已通过 `@` 引用自动加载，此处仅作快速参考

- **模块命名**: 使用 `*.module.ts` 后缀（如 `user.module.ts`）
- **控制器命名**: 使用 `*.controller.ts` 后缀（如 `user.controller.ts`）
- **服务命名**: 使用 `*.service.ts` 后缀（如 `user.service.ts`）
- **DTO 命名**: 使用 `*.dto.ts` 后缀（如 `create-user.dto.ts`）
- **接口命名**: 使用 `*.interface.ts` 后缀（如 `user.interface.ts`）
- **文件命名**: 使用 kebab-case（如 `user-list.service.ts`）
- **类命名**: 使用 PascalCase（如 `UserService`）
- **方法命名**: 使用 camelCase（如 `findAll()`）
- **注释规范**: 必须使用中文
- **装饰器顺序**: Module -> Controller -> Provider -> UseGuards -> Interceptors
- **禁止事项**: 禁止使用 `any` 类型、尾随空格、省略文件末尾空行

## 📚 参考文档索引

> 以下文档可通过 Read 工具手动加载

### 📦 项目概览

- [架构设计](.agents-context/01-project-overview/01.ref-architecture.md) - NestJS 架构和模块系统
- [环境要求](.agents-context/01-project-overview/02.ref-environment.md) - Node.js 和包管理器版本

### ⌨️ 命令参考

- [开发命令](.agents-context/02-commands-reference/01.cmd-dev.md) - 开发服务器和 Nest CLI
- [构建命令](.agents-context/02-commands-reference/02.cmd-build.md) - 构建和部署
- [代码质量](.agents-context/02-commands-reference/03.cmd-lint.md) - 类型检查、代码检查和测试
- [其他命令](.agents-context/02-commands-reference/04.cmd-other.md) - 其他常用命令
- [环境变量](.agents-context/02-commands-reference/05.cmd-environment.md) - 环境变量配置

### 📝 编码规范

- [代码风格](.agents-context/03-coding-standards/01.std-code-style.md) - 格式化、注释、换行符
- [导入规范](.agents-context/03-coding-standards/02.std-imports.md) - 导入顺序和组织
- [TypeScript](.agents-context/03-coding-standards/03.std-typescript.md) - TypeScript 和装饰器使用规范
- [命名约定](.agents-context/03-coding-standards/04.std-naming.md) - 文件和变量命名规范

### 🎨 开发模式

- [模块开发](.agents-context/04-development-patterns/12.dev-module-patterns.md) - NestJS 模块开发模式
- [控制器开发](.agents-context/04-development-patterns/13.dev-controller-patterns.md) - 控制器开发模式
- [服务开发](.agents-context/04-development-patterns/14.dev-service-patterns.md) - 服务开发模式
- [中间件开发](.agents-context/04-development-patterns/15.dev-middleware-patterns.md) - 中间件开发模式
- [数据库集成](.agents-context/04-development-patterns/16.dev-database-patterns.md) - 数据库集成模式
- [API 集成](.agents-context/04-development-patterns/04.dev-api-integration.md) - API 调用模式

### 🧪 测试指南

- [测试指南](.agents-context/05-testing-guide/README.md) - Jest 测试策略和最佳实践

### 🔄 工作流程

- [开发流程](.agents-context/06-workflows/01.flow-development.md) - 日常开发工作流
- [提交流程](.agents-context/06-workflows/04.flow-commit.md) - Git 提交规范

### 📖 参考文档

- [项目结构](.agents-context/07-reference/03.ref-project-structure.md) - NestJS 目录结构说明
- [重要约束](.agents-context/07-reference/04.ref-constraints.md) - 强制性约束（已自动加载）

## 💡 常见任务

### 开发指南

- [创建新模块](.agents-context/04-development-patterns/12.dev-module-patterns.md)
- [创建控制器](.agents-context/04-development-patterns/13.dev-controller-patterns.md)
- [创建服务](.agents-context/04-development-patterns/14.dev-service-patterns.md)
- [创建中间件](.agents-context/04-development-patterns/15.dev-middleware-patterns.md)
- [集成数据库](.agents-context/04-development-patterns/16.dev-database-patterns.md)

## 🚀 NestJS 特性

### Nest CLI 快速生成

使用 Nest CLI 快速生成代码：

```bash
# 创建模块
nest g module user

# 创建控制器
nest g controller user

# 创建服务
nest g service user

# 创建完整资源
nest g resource user
```

### 依赖注入

NestJS 使用依赖注入模式，通过构造函数注入依赖：

```typescript
@Controller('users')
export class UserController {
  constructor(private readonly userService: UserService) {}

  @Get()
  findAll() {
    return this.userService.findAll();
  }
}
```

### 装饰器

NestJS 大量使用装饰器：

- **模块装饰器**: `@Module()`
- **控制器装饰器**: `@Controller()`
- **路由装饰器**: `@Get()`, `@Post()`, `@Put()`, `@Delete()`
- **参数装饰器**: `@Body()`, `@Param()`, `@Query()`, `@Headers()`
- **守卫装饰器**: `@UseGuards()`
- **拦截器装饰器**: `@UseInterceptors()`

### 异常处理

使用 NestJS 内置异常：

```typescript
// ✅ 推荐
throw new NotFoundException('User not found');
throw new BadRequestException('Invalid data');
throw new UnauthorizedException('Unauthorized');

// ❌ 避免
throw new Error('User not found');
```

### 管道验证

使用 class-validator 和 class-transformer 验证数据：

```typescript
// create-user.dto.ts
import { IsString, IsEmail, IsOptional } from 'class-validator';

export class CreateUserDto {
  @IsString()
  name: string;

  @IsEmail()
  email: string;

  @IsOptional()
  @IsString()
  bio?: string;
}
```

### 测试

NestJS 默认使用 Jest 进行测试：

```bash
# 单元测试
pnpm test

# e2e 测试
pnpm test:e2e

# 测试覆盖率
pnpm test:cov
```

---

**最后更新**: {DATE}
