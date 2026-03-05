sections = {
    "executive_summary": "Based on the following business plan, write a professional Executive Summary:\n\n{plan}",
    "market_analysis": "Based on the following business plan, write a detailed Market Analysis including market size, trends and competitors:\n\n{plan}",
    "products_and_services": "Based on the following business plan, write a Products and Services section describing what the business offers:\n\n{plan}",
    "target_audience": "Based on the following business plan, write a Target Audience section describing the ideal customers:\n\n{plan}",
    "financial_overview": "Based on the following business plan, write a Financial Overview including costs, revenue and projections:\n\n{plan}",
    "swot_analysis": "Based on the following business plan, write a SWOT Analysis with Strengths, Weaknesses, Opportunities and Threats:\n\n{plan}",
}

def get_prompt(section_name, extracted_text):
    prompt_template = sections.get(section_name)
    if not prompt_template:
        raise ValueError(f"Invalid section name: {section_name}")
    return prompt_template.format(plan=extracted_text)

