import pandas as pd
import subprocess

mod = input("ingrese modelo: ")

new_id = input("Ingrese ID inicial, formato XXXXXX: ")
orig_id = new_id

cant = int(input("Ingrese cantidad de equipos a grabar: "))

port = input("Ingrese puerto")

for i in range(cant):
    print ("iteration: ")
    print(i)

    new_id = "00" + str(int(orig_id)+i)
    confirm = input(f"Grabar {mod} ID {new_id}? Enter para continuar")
    df = pd.read_csv('ids.csv', dtype = str)
    df.at[1, 'value'] = new_id
    df.drop(columns=['Unnamed: 4'], inplace=True)

    df.to_csv("new_ids.csv", index=False);


    subprocess.run(["powershell", "python nvs_partition_gen.py --input new_ids.csv --output nvs.bin --size 0x5000"])
    print(f"python -m esptool --chip esp32 --port {port} --baud 921600 write-flash 0x1000 bootloader.bin 0x8000 partitions.bin 0x9000 nvs.bin 0xe000 boot_app0.bin 0x10000 {mod}/firmware.bin")

    subprocess.run(["powershell", f"python -m esptool --chip esp32 --port {port} --baud 921600 write-flash 0x1000 bootloader.bin 0x8000 partitions.bin 0x9000 nvs.bin 0xe000 boot_app0.bin 0x10000 {mod}/firmware.bin"])
