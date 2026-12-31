package com.health.config;

import org.springframework.boot.context.properties.ConfigurationProperties;

/**
 * 大模型配置（OpenAI 兼容接口）
 */
@ConfigurationProperties(prefix = "llm")
public record LlmProperties(
        String baseUrl,
        String apiKey,
        String model,
        int timeoutSeconds
) {
}
