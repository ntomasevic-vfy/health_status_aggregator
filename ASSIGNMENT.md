# Health Status Aggregator for Proactive Reporting

Automation candidate submitted by Marko Gajic.

# 1. Problem Statement and Introduction

Develop an AI-driven system that analyzes and aggregates health status data from Power BI reports. Each record has a predefined status ("Good," "Warning," or "Critical") along with a detailed free-text description. The solution must extract key indicators—such as timeline deviations, budget issues, and qualitative remarks—using an LLM, then compare its recommended health status with the predefined one. When the LLM’s confidence is below 85% or when the analysis is ambiguous, the system should invoke a Retrieval Augmented Generation (RAG) process to retrieve 3–5 similar historical cases for reanalysis. If the ambiguity persists, a human feedback simulation should be triggered. This integrated approach enables proactive decision-making for account managers and their superiors by generating comprehensive, multi-level reports.

# 2. Synthetic Data Generation and Format

Create a synthetic dataset that emulates real-world Power BI report data with at least 1,000 records. Each record must include the following fields:

*   `account_id`: Unique identifier (e.g., “ACC001”).
*   `project_id`: Unique project identifier (e.g., “PRJ001”).
*   `predefined_health`: Categorical value (“Good,” “Warning,” or “Critical”).
*   `free_text_details`: A variable-length description that includes clear examples (e.g., “On schedule and under budget”) as well as ambiguous or conflicting statements (e.g., “Delayed vendor input despite positive client feedback”). Comments should include varied language with occasional typographical errors, contradictory statements (for example, "Overall healthy but facing timeline risks"), and incomplete sentences to simulate real data.

Provide the dataset in both CSV and JSON formats, and include a metadata document that details the schema, field types, and value ranges. Use an LLM or defined templates to generate realistic variability and intentional edge cases.

# 3. Task Description and Implementation Approach

## Data Ingestion & Validation:

Develop a module to read the dataset and validate that each record adheres to the schema. Ensure that fields like predefined_health are within the expected range, and flag or log records with missing or inconsistent data.

## LLM-Based Free-Text Analysis:

Design a component that submits free_text_details to an LLM (e.g., GPT-4o) for extraction of key health indicators and a recommendation of a health status. The LLM should return a structured output (e.g., JSON) with:

*   A concise summary of the extracted indicators
*   A recommended health status
*   A confidence score
Flag any record where the recommended status does not match the predefined status or the confidence is below 85%.

Employ prompting techniques (e.g., chain-of-thought, routing, etc.) to correct LLM mistakes in classification.

## Retrieval Augmented Generation (RAG) Integration:

For flagged records, trigger a RAG process that performs a semantic search on a vector database of synthetic historical cases (structured similarly to the main dataset). Retrieve 3–5 relevant examples and feed this context into a follow-up LLM prompt to refine the recommendation. Persist any cases that remain ambiguous and simulate a human feedback loop by logging detailed review requests (including record ID, original input, confidence score, and retrieved examples).

## Aggregation and Reporting:

Aggregate processed data at the account and project levels. Calculate metrics such as the distribution of health statuses, counts of flagged mismatches, and trends over time. Generate:

*   Tabular reports (e.g., CSV exports)
*   Graphical representations (bar charts, pie charts)
Provide a REST API endpoint for retrieving reports and for submitting simulated human feedback for flagged records.

## Architectural Documentation:

Develop an architectural diagram that illustrates the system components and their interactions:

*   Data Ingestion & Validation
*   LLM-Based Free-Text Analysis
*   RAG Module for contextual augmentation
*   Aggregation & Reporting
*   Human Feedback Simulation
*   Highlight the process flow—from initial LLM analysis through RAG augmentation to refined output—while allowing flexibility for design optimizations.

# 4. Performance Evaluation and Metrics

Measure the solution with the following criteria:

*   Classification Accuracy: Achieve at least 90% accuracy (precision, recall, and F1 score) on a manually validated subset.
*   Processing Throughput: Ensure average processing time is ≤20 seconds per record, and the full dataset of 1,000 records is aggregated in under 15 minutes.
*   RAG Responsiveness: Confirm that each RAG query retrieves supplemental context within 1 second on average.
*   Edge Case and Ambiguity Handling: Verify that ambiguous records are properly flagged and logged with complete details, and that the simulated human feedback loop effectively informs reanalysis in subsequent iterations.