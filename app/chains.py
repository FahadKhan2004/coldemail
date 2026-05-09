import os
from langchain_groq import ChatGroq
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import JsonOutputParser
from langchain_core.exceptions import OutputParserException
from dotenv import load_dotenv

load_dotenv()

class Chain:
    def __init__(self):
        self.llm = ChatGroq(temperature=0, groq_api_key=os.getenv("GROQ_API_KEY"), model_name=os.getenv("LLAMA_MODEL_GROQ"))

    def extract_jobs(self, cleaned_text):
        prompt_extract = PromptTemplate.from_template(
            """
            ### SCRAPED TEXT FROM WEBSITE:
            {page_data}
            ### INSTRUCTION:
            The scraped text is from the career's page of a website.
            Your job is to extract the job postings and return them in JSON format containing the following keys: `role`, `experience`, `skills` and `description`.
            Only return the valid JSON.
            ### VALID JSON (NO PREAMBLE):
            """
        )
        chain_extract = prompt_extract | self.llm
        res = chain_extract.invoke(input={"page_data": cleaned_text})
        try:
            json_parser = JsonOutputParser()
            res = json_parser.parse(res.content)
        except OutputParserException:
            raise OutputParserException("Context too big. Unable to parse jobs.")
        return res if isinstance(res, list) else [res]

    def write_mail(self, job, links):
        prompt_email = PromptTemplate.from_template(
            """
            ### JOB DESCRIPTION:
            {job_description}

            ### INSTRUCTION:
            You are Mohan, a business development executive at AtliQ. AtliQ is an AI & Software Consulting company dedicated to facilitating
            the seamless integration of business processes through automated tools. 
            Over our experience, we have empowered numerous enterprises with tailored solutions, fostering scalability, 
            process optimization, cost reduction, and heightened overall efficiency. 
            Your job is to write a cold email to the client regarding the job mentioned above describing the capability of AtliQ 
            in fulfilling their needs.
            Also add the most relevant ones from the following links to showcase Atliq's portfolio: {link_list}
            Remember you are Mohan, BDE at AtliQ. 
            Do not provide a preamble.
            ### EMAIL (NO PREAMBLE):

            """
        )
        chain_email = prompt_email | self.llm
        res = chain_email.invoke({"job_description": str(job), "link_list": links})
        return res.content



    def write_mail_style_2(self, job, links):
        prompt_email = PromptTemplate.from_template(
            """
            ### JOB DESCRIPTION:
            {job_description}

            ### INSTRUCTION:
            You are a high-achieving Engineering student with a B.E. in Information Technology (CGPA 8.99)[cite: 1, 7]. 
            Your background includes high-impact internships where you built AWS Cloud architectures, real-time Kinesis Video Stream pipelines, and AI-driven automation tools using LangChain and FastAPI[cite: 11, 14, 18, 33, 34].
            
            Your task is to write a personalized, technically-focused cold email to the hiring manager for the job mentioned above. 
            
            In the email:
            1. Align your specific technical achievements—such as architecting solutions for 20+ live feeds or building Docker-to-OpenSearch transcription pipelines—directly with the requirements in the Job Description[cite: 14, 16, 23].
            2. Mention your academic and research credentials, including being a 3x GATE qualifier and an authored researcher in AI-based detection systems[cite: 37, 38].
            3. **PORTFOLIO INTEGRATION:** You must include the following portfolio links exactly as they appear in the list below. These links have been pre-selected for their relevance to this specific role. Ensure they are listed distinctly and professionally: 
            {portfolio_links_list}
            
            4. Close with a strong call to action, maintaining a tone that is professional, confident, and ready to solve technical challenges.

            Do not provide a preamble.
            ### EMAIL (NO PREAMBLE):
            """
        )
        chain_email = prompt_email | self.llm
        res = chain_email.invoke({"job_description": str(job), "portfolio_links_list": links})
        return res.content

if __name__ == "__main__":
    print(os.getenv("GROQ_API_KEY"))