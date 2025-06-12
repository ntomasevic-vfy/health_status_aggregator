from dotenv import load_dotenv, find_dotenv
from data.generator.generate_pbi_data import GeneratePBIData

load_dotenv()

def main():
    generate_data = GeneratePBIData()
    generate_data(["json", "csv"], num_of_reports=100, batch_size=20)
    
    # generate_data(["json"], num_of_reports=34) 
    # generate_data(["csv"], num_of_reports=20) 
    

main()