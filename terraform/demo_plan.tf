terraform {
  required_providers {
    local = {
      source  = "hashicorp/local"
      version = "~> 2.5"
    }
  }
}

resource "local_file" "demo_plan_file" {
  filename = "${path.module}/demo_plan.txt"
  content  = "terraform demo"
}
