test_that("ioarrhost_client normalizes and stores client configuration", {
  client <- ioarrhost_client(
    "https://ioarrhost.example.com///",
    token = "test-token",
    timeout_seconds = 5
  )

  expect_equal(client$base_url, "https://ioarrhost.example.com")
  expect_equal(client$token, "test-token")
  expect_equal(client$timeout_seconds, 5)
})

test_that("ioarrhost_client rejects invalid base URLs", {
  expect_error(ioarrhost_client(""), "base_url must be a non-empty string")
  expect_error(ioarrhost_client(NA_character_), "base_url must be a non-empty string")
  expect_error(ioarrhost_client("///"), "base_url must be a non-empty string")
  expect_error(
    ioarrhost_client("https://ioarrhost.example.com", timeout_seconds = 0),
    "timeout_seconds must be a positive number"
  )
})
