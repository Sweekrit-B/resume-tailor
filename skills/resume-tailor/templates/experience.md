# Experience List

The only source of facts for resumes and cover letters. Claude never uses a fact, number, title, date or tool that is not written here.

Conventions:
- One fact per line, under the employer, project or section it belongs to.
- Add the source in parentheses at the end of a line when it helps: (resume), (interview), (performance review), (paper).
- When a fact changes, tag the old line `[SUPERSEDED, do not use]` and add the new one. Never delete history.
- Record decisions in RESOLVED BY YOU. They win over any older line.
- Put anything uncertain in STILL OPEN. Claude will not use it until you settle it.

Replace everything below with your own experience. Alex Rivera is a fictional example.

## EDUCATION
- State University, B.S. Computer Science, Minor in Statistics, September 2023 - June 2027, Springfield, IL (resume)
- GPA 3.82, Dean's List (transcript)

## EXPERIENCE

### Northwind Analytics, Software Engineering Intern, Chicago, IL, June 2026 - September 2026
- Built a Python ETL service on AWS Lambda that ingests 3M+ retail events/day into Postgres (interview)
- Cut nightly report runtime from 4 hours to 35 minutes by replacing row-by-row inserts with COPY batches (interview)
- Added schema validation with pydantic; caught 1,200+ malformed records/week before they reached dashboards (interview)
- Wrote integration tests in pytest that raised service coverage from 41% to 87%; the tests gate every deploy in CI (interview)
- [SUPERSEDED, do not use] Cut report runtime by 80% (old resume wording)

### Contoso Robotics, Machine Learning Intern, Remote, January 2026 - May 2026
- Trained a PyTorch object detector for warehouse shelves on 18,000 labeled images; mAP@0.5 of 0.91 (interview)
- Quantized the model to INT8 with ONNX Runtime, cutting edge inference latency from 120 ms to 38 ms (interview)
- Built a labeling QA script that flagged 6% of training labels as inconsistent; flagged labels were relabeled before retraining (interview)

### State University IT Help Desk, Student Technician, Springfield, IL, September 2023 - May 2025
- Resolved 40+ tickets/week across Windows, macOS and network issues (resume)
- Wrote a PowerShell script that automated lab image checks for 300 machines (resume)

## RESEARCH & STUDENT TEAMS

### State University NLP Lab, Undergraduate Researcher, Springfield, IL, September 2025 - Present
- Fine-tuned a 350M-parameter transformer with LoRA for clinical note classification; macro-F1 0.84 vs 0.71 baseline (paper draft)
- Built an evaluation harness that runs 5-fold CV across 12 model/prompt configurations; runs are reproducible from a config file (interview)

### Solar Car Team, Software Lead, Springfield, IL, October 2023 - Present
- Lead a 6-person software sub-team; wrote telemetry firmware in C++ streaming 40 sensors at 10 Hz to the pit crew (interview)

## PROJECTS

### Distributed Key-Value Store | Go, Raft, gRPC
- Implemented Raft leader election and log replication; survives 2 of 5 node failures with no data loss (GitHub)
- Benchmarked 18K writes/s on a 5-node local cluster; documented latency and throughput tradeoffs in the README (GitHub)

### Course Search Assistant | Python, FastAPI, pgvector, OpenAI API
- Built a RAG assistant over 4,000 course descriptions; used by 900+ students in its first term (interview)
- Cut answer latency from 2.4 s to 0.9 s with embedding caching and HNSW indexes (interview)

### Neural Network From Scratch | C++, Eigen
- Implemented backpropagation, Adam and batch norm without ML libraries; 97.8% MNIST test accuracy (GitHub)
- Profiled and vectorized matrix ops for a 6x training speedup (GitHub)

## SKILLS
- Languages: Python, C++, Go, SQL, TypeScript, Java
- ML & Data: PyTorch, scikit-learn, ONNX Runtime, pandas, LoRA, pgvector
- Backend & Cloud: FastAPI, gRPC, Postgres, AWS (Lambda, S3), Docker, GitHub Actions
- Concepts: distributed systems, Raft, REST APIs, CI/CD, model quantization, schema validation, integration testing

## PUBLICATIONS & AWARDS
- (none yet)

## RESOLVED BY YOU
- Northwind runtime line: use "4 hours to 35 minutes", not the percentage.

## STILL OPEN
- Contoso Robotics: final mAP on the held-out site not yet reported. Do not claim it.
