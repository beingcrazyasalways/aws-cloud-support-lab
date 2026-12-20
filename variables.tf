variable "aws_region" {
  type    = string
  default = "ap-south-1"
}

variable "vpc_cidr" {
  type    = string
  default = "10.20.0.0/16"
}

variable "app_port" {
  type    = number
  default = 8080
}

variable "ami_id" {
  type        = string
  description = "AMI ID for the app tier. Choose a current Amazon Linux AMI for the region before applying."
}

variable "instance_type" {
  type    = string
  default = "t3.micro"
}

variable "db_instance_class" {
  type    = string
  default = "db.t3.micro"
}

variable "db_username" {
  type    = string
  default = "appadmin"
}

variable "db_password" {
  type      = string
  sensitive = true
}

variable "assets_bucket_name" {
  type        = string
  description = "Globally unique S3 bucket name for lab assets."
}

variable "common_tags" {
  type = map(string)
  default = {
    Project = "aws-cloud-support-lab"
    Owner   = "Suryansh Thakur"
    Purpose = "cloud-support-learning"
  }
}
