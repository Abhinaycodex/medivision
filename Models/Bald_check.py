import torch
import torch.nn as nn
import torch.optim as optim
from torchvision import datasets, transforms, models
from torch.utils.data import DataLoader, random_split
import os
import zipfile

# 1. Configuration
# Matches your specific file names
ZIP_FILENAME = 'archive.zip'
EXTRACT_TO = '.'           # Extract to current directory
DATASET_PATH = './data0330' # The folder inside the zip containing class folders
BATCH_SIZE = 32
LEARNING_RATE = 0.001
EPOCHS = 10
DEVICE = torch.device("cuda" if torch.cuda.is_available() else "cpu")

def setup_data():
    # Helper to unzip 'archive.zip' automatically
    if os.path.exists(ZIP_FILENAME):
        if not os.path.exists(DATASET_PATH):
            print(f"Unzipping {ZIP_FILENAME}...")
            with zipfile.ZipFile(ZIP_FILENAME, 'r') as zip_ref:
                zip_ref.extractall(EXTRACT_TO)
            print("Unzipped successfully!")
        else:
            print(f"Folder '{DATASET_PATH}' already exists. Skipping unzip.")
    else:
        print(f"Warning: {ZIP_FILENAME} not found. Ensure you uploaded it to Colab.")

def train():
    setup_data()
    print(f"Device: {DEVICE}")

    # 2. Data Preparation
    transform = transforms.Compose([
        transforms.Resize((224, 224)),
        transforms.RandomHorizontalFlip(),
        transforms.ToTensor(),
        transforms.Normalize([0.485, 0.456, 0.406], [0.229, 0.224, 0.225]) 
    ])

    # Load data from the 'data0330' folder
    try:
        full_dataset = datasets.ImageFolder(DATASET_PATH, transform=transform)
    except FileNotFoundError:
        print(f"Error: Could not find folder '{DATASET_PATH}'. Check your zip file structure.")
        return

    # Split: 80% Train, 20% Validation (Test)
    train_size = int(0.8 * len(full_dataset))
    val_size = len(full_dataset) - train_size
    train_data, val_data = random_split(full_dataset, [train_size, val_size])

    train_loader = DataLoader(train_data, batch_size=BATCH_SIZE, shuffle=True)
    val_loader = DataLoader(val_data, batch_size=BATCH_SIZE)

    print(f"Classes found: {full_dataset.class_to_idx}")
    print(f"Training on {train_size} images, Validating on {val_size} images")

    # 3. Model Setup (MobileNetV3 Small)
    model = models.mobilenet_v3_small(weights='DEFAULT')
    # Modify last layer for 2 classes (bald, notbald)
    model.classifier[3] = nn.Linear(model.classifier[3].in_features, 2)
    model = model.to(DEVICE)

    # 4. Training Loop
    criterion = nn.CrossEntropyLoss()
    optimizer = optim.Adam(model.parameters(), lr=LEARNING_RATE)

    print("\nStarting Training...")
    for epoch in range(EPOCHS):
        model.train()
        running_loss = 0.0
        
        for images, labels in train_loader:
            images, labels = images.to(DEVICE), labels.to(DEVICE)
            
            optimizer.zero_grad()
            outputs = model(images)
            loss = criterion(outputs, labels)
            loss.backward()
            optimizer.step()
            running_loss += loss.item()

        # Validation phase
        model.eval()
        correct = 0
        total = 0
        with torch.no_grad():
            for images, labels in val_loader:
                images, labels = images.to(DEVICE), labels.to(DEVICE)
                outputs = model(images)
                _, predicted = torch.max(outputs.data, 1)
                total += labels.size(0)
                correct += (predicted == labels).sum().item()
        
        acc = 100 * correct / total
        print(f"Epoch {epoch+1}/{EPOCHS} | Loss: {running_loss/len(train_loader):.4f} | Accuracy: {acc:.2f}%")

    # 5. Save Model
    torch.save(model.state_dict(), 'hairloss_model.pth')
    print("\nTRAINING COMPLETE. Model saved as 'hairloss_model.pth'.")
    print("Download this file to use in VSCode.")

if __name__ == "__main__":
    train()