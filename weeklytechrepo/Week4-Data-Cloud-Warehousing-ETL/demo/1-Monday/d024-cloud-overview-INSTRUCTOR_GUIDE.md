# Demo: Cloud Computing Overview

## Demo Type: Conceptual (Architectural)

This demo provides a visual walkthrough of cloud computing concepts with live console exploration of the major providers.

## Learning Objectives

- Visualize cloud computing architecture layers
- Compare service models (IaaS, PaaS, SaaS) through diagrams
- Navigate cloud provider consoles
- Understand the shared responsibility model

## Prerequisites

- Access to GCP Console (primary)
- Optional: AWS and Azure console access for comparison
- Projector/screen for live demo

## Time Estimate

30-40 minutes

---

## Phase 1: The Concept (Whiteboard/Diagram)

**Time:** 15 mins

### Step 1: Cloud Service Models Pyramid

Open `diagrams/cloud-service-models.mermaid` or draw on whiteboard:

```
        +------------------+
        |      SaaS        |  <- Gmail, Salesforce
        |  (Applications)  |     User manages: Data only
        +------------------+
        |      PaaS        |  <- App Engine, Heroku
        |  (Platform)      |     User manages: Code + Data
        +------------------+
        |      IaaS        |  <- EC2, Compute Engine
        | (Infrastructure) |     User manages: OS + Code + Data
        +------------------+
        |   On-Premise     |  <- Your data center
        | (Everything)     |     User manages: EVERYTHING
        +------------------+
```

**Discussion Points:**

1. "As we move up, what happens to our responsibility?"
2. "What happens to our control?"
3. "Which layer do you think most companies start with when migrating?"

### Step 2: Shared Responsibility Model

Draw or display:

```
+---------------------------+---------------------------+
|    Cloud Provider         |        Customer           |
|    Responsibility         |        Responsibility     |
+---------------------------+---------------------------+
| Physical security         | Data classification       |
| Network infrastructure    | Access management         |
| Hypervisor                | Application security      |
| Hardware maintenance      | Operating system (IaaS)   |
+---------------------------+---------------------------+
```

**Key Question:** "If your database gets hacked because of a weak password, who is responsible?"

### Step 3: Major Providers Comparison

Display the three-column comparison:

| Capability | AWS | Azure | GCP |
|------------|-----|-------|-----|
| Compute | EC2 | VMs | Compute Engine |
| Serverless | Lambda | Functions | Cloud Functions |
| Object Storage | S3 | Blob Storage | Cloud Storage |
| Data Warehouse | Redshift | Synapse | BigQuery |
| Container Orchestration | EKS | AKS | GKE |

**Discussion:** "These are essentially the same services with different names. The skills transfer."

---

## Phase 2: Live Console Exploration

**Time:** 15-20 mins

### Step 1: GCP Console Tour

1. Navigate to <https://console.cloud.google.com>
2. Walk through the main sections:
   - **Compute Engine** - "This is IaaS - you get a virtual machine"
   - **App Engine** - "This is PaaS - just deploy your code"
   - **Cloud Storage** - "Object storage, like a giant file system"
   - **BigQuery** - "This is where we'll spend most of our time this week"

### Step 2: Project Structure

Show the hierarchy:

```
Organization (optional)
  |
  +-- Folder (optional)
        |
        +-- Project  <- This is where resources live
              |
              +-- Resources (VMs, Buckets, etc.)
```

**Key Point:** "Everything in GCP lives inside a Project. Think of it as a container for billing and permissions."

### Step 3: BigQuery Quick Preview

1. Navigate to BigQuery
2. Show the public datasets
3. Run a simple query:

```sql
SELECT name, SUM(number) as total
FROM `bigquery-public-data.usa_names.usa_1910_2013`
WHERE state = 'CA'
GROUP BY name
ORDER BY total DESC
LIMIT 10;
```

**Highlight:** "Notice - no server to configure, no cluster to manage. This is serverless analytics."

---

## Wrap-Up Discussion

**Time:** 5 mins

1. "Based on what you saw, where would BigQuery fit in our service model pyramid?"
2. "What problems do you think serverless solves for data engineers?"
3. "Tomorrow we'll dive into big data concepts. Think about how cloud enables processing data at scale."

## Instructor Notes

- If students have AWS/Azure experience, acknowledge that the concepts transfer
- Emphasize that we're using GCP because BigQuery is excellent for learning SQL analytics
- Have students bookmark the BigQuery public datasets for later exploration
- Remind students to check their free tier credits if using personal accounts
