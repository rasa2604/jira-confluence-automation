# Module 13 Completion Report

## MCP Configuration
```json
{ 
  "servers": { 
    "echo-windows": { 
      "type": "stdio",
      "command": "powershell", 
      "args": ["-ExecutionPolicy", "Bypass", "-File", "C:\\workspace\\Hello-GenAI_1\\mcp\\mcp-echo.ps1"] 
    },
    "playwright": {
      "type": "stdio",
      "command": "npx",
      "args": ["-y", "@playwright/mcp@latest"]
    }
  }  
}  
```

## Configured Servers
- echo-windows
- playwright

## MCP Tool Test
- Tool used: echo-windows-echo
- Output:
```text
Hello MCP!
```
