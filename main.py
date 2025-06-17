from dotenv import load_dotenv, find_dotenv
from data.generator.generate_pbi_data import PBIDataGenerator

load_dotenv()

def main():
    generate_data = PBIDataGenerator()
    generate_data.generate_metadata()

main()