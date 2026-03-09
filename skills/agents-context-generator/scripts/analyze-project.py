#!/usr/bin/env python3
"""
项目分析脚本
分析项目结构、技术栈、依赖关系等，生成项目分析报告
"""

import json
import os
import re
import sys
from pathlib import Path
from typing import Any, Dict, List, Optional


class ProjectAnalyzer:
    """项目分析器"""

    def __init__(self, project_path: str):
        self.project_path = Path(project_path).resolve()
        self.package_json: Dict[str, Any] = {}
        self.analysis_result: Dict[str, Any] = {}

    def analyze(self) -> Dict[str, Any]:
        """执行项目分析"""
        self.analysis_result = {
            "projectPath": str(self.project_path),
            "projectName": self._detect_project_name(),
            "projectType": self._detect_project_type(),
            "framework": None,
            "frameworkVersion": None,
            "buildTool": None,
            "buildToolVersion": None,
            "language": None,
            "packageManager": self._detect_package_manager(),
            "nodeVersion": self._detect_node_version(),
            "uiLibrary": None,
            "stateManagement": None,
            "cssFramework": None,
            "testFramework": None,
            "features": [],
            "directoryStructure": self._analyze_directory_structure(),
            "scripts": {},
            "dependencies": {},
            "devDependencies": {},
        }

        # 加载 package.json
        self._load_package_json()

        # 检测技术栈
        self._detect_framework()
        self._detect_build_tool()
        self._detect_language()
        self._detect_ui_library()
        self._detect_state_management()
        self._detect_css_framework()
        self._detect_test_framework()
        self._detect_features()

        return self.analysis_result

    def _detect_project_name(self) -> str:
        """检测项目名称"""
        package_json_path = self.project_path / "package.json"
        if package_json_path.exists():
            try:
                with open(package_json_path, "r", encoding="utf-8") as f:
                    data = json.load(f)
                    return data.get("name", self.project_path.name)
            except Exception:
                pass
        return self.project_path.name

    def _detect_project_type(self) -> str:
        """检测项目类型"""
        # 检查是否有前端特征
        has_vue = (self.project_path / "src").exists() and any(
            (self.project_path / "src").glob("**/*.vue")
        )
        has_react = (self.project_path / "src").exists() and any(
            (self.project_path / "src").glob("**/*.{jsx,tsx}")
        )
        has_html = (self.project_path / "index.html").exists()

        # 检查是否有后端特征
        has_server = (
            (self.project_path / "server.js").exists()
            or (self.project_path / "app.js").exists()
            or any(self.project_path.glob("**/express"))
        )

        if has_vue or has_react or has_html:
            return "frontend"
        elif has_server:
            return "backend"
        else:
            return "unknown"

    def _load_package_json(self):
        """加载 package.json"""
        package_json_path = self.project_path / "package.json"
        if package_json_path.exists():
            try:
                with open(package_json_path, "r", encoding="utf-8") as f:
                    self.package_json = json.load(f)
                    self.analysis_result["scripts"] = self.package_json.get(
                        "scripts", {}
                    )
                    self.analysis_result["dependencies"] = self.package_json.get(
                        "dependencies", {}
                    )
                    self.analysis_result["devDependencies"] = self.package_json.get(
                        "devDependencies", {}
                    )
            except Exception as e:
                print(f"Warning: Failed to load package.json: {e}", file=sys.stderr)

    def _detect_framework(self):
        """检测框架"""
        deps = {
            **self.analysis_result.get("dependencies", {}),
            **self.analysis_result.get("devDependencies", {}),
        }

        # uni-app (优先检测，因为它基于 Vue)
        if "@dcloudio/vite-plugin-uni" in deps or "@dcloudio/uni-app" in deps:
            self.analysis_result["framework"] = "uniapp"
            version = deps.get("@dcloudio/vite-plugin-uni") or deps.get(
                "@dcloudio/uni-app"
            )
            self.analysis_result["frameworkVersion"] = version
        # Nuxt (优先检测，因为它基于 Vue)
        elif "nuxt" in deps:
            self.analysis_result["framework"] = "nuxt"
            self.analysis_result["frameworkVersion"] = deps["nuxt"]
        # Next.js (优先检测，因为它基于 React)
        elif "next" in deps:
            self.analysis_result["framework"] = "next"
            self.analysis_result["frameworkVersion"] = deps["next"]
        # NestJS (后端框架)
        elif "@nestjs/core" in deps:
            self.analysis_result["framework"] = "nestjs"
            self.analysis_result["frameworkVersion"] = deps["@nestjs/core"]
        # Vue
        elif "vue" in deps:
            self.analysis_result["framework"] = "vue"
            self.analysis_result["frameworkVersion"] = deps["vue"]
        # React
        elif "react" in deps:
            self.analysis_result["framework"] = "react"
            self.analysis_result["frameworkVersion"] = deps["react"]
        # Angular
        elif "@angular/core" in deps:
            self.analysis_result["framework"] = "angular"
            self.analysis_result["frameworkVersion"] = deps["@angular/core"]
        # Svelte
        elif "svelte" in deps:
            self.analysis_result["framework"] = "svelte"
            self.analysis_result["frameworkVersion"] = deps["svelte"]

    def _detect_build_tool(self):
        """检测构建工具"""
        deps = {
            **self.analysis_result.get("dependencies", {}),
            **self.analysis_result.get("devDependencies", {}),
        }

        # uni-app (优先检测)
        if (
            "@dcloudio/vite-plugin-uni" in deps
            or "@dcloudio/webpack-uni-mp-loader" in deps
        ):
            self.analysis_result["buildTool"] = "uniapp"
            version = deps.get("@dcloudio/vite-plugin-uni") or deps.get(
                "@dcloudio/webpack-uni-mp-loader"
            )
            self.analysis_result["buildToolVersion"] = version
        # Next.js (优先检测)
        elif "next" in deps:
            self.analysis_result["buildTool"] = "next"
            self.analysis_result["buildToolVersion"] = deps["next"]
        # Nuxt (优先检测)
        elif "nuxt" in deps:
            self.analysis_result["buildTool"] = "nuxt"
            self.analysis_result["buildToolVersion"] = deps["nuxt"]
        # Vite
        elif "vite" in deps:
            self.analysis_result["buildTool"] = "vite"
            self.analysis_result["buildToolVersion"] = deps["vite"]
        # Webpack
        elif "webpack" in deps:
            self.analysis_result["buildTool"] = "webpack"
            self.analysis_result["buildToolVersion"] = deps["webpack"]
        # Rollup
        elif "rollup" in deps:
            self.analysis_result["buildTool"] = "rollup"
            self.analysis_result["buildToolVersion"] = deps["rollup"]

    def _detect_language(self):
        """检测语言"""
        has_ts = (self.project_path / "tsconfig.json").exists()
        has_js_files = any(self.project_path.glob("**/*.js"))
        has_ts_files = any(self.project_path.glob("**/*.ts"))

        if has_ts or has_ts_files:
            self.analysis_result["language"] = "typescript"
        elif has_js_files:
            self.analysis_result["language"] = "javascript"

    def _detect_package_manager(self) -> str:
        """检测包管理器"""
        if (self.project_path / "pnpm-lock.yaml").exists():
            return "pnpm"
        elif (self.project_path / "yarn.lock").exists():
            return "yarn"
        elif (self.project_path / "package-lock.json").exists():
            return "npm"
        else:
            return "npm"

    def _detect_node_version(self) -> Optional[str]:
        """检测 Node 版本要求"""
        # 从 package.json 的 engines 字段获取
        engines = self.package_json.get("engines", {})
        node_version = engines.get("node")

        if node_version:
            return node_version

        # 从 .nvmrc 文件获取
        nvmrc_path = self.project_path / ".nvmrc"
        if nvmrc_path.exists():
            try:
                with open(nvmrc_path, "r", encoding="utf-8") as f:
                    return f.read().strip()
            except Exception:
                pass

        return None

    def _detect_ui_library(self):
        """检测 UI 组件库"""
        deps = {
            **self.analysis_result.get("dependencies", {}),
            **self.analysis_result.get("devDependencies", {}),
        }

        ui_libraries = {
            "arco-design/web-vue": "arco-design-vue",
            "element-plus": "element-plus",
            "ant-design-vue": "ant-design-vue",
            "vant": "vant",
            "antd": "antd",
            "@mui/material": "material-ui",
            "chakra-ui/react": "chakra-ui",
        }

        for lib, name in ui_libraries.items():
            if lib in deps:
                self.analysis_result["uiLibrary"] = name
                break

    def _detect_state_management(self):
        """检测状态管理"""
        deps = {
            **self.analysis_result.get("dependencies", {}),
            **self.analysis_result.get("devDependencies", {}),
        }

        state_managers = {
            "pinia": "pinia",
            "vuex": "vuex",
            "redux": "redux",
            "mobx": "mobx",
            "zustand": "zustand",
            "recoil": "recoil",
        }

        for lib, name in state_managers.items():
            if lib in deps:
                self.analysis_result["stateManagement"] = name
                break

    def _detect_css_framework(self):
        """检测 CSS 框架"""
        deps = {
            **self.analysis_result.get("dependencies", {}),
            **self.analysis_result.get("devDependencies", {}),
        }

        css_frameworks = {
            "unocss": "unocss",
            "tailwindcss": "tailwind",
            "@emotion/react": "emotion",
            "styled-components": "styled-components",
        }

        for lib, name in css_frameworks.items():
            if lib in deps:
                self.analysis_result["cssFramework"] = name
                break

    def _detect_test_framework(self):
        """检测测试框架"""
        deps = {
            **self.analysis_result.get("dependencies", {}),
            **self.analysis_result.get("devDependencies", {}),
        }

        test_frameworks = {
            "vitest": "vitest",
            "jest": "jest",
            "mocha": "mocha",
            "@testing-library/react": "testing-library",
        }

        for lib, name in test_frameworks.items():
            if lib in deps:
                self.analysis_result["testFramework"] = name
                break

        if not self.analysis_result.get("testFramework"):
            self.analysis_result["testFramework"] = None

    def _detect_features(self):
        """检测项目特性"""
        features = []

        # 微前端
        deps = {
            **self.analysis_result.get("dependencies", {}),
            **self.analysis_result.get("devDependencies", {}),
        }

        if "wujie" in deps or "@micro-zoe/micro-app" in deps:
            features.append("micro-frontend")

        # 自动导入 (Nuxt 内置)
        if self.analysis_result.get("framework") == "nuxt":
            features.append("auto-import")
        elif "unplugin-auto-import" in deps or "unplugin-vue-components" in deps:
            features.append("auto-import")

        # TypeScript
        if self.analysis_result.get("language") == "typescript":
            features.append("typescript")

        # PWA
        if "vite-plugin-pwa" in deps or "next-pwa" in deps or "@vite-pwa/nuxt" in deps:
            features.append("pwa")

        # SSR (Nuxt 和 Next.js 默认支持)
        if self.analysis_result.get("framework") in ["nuxt", "next"]:
            features.append("ssr")

        self.analysis_result["features"] = features
        if self.analysis_result.get("buildTool") in ["next", "nuxt"]:
            features.append("ssr")

        self.analysis_result["features"] = features

    def _analyze_directory_structure(self) -> Dict[str, bool]:
        """分析目录结构"""
        common_dirs = {
            "src": False,
            "public": False,
            "tests": False,
            "docs": False,
            "config": False,
            "scripts": False,
            "components": False,
            "pages": False,
            "utils": False,
            "assets": False,
            "styles": False,
            "store": False,
            "api": False,
            "http": False,
            "composables": False,
            "hooks": False,
        }

        for dir_name in common_dirs.keys():
            dir_path = self.project_path / dir_name
            if dir_path.exists() and dir_path.is_dir():
                common_dirs[dir_name] = True

        return common_dirs


def main():
    """主函数"""
    if len(sys.argv) < 2:
        print("Usage: python analyze-project.py <project-path>", file=sys.stderr)
        sys.exit(1)

    project_path = sys.argv[1]

    if not os.path.exists(project_path):
        print(f"Error: Project path '{project_path}' does not exist", file=sys.stderr)
        sys.exit(1)

    analyzer = ProjectAnalyzer(project_path)
    result = analyzer.analyze()

    # 输出 JSON 格式的分析结果
    print(json.dumps(result, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()
