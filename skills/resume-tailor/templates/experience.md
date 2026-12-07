# Experience List

The only source of facts for resumes and cover letters. Claude never uses a fact, number, title, date or tool that is not written here. Every line in this file is current; retired lines live in `experience_archive.md`, which is never used.

Replace everything from "Global rules" down with your own experience. Alex Rivera is a fictional example.

## How to use this file

Priority, highest first. When two lines disagree, the higher one wins.
1. **Global rules:** fact decisions that apply across entries.
2. **Facts** and **Cautions** inside an entry: the verified record for that job or project.
3. **Line bank** inside an entry (optional): phrasings already used on past resumes. Reword freely, but keep every number and claim inside the Facts and Cautions.
4. **Open questions** (end of file): not used until you settle them.

Each job or research entry starts with a **Resume header** (the title, dates and location to print) and a **Default** line (whether it goes on a resume by default; standing preferences in `profile.md` win).

Source tags at the end of a line say where a fact came from: (resume), (interview), (performance review), (paper draft), (GitHub).

Adding facts: put new lines under the right entry's Facts, with a source tag. If a new fact replaces an old one, move the old line to `experience_archive.md` under the same entry with the date and reason. If the decision applies across entries, add it to Global rules.

## Global rules

- Northwind runtime: use "4 hours to 35 minutes", never the percentage.

## Profile and education

- **Degree:** State University, B.S. Computer Science, Minor in Statistics, September 2023 - June 2027, Springfield, IL. (resume)
- **GPA:** 3.82, Dean's List. (transcript)

## Skills

- **Languages:** Python, C++, Go, SQL, TypeScript, Java
- **ML & Data:** PyTorch, scikit-learn, ONNX Runtime, pandas, LoRA, pgvector
- **Backend & Cloud:** FastAPI, Node, gRPC, Postgres, AWS (Lambda, S3), Docker, GitHub Actions, WebSockets
- **Concepts:** distributed systems, Raft, REST APIs, CI/CD, model quantization, schema validation, integration testing

## Experience (newest start date first)

### Northwind Analytics: Software Engineering Intern

- **Resume header:** Software Engineering Intern, Northwind Analytics, June 2026 - September 2026, Chicago, IL.
- **Default:** yes.

**Facts**
- Built a Python ETL service on AWS Lambda that ingests 3M+ retail events/day into Postgres. (interview)
- Cut nightly report runtime from 4 hours to 35 minutes by replacing row-by-row inserts with COPY batches. (interview)
- Added schema validation with pydantic; caught 1,200+ malformed records/week before they reached dashboards. (interview)
- Wrote integration tests in pytest that raised service coverage from 41% to 87%; the tests gate every deploy in CI. (interview)

### Contoso Robotics: Machine Learning Intern

- **Resume header:** Machine Learning Intern, Contoso Robotics, January 2026 - May 2026, Remote.
- **Default:** yes.

**Facts**
- Trained a PyTorch object detector for warehouse shelves on 18,000 labeled images; mAP@0.5 of 0.91. (interview)
- Quantized the model to INT8 with ONNX Runtime, cutting edge inference latency from 120 ms to 38 ms. (interview)
- Built a labeling QA script that flagged 6% of training labels as inconsistent; flagged labels were relabeled before retraining. (interview)
- Wrote a FastAPI inference service with request batching that serves 250 requests/s on one GPU. (interview)

**Cautions**
- No final result on the held-out site yet (see Open questions).

### Tailspin Logistics: Software Engineering Intern

- **Resume header:** Software Engineering Intern, Tailspin Logistics, June 2025 - August 2025, Denver, CO.
- **Default:** yes.

**Facts**
- Built a TypeScript route-status API on Node and Postgres serving 40K requests/day to 12 warehouse dashboards. (interview)
- Replaced a polling job with Postgres LISTEN/NOTIFY, cutting status update lag from 60 s to under 2 s. (interview)
- Containerized 3 services with Docker and moved their deploys to GitHub Actions, removing manual releases. (interview)

### State University IT Help Desk: Student Technician

- **Resume header:** Student Technician, State University IT Help Desk, September 2023 - May 2025, Springfield, IL.
- **Default:** only for IT or support postings.

**Facts**
- Resolved 40+ tickets/week across Windows, macOS and network issues. (resume)
- Wrote a PowerShell script that automated lab image checks for 300 machines. (resume)

## Research and student teams

### State University NLP Lab: Undergraduate Researcher

- **Resume header:** Undergraduate Researcher, State University NLP Lab, September 2025 - Present, Springfield, IL.
- **Default:** yes.

**Facts**
- Fine-tuned a 350M-parameter transformer with LoRA for clinical note classification; macro-F1 0.84 vs 0.71 baseline. (paper draft)
- Built an evaluation harness that runs 5-fold CV across 12 model/prompt configurations; runs are reproducible from a config file. (interview)
- Co-authoring a paper draft on the results; ran ablations over 4 LoRA ranks to pick the deployed configuration. (paper draft)

**Cautions**
- The paper is a draft: never write "published" or name a venue.

### Solar Car Team: Software Lead

- **Resume header:** Software Lead, Solar Car Team, October 2023 - Present, Springfield, IL.
- **Default:** yes.

**Facts**
- Lead a 6-person software sub-team; wrote telemetry firmware in C++ streaming 40 sensors at 10 Hz to the pit crew. (interview)
- Built a live race dashboard in TypeScript over WebSockets used by the strategy crew at 3 competitions. (interview)
- Added CAN bus fault detection that caught 2 battery sensor failures during testing before race day. (interview)

## Projects

### Distributed Key-Value Store (Go, Raft, gRPC)
- Implemented Raft leader election and log replication; survives 2 of 5 node failures with no data loss. (GitHub)
- Benchmarked 18K writes/s on a 5-node local cluster; documented latency and throughput tradeoffs in the README. (GitHub)
- Wrote a fault-injection test suite that kills and partitions nodes at random across 500 runs; found and fixed 3 split-brain bugs. (GitHub)

### Course Search Assistant (Python, FastAPI, pgvector, OpenAI API)
- Built a RAG assistant over 4,000 course descriptions; used by 900+ students in its first term. (interview)
- Cut answer latency from 2.4 s to 0.9 s with embedding caching and HNSW indexes. (interview)
- Added citation links to the source course page on every answer; wrong-course reports fell from 9% to 2% of answers. (interview)

### Neural Network From Scratch (C++, Eigen, GoogleTest)
- Implemented backpropagation, Adam and batch norm without ML libraries; 97.8% MNIST test accuracy. (GitHub)
- Profiled and vectorized matrix ops for a 6x training speedup. (GitHub)
- Wrote gradient checks against finite differences for every layer, with unit tests in GoogleTest. (GitHub)

## Publications and awards

- (none yet)

## Open questions

- **Contoso Robotics:** final mAP on the held-out site is not yet reported. Do not claim it.
