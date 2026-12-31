#!/usr/bin/env pwsh
[Console]::InputEncoding = [System.Text.Encoding]::UTF8
[Console]::OutputEncoding = [System.Text.Encoding]::UTF8

while ($null -ne ($line = [Console]::In.ReadLine())) {
    if ([string]::IsNullOrWhiteSpace($line)) { continue }

    try {
        $req = $line | ConvertFrom-Json -ErrorAction Stop
    } catch {
        continue
    }

    if ($null -eq $req.id) {
        # Notifications (e.g., notifications/initialized) do not require a response
        continue
    }

    $response = $null

    switch ($req.method) {
        "initialize" {
            $response = @{
                jsonrpc = "2.0"
                id      = $req.id
                result  = @{
                    protocolVersion = "2024-11-05"
                    capabilities    = @{ tools = @{} }
                    serverInfo      = @{ name = "mcp-echo-ps1"; version = "0.1.0" }
                }
            }
        }
        "tools/list" {
            $response = @{
                jsonrpc = "2.0"
                id      = $req.id
                result  = @{
                    tools = @(
                        @{
                            name        = "echo"
                            description = "Echoes back the input message."
                            inputSchema = @{
                                type       = "object"
                                properties = @{ message = @{ type = "string" } }
                                required   = @("message")
                            }
                        }
                    )
                }
            }
        }
        "tools/call" {
            $msg = [string]$req.params.arguments.message
            $response = @{
                jsonrpc = "2.0"
                id      = $req.id
                result  = @{
                    content = @(@{ type = "text"; text = $msg })
                }
            }
        }
        default {
            $response = @{
                jsonrpc = "2.0"
                id      = $req.id
                error   = @{ code = -32601; message = "Method not found: $($req.method)" }
            }
        }
    }

    if ($null -ne $response) {
        $json = $response | ConvertTo-Json -Depth 10 -Compress
        [Console]::Out.WriteLine($json)
        [Console]::Out.Flush()
    }
}