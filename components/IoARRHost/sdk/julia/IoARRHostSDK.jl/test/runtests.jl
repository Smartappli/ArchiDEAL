using Test
using IoARRHostSDK

@testset "IoARRHostClient" begin
    client = IoARRHostClient(
        "https://ioarrhost.example.com///";
        token="test-token",
        timeout_seconds=5,
    )

    @test client.base_url == "https://ioarrhost.example.com"
    @test client.token == "test-token"
    @test client.timeout_seconds == 5
    @test_throws ArgumentError IoARRHostClient("")
    @test_throws ArgumentError IoARRHostClient("https://ioarrhost.example.com"; timeout_seconds=0)
end
