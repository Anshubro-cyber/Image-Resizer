import cv2

# Load the image
image = cv2.imread('example.jpg')

# Check if the image was loaded correctly
if image is None:
    print("Error: Image not found or cannot be opened.")
    exit()

# Print original image dimensions
print(f"Original Image Dimensions: {image.shape}")  # (Height, Width, Channels)

# Define three predefined sizes (width x height)
sizes = [(800, 600), (400, 300), (224, 224)]

# Process each size
for i, size in enumerate(sizes):
    # Resize the image
    resized_image = cv2.resize(image, size)
    
    # Convert to grayscale (optional enhancement)
    gray_image = cv2.cvtColor(resized_image, cv2.COLOR_BGR2GRAY)
    
    # Display the resized grayscale image
    window_name = f"Resized Image {i+1} - {size[0]}x{size[1]}"
    cv2.imshow(window_name, gray_image)
    
    # Wait for key press
    print(f"Displaying {window_name}. Press 's' to save or any other key to skip.")
    key = cv2.waitKey(0)
    
    # Check if the "S" key was pressed to save the image
    if key == ord('s'):
        filename = f"resized_{size[0]}x{size[1]}.jpg"
        cv2.imwrite(filename, gray_image)
        print(f"Saved: {filename}")
    else:
        print("Skipped saving this image.")
    
    # Close the current window
    cv2.destroyWindow(window_name)

# Close all windows
cv2.destroyAllWindows()

print("Processing complete.")
