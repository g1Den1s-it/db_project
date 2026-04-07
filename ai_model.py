import torch
import torch.nn.functional as F
from torch_geometric.nn import GCNConv

class CourseRecommenderGCN(torch.nn.Module):
    """
    Graph Convolutional Network for Course Recommendation (Link Prediction).
    """
    def __init__(self, num_node_features: int, hidden_channels: int):
        super(CourseRecommenderGCN, self).__init__()
        # Initialize two Graph Convolutional layers
        self.conv1 = GCNConv(num_node_features, hidden_channels)
        self.conv2 = GCNConv(hidden_channels, hidden_channels)

    def encode(self, x: torch.Tensor, edge_index: torch.Tensor) -> torch.Tensor:
        """
        Generates node embeddings based on features and graph topology.
        """
        x = self.conv1(x, edge_index)
        x = F.relu(x)
        x = F.dropout(x, p=0.5, training=self.training)
        x = self.conv2(x, edge_index)
        return x

    def decode(self, z: torch.Tensor, edge_label_index: torch.Tensor) -> torch.Tensor:
        """
        Predicts the likelihood of a link between node pairs 
        using the dot product of their embeddings.
        """
        src = z[edge_label_index[0]]
        dst = z[edge_label_index[1]]
        return (src * dst).sum(dim=-1)

    def forward(self, x: torch.Tensor, edge_index: torch.Tensor, edge_label_index: torch.Tensor) -> torch.Tensor:
        """
        Forward pass combining encode and decode steps.
        """
        z = self.encode(x, edge_index)
        return self.decode(z, edge_label_index)
