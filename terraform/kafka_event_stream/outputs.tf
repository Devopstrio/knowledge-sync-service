output "msk_cluster_arn" {
  description = "AWS MSK Kafka Cluster ARN"
  value       = aws_msk_cluster.cdc_kafka_stream.arn
}
