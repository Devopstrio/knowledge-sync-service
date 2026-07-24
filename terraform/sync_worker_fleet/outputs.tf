output "node_group_arn" {
  description = "Sync Worker Fleet Node Group ARN"
  value       = aws_eks_node_group.sync_worker_nodes.arn
}
