 # Day 12 – Introduction to n8n

## Overview

Today, I explored n8n, a visual workflow automation platform that allows us to connect different applications, APIs, and AI models without writing extensive boilerplate code.

I built my first AI-powered workflow using n8n and connected it to Groq.

## What I Learned

### 1. What is n8n?
n8n is a node-based workflow automation tool. It allows us to build workflows by connecting different nodes visually.

### 2. Triggers vs Action Nodes
- **Trigger nodes:** Start a workflow. Examples include Manual Trigger, Schedule Trigger, and Webhook.
- **Action nodes:** Perform operations after a workflow starts, such as fetching API data or processing information.

### 3. JSON Data Flow
Each node receives and passes data as JSON items. The output of one node becomes the input of the next node.

### 4. Expressions
Expressions allow us to dynamically access and use data from previous nodes.

Example:
`{{ $json.title }}`

This extracts the title field from the incoming JSON data.

## Workflow Built

I created a four-node workflow:

1. **Manual Trigger** – Starts the workflow manually.
2. **HTTP Request** – Fetches Japanese language information from Wikipedia.
3. **Edit Fields** – Extracts the title and summary using expressions.
4. **Basic LLM Chain** – Uses Groq to generate three beginner-friendly bullet points.

## Result

Successfully executed the workflow and generated three bullet points about the Japanese language using the fetched Wikipedia information.

## Key Takeaway

Unlike building prompt chains entirely in Python, n8n allows us to visually connect APIs, data-processing nodes, and LLMs to create AI workflows with less boilerplate code.