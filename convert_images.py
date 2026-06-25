import img2pdf
import os

input_folder = r"C:\Users\Administrator\Documents\Jhuls_Files\Al_Shurooq_Docs\Accounting_Dept\ImageToPdf"
output_folder = r"C:\Users\Administrator\Documents\Jhuls_Files\Al_Shurooq_Docs\Accounting_Dept\PdfInvoices\May"

os.makedirs(output_folder, exist_ok=True)

for filename in sorted(os.listdir(input_folder)):
    if filename.lower().endswith((".jpg", ".jpeg", ".png")):
        input_path = os.path.join(input_folder, filename)
        output_path = os.path.join(
            output_folder, filename.rsplit(".", 1)[0] + ".pdf")

        with open(output_path, "wb") as f:
            f.write(img2pdf.convert(input_path))

        print(f"✓ {filename} -> {os.path.basename(output_path)}")

print("Done!")
