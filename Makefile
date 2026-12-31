.DEFAULT_GOAL := help
.PHONY: help db-up db-down db-logs backend frontend build backend-build frontend-build test docs docs-build docs-install

help: ## 显示可用命令
	@grep -E '^[a-zA-Z_-]+:.*?## .*$$' $(MAKEFILE_LIST) | awk 'BEGIN {FS = ":.*?## "}; {printf "  \033[36m%-16s\033[0m %s\n", $$1, $$2}'

db-up: ## 启动 MySQL 8.4（Docker，后台运行）
	docker compose up -d

db-down: ## 停止并移除 MySQL 容器（保留数据卷）
	docker compose down

db-logs: ## 查看 MySQL 日志
	docker compose logs -f mysql

backend: ## 启动后端（端口 8080）
	cd backend && ./mvnw spring-boot:run

frontend: ## 启动前端开发服务器（端口 5173）
	cd frontend && pnpm dev

backend-build: ## 打包后端 jar
	cd backend && ./mvnw -q -DskipTests package

frontend-build: ## 类型检查并构建前端
	cd frontend && pnpm build

build: backend-build frontend-build ## 构建前后端

test: ## 运行后端测试（需要 MySQL 已启动）
	cd backend && ./mvnw test

docs-install: ## 安装文档站依赖（独立 venv，不污染系统 Python）
	python3 -m venv .venv-docs && .venv-docs/bin/pip install -r requirements-docs.txt

docs: ## 启动文档站（http://localhost:8000）
	@test -x .venv-docs/bin/mkdocs || $(MAKE) docs-install
	.venv-docs/bin/mkdocs serve -a 127.0.0.1:8000

docs-build: ## 构建静态文档站到 site/
	@test -x .venv-docs/bin/mkdocs || $(MAKE) docs-install
	.venv-docs/bin/mkdocs build
