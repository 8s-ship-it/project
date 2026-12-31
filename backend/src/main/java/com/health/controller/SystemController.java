package com.health.controller;

import java.time.LocalDateTime;
import java.time.format.DateTimeFormatter;
import java.util.LinkedHashMap;
import java.util.Map;

import org.springframework.jdbc.core.JdbcTemplate;
import org.springframework.web.bind.annotation.GetMapping;
import org.springframework.web.bind.annotation.RequestMapping;
import org.springframework.web.bind.annotation.RestController;

import com.health.common.ApiResponse;
import com.health.config.LlmProperties;

/**
 * 系统健康检查接口，用于验证后端、数据库和大模型配置是否就绪
 */
@RestController
@RequestMapping("/api/system")
public class SystemController {

    private final JdbcTemplate jdbcTemplate;
    private final LlmProperties llmProperties;

    public SystemController(JdbcTemplate jdbcTemplate, LlmProperties llmProperties) {
        this.jdbcTemplate = jdbcTemplate;
        this.llmProperties = llmProperties;
    }

    @GetMapping("/health")
    public ApiResponse<Map<String, Object>> health() {
        Map<String, Object> data = new LinkedHashMap<>();
        data.put("status", "UP");
        data.put("timestamp", LocalDateTime.now().format(DateTimeFormatter.ISO_LOCAL_DATE_TIME));

        try {
            String dbName = jdbcTemplate.queryForObject("SELECT DATABASE()", String.class);
            data.put("database", "UP (" + dbName + ")");
        } catch (Exception e) {
            data.put("status", "DEGRADED");
            data.put("database", "DOWN: " + e.getMessage());
        }

        boolean llmConfigured = llmProperties.apiKey() != null && !llmProperties.apiKey().isBlank();
        data.put("llmModel", llmProperties.model());
        data.put("llmConfigured", llmConfigured);
        return ApiResponse.ok(data);
    }
}
