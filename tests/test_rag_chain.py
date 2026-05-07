def test_rag_chain_creation():
    from awr_rag_v2 import create_range_report_chain, create_llm
    llm = create_llm()
    system_prompt, llm_obj = create_range_report_chain(llm)
    assert isinstance(system_prompt, str)