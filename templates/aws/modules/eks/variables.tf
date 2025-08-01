variable "cluster_name" { default = "my-eks-cluster" }
variable "role_arn" { description = "IAM role ARN for EKS" }
variable "subnet_ids" { type = list(string) }

