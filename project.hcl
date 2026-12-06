contract_version = "0.10.0"
project          = "braveheart-selfplay"

resource "positions" {
  uses        = "private-bucket"
  environment = "prod"
}
