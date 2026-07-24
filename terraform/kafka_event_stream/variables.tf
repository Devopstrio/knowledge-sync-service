variable "aws_region" {
  type    = string
  default = "us-east-1"
}

variable "subnet_ids" {
  type    = list(string)
  default = ["subnet-0123456789abcdef0", "subnet-0fe0123456789abcd", "subnet-0a1b2c3d4e5f67890"]
}
