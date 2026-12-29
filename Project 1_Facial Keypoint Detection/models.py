import torch
import torch.nn as nn
import torch.nn.functional as F
import torch.nn.init as I


class Net(nn.Module):

    def __init__(self):
        super(Net, self).__init__()
        
        # input 1x224x224
        self.conv1 = nn.Conv2d(1, 32, 5, padding=2)  #32x224x224
        self.pool1 = nn.MaxPool2d(4, 4)              #32x56x56
       
        self.conv2 = nn.Conv2d(32, 64, 3, padding=1) #64x56x56
        self.pool2 = self.pool1             #64x14x14

        self.lin1 = nn.Linear(64*14*14,500)
        self.lin2 = nn.Linear(500,68*2)

       
        self.dropout1 = nn.Dropout(0.1)
        self.dropout2 = nn.Dropout(0.2)
        self.dropout3 = nn.Dropout(0.3)

        
    def forward(self, x):
        
        x = self.dropout1(self.pool1(F.relu(self.conv1(x))))
        x = self.dropout2(self.pool2(F.relu(self.conv2(x))))
        
        x = x.view(x.size(0), -1) # flatten
        
        x = self.dropout3(F.relu(self.lin1(x)))
        x = self.lin2(x)
        
        return x
