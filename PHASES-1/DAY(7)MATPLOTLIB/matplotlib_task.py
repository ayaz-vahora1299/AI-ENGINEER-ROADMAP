import matplotlib.pyplot as plt

epochs = [1, 2, 3, 4, 5]
loss = [0.95, 0.70, 0.45, 0.30, 0.22]

plt.plot(epochs, loss, marker="o", color="green")
plt.title("My First AI Training Loss")
plt.xlabel("Epochs (Training Steps)")
plt.ylabel("Loss (Error)")
plt.grid(True)
plt.savefig("loss_chart.png")
plt.show()
