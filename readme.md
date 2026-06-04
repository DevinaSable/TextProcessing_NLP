* Backend + background is thin and replaceable

* Agent service is pure logic --(easy to test)

* OCR service can scale independently (GPU/CPU heavy * if required)

* Integration service isolates external failures-- (with retry and tracking)


workspace/
│
├── backend-service/        # APIs + pipeline orchestration (NO business rules)
├── agent-service/          # all agents + business rules
├── ocr-service/            # OCR + LLM prompts
├── integration-service/    # ServiceNow, Workday, SAP
├── shared/
└── infra/


--->> Backend_Pipeline Service


backend-service/
│
├── app/
│   ├── main.py                         # Trigger endpoint (remove if made automated)
│   ├── config.py
│
│   ├── routers/
│   │   └── worker.py                 # run_pipeline logic
│
│   ├── orchestrators/
│   │   └── orchestrator_agent.py              # FULL PIPELINE FLOW
│
│   ├── clients/                        # service-to-service calls or easy imports
│   │   ├── agent_client.py
│   │   ├── ocr_client.py
│   │   └── integration_client.py
│
│   ├── schemas/
│   │   ├── request.py.           # not in scope for now
│   │   └── response.py
│
│   └── utils/
│       └── logger.py


-->> workflow Agent service

agent-service/
│
├── app/
│
│   ├── agents/
│   │   ├── read_ticket_agent.py      # to be separated
│   │   ├── prevalidation_agent.py.   # in place
│   │   ├── pre_validation_agent.py.   #in place   
│   │   ├── business_rule_agent.py.    # inplace
│   │   └── payload_agent.py.         # to be separated
│ 
│   ├── services/                    # business logic for business rules
│   │   ├── validation_service.py
│   │   ├── delay_service.py
│   │   └── business_rules_engine.py
│
│   ├── api/
│   │   └── agent_routes.py      # exposes agent endpoints (optional) or easy imports



-->> OCR service  

ocr-service/
│
├── app/
│
│   ├── services/
│   │   ├── ocr_engine.py
│   │   ├── llm_prompt_service.py   # your prompts
│   │   └── parser.py
│
│   ├── api/
│   │   └── ocr_routes.py



--------------------------------------- Integration Service ------------------

integration-service/
│
├── app/
│   ├── services/
│   │   ├── servicenow/
│   │   │   ├── client.py         # ServiceNow Ticket Read / Update
│   │   │   └── service.py
│   │   │
│   │   ├── workday/
│   │   │   ├── client.py         # Employee record verification
│   │   │   └── service.py
│   │   │
│   │   └── sap/
|   |        ├── client.py         # SAP 
│   │        └── service.py