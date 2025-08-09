import os
import requests
from dotenv import load_dotenv

load_dotenv()


def scrape_linkedin_profile(linkedin_profile_url : str, mock: bool = False):
    '''Manually scrape the information from linkedin profile'''
    if mock:
        linkedin_profile_url = "https://gist.githubusercontent.com/mahidhar404/aa9ead94f83fed7a3c45b20641ef5e9f/raw/3f7dfd85c56a83753351a7523c1a7d06ac31b2ad/gistfile1.txt"
        response = requests.get(
            linkedin_profile_url, 
            timeout= 10,
        )
    else:
        api_endpoint = "https://api.scrapin.io/enrichment/profile"
        params = {
            "apikey" : os.environ["SCRAPIN_API_KEY"],
            "linkedInUrl" : linkedin_profile_url,
        }

        response = requests.get(
            api_endpoint,
            params = params,
            timeout= 10,
        )

    data = response.json().get("person")
    # data = {
    #     k: v
    #     for k, v in data.items()
    #     if v not in ([], "", "", None) and k not in ["certifications"]
    # }

    return data

if __name__ == "__main__":
    print(
        scrape_linkedin_profile(
            linkedin_profile_url="https://www.linkedin.com/in/mahidhar-gedela/",
            )
    )


