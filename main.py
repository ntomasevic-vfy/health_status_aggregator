from dotenv import load_dotenv, find_dotenv
from data.generator.generate_pbi_data import GeneratePBIData

load_dotenv()

def main():
    generate_data = GeneratePBIData()
    generate_data.generate_metadata()

main()