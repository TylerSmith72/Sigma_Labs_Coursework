provider "aws" {
    region = "eu-west-2"
}

resource "aws_security_group" "database-security-group-tyler" {
    name = "c19-tyler-security-group"
    description = "Allow inbound traffic to an RDS instance on port 5432"
    vpc_id = "vpc-0f29b6a6ab918bcd5"

    ingress {
        description = "Postgres access from the internet"
        from_port = 5432
        to_port = 5432
        protocol = "tcp"
        cidr_blocks = ["0.0.0.0/0"]
    }
}

resource "aws_db_instance" "default" {
  allocated_storage    = 10
  identifier = "c19-tyler-rds"
  db_name              = var.DB_NAME
  engine               = "postgres"
  instance_class       = "db.t3.micro"
  username             = var.DB_USERNAME
  password             = var.DB_PASSWORD
  skip_final_snapshot  = true
  performance_insights_enabled = false
  publicly_accessible = true
  db_subnet_group_name = "c19-public-subnet-group"
  vpc_security_group_ids = [aws_security_group.database-security-group-tyler.id]
}