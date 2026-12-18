from mc_remote.vec3 import Vec3

# 接続先サーバー Servers to connect
# - Python箱庭, Python Sandbox: 127.0.0.1:25525
# - .NET箱庭 LAN, .NET Sandbox: 127.0.0.1:25585
# - 公開.NET箱庭, Public .NET Sandbox: dotnet-sb.mc-remote.com:25585
# - 公開マイクラ箱庭, Public Minecraft Sandbox: sb.mc-remote.com:25575

ADRS_MCR = "localhost"  # PCで走っている箱庭サーバー, Sandbox server running on your pc
PORT_MCR = 25525  # Python箱庭サーバー, Python Sandbox server

# ADRS_MCR = "dotnet-sb.mc-remote.com"  # 公開.NET箱庭サーバー, Public .NET Sandbox server
# PORT_MCR = 25585  # 公開.NET箱庭サーバー, Public .NET Sandbox server

# このディレクトリの建築原点
BUILD_ORIGIN = Vec3(200, 0, 200)
