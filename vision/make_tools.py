from ultralytics import YOLO

model = YOLO("yolov8s-world.pt")
model.set_classes(["person", "hammer", "screwdriver", "wrench", "pliers", "trident"])
model.save("tools.pt")
print("Saved tools.pt")