from dataclasses import dataclass


@dataclass
class EvaluationSample:
    role: str
    question: str
    reference_answer: str


EVALUATION_DATASET = [
    EvaluationSample(
        role="ceo",
        question="What is the maternity leave policy?",
        reference_answer=(
            "Employees receive up to 12 weeks of paid maternity leave, per the "
            "Maternity Benefit Ordinance and company policy. To apply, employees "
            "must submit their application via the HR portal with a medical "
            "certificate at least 8 weeks before their due date."
        ),
    ),
    EvaluationSample(
        role="ceo",
        question="How many annual leave days do employees receive?",
        reference_answer=(
            "Employees receive 22 annual leave days per year, accrued monthly, "
            "with up to 5 days of carry-over allowed."
        ),
    ),
    EvaluationSample(
        role="ceo",
        question="How can I apply for a reimbursement?",
        reference_answer=(
            "Employees must submit expense claims with original receipts through "
            "the expense portal within 30 days of incurring the expense. Claims "
            "are reviewed and approved by the reporting manager, then reimbursed "
            "in the next payroll cycle. Manager approval is additionally required "
            "for expenses above PKR 20,000."
        ),
    ),
    EvaluationSample(
        role="ceo",
        question="What are the company's standard working hours?",
        reference_answer=(
            "Standard working hours are 9:00 AM to 6:00 PM, Monday to Friday, "
            "including a 1-hour lunch break, with flexible timing available for "
            "eligible roles subject to manager approval."
        ),
    ),
    EvaluationSample(
        role="ceo",
        question="Explain the onboarding process for new employees.",
        reference_answer=(
            "Onboarding happens in stages: pre-joining involves the offer letter "
            "and document submission; Day 1 includes a welcome session, HR "
            "induction, IT equipment setup, and introduction to a buddy/mentor; "
            "the first week covers policy orientation and compliance/data-security "
            "training; and the first month involves agreeing on probation "
            "objectives with the manager and regular check-ins during the "
            "typically 3-month probation period."
        ),
    ),
    EvaluationSample(
        role="ceo",
        question="How many days per week can employees work remotely?",
        reference_answer=(
            "Employees may work remotely up to 3 days per week, subject to "
            "manager approval; fully remote arrangements require senior "
            "leadership sign-off, and remote employees must be reachable during "
            "core hours of 11 AM to 4 PM local time."
        ),
    ),
    EvaluationSample(
        role="ceo",
        question="What is the notice period required for resignation?",
        reference_answer=(
            "The standard notice period is 30 days, submitted as a written "
            "resignation to the manager and HR, unless otherwise specified in "
            "the employee's offer letter."
        ),
    ),
    EvaluationSample(
        role="ceo",
        question="What is the tuition and certification reimbursement policy?",
        reference_answer=(
            "Employees can receive up to PKR 150,000 per year for approved, "
            "role-relevant courses or certifications, subject to manager and HR "
            "approval. Employees are generally expected to stay with the company "
            "for 12 months after reimbursement or repay a prorated amount."
        ),
    ),
    EvaluationSample(
        role="ceo",
        question="How much is the employee referral reward and when is it paid?",
        reference_answer=(
            "The employee referral reward is PKR 50,000, paid after the new hire "
            "referred completes 6 months with the company."
        ),
    ),
    EvaluationSample(
        role="ceo",
        question="How are harassment or bullying complaints handled?",
        reference_answer=(
            "There is zero tolerance for harassment or bullying. Complaints can "
            "be raised confidentially to HR or via the ethics hotline "
            "(ethics@acme-analytics.example). All reports are investigated "
            "promptly, and retaliation against good-faith reporters is strictly "
            "prohibited."
        ),
    ),
    EvaluationSample(
        role="ceo",
        question="When are performance reviews conducted?",
        reference_answer=(
            "Performance reviews are conducted bi-annually, in June and "
            "December, based on role-specific goals, competencies, and company "
            "values, including self-assessment, manager feedback, and calibration "
            "across teams."
        ),
    ),
    EvaluationSample(
        role="engineering",
        question="What is AcmeInsights and how many customers does it serve?",
        reference_answer=(
            "AcmeInsights is Acme Analytics' retail analytics SaaS platform that "
            "turns point-of-sale, inventory, and customer data into actionable "
            "decisions. It currently serves 340+ business customers across the "
            "Middle East and South Asia."
        ),
    ),
    EvaluationSample(
        role="engineering",
        question="What databases make up the data layer of the AcmeInsights architecture?",
        reference_answer=(
            "The data layer consists of PostgreSQL for tenant and transactional "
            "data, ClickHouse for analytical/OLAP queries, Redis for caching and "
            "session management, and Google Cloud Storage for reports, backups, "
            "and exports."
        ),
    ),
    EvaluationSample(
        role="engineering",
        question="What is the minimum unit test coverage required before a pull request can be reviewed?",
        reference_answer=(
            "Pull requests require automated checks to pass before review, "
            "including a minimum unit test coverage of 80%, along with linting "
            "and no critical Snyk vulnerabilities."
        ),
    ),
    EvaluationSample(
        role="engineering",
        question="How many approvals does a pull request need, and what deployment strategy is used in production?",
        reference_answer=(
            "Pull requests require at least two approvals (one peer and one "
            "senior engineer). Production releases are scheduled weekly, "
            "require manual approval, and use canary deployments."
        ),
    ),
    EvaluationSample(
        role="engineering",
        question="What are the Recovery Time Objective (RTO) and Recovery Point Objective (RPO) for disaster recovery?",
        reference_answer=(
            "The Recovery Time Objective (RTO) is 6 hours and the Recovery "
            "Point Objective (RPO) is 30 minutes, with semi-annual disaster "
            "recovery drills."
        ),
    ),
    EvaluationSample(
        role="engineering",
        question="What roles are defined under the RBAC system and what data can each access?",
        reference_answer=(
            "The defined roles are Admin (full access to all tenant and system "
            "configuration data), Engineering (access to architecture and "
            "technical docs, no unmasked customer PII), Data/Analytics "
            "(aggregated analytics with PII masked by default), Finance "
            "(billing and subscription data only), HR (employee data only, no "
            "customer/tenant data), and Customer Support (read-only, time-boxed "
            "and logged access to a specific tenant's data upon ticket "
            "assignment)."
        ),
    ),
    EvaluationSample(
        role="engineering",
        question="What are the target API latency, error rate, and uptime KPIs?",
        reference_answer=(
            "The key performance indicators are API latency P95 under 300ms, "
            "an error rate below 0.2% of requests, and 99.9% uptime, along with "
            "data ingestion freshness of under 15 minutes from source to "
            "dashboard."
        ),
    ),
    EvaluationSample(
        role="engineering",
        question="What severity-based remediation SLAs apply to security vulnerabilities?",
        reference_answer=(
            "Vulnerability remediation SLAs are: Critical within 24 hours, High "
            "within 7 days, Medium within 30 days, and Low addressed in the "
            "next release."
        ),
    ),
    EvaluationSample(
        role="engineering",
        question="What are the short-term engineering initiatives planned for H2 2026?",
        reference_answer=(
            "Short-term initiatives for H2 2026 include AI-powered insights "
            "(a natural-language query interface, anomaly detection, and "
            "automated restocking recommendations), expanded POS integrations "
            "with additional regional providers, and RBAC/governance "
            "enhancements with finer-grained, attribute-based access controls "
            "and expanded audit logging."
        ),
    ),
     EvaluationSample(
        role="marketing",
        question="What was Acme Analytics' total marketing spend in 2024, and how did it change year-over-year?",
        reference_answer=(
            "Total marketing spend in 2024 was PKR 62.0 million, up 28% from "
            "PKR 48.4 million in 2023, driven primarily by increased digital "
            "advertising and the launch of a regional trade event presence."
        ),
    ),
    EvaluationSample(
        role="marketing",
        question="Which marketing channel had the highest SQL conversion rate in 2024, and what was the rate?",
        reference_answer=(
            "Trade Events & Field Marketing had the highest SQL conversion "
            "rate for the full year at 19.8%, despite accounting for only "
            "22% of spend and 12% of leads."
        ),
    ),
    EvaluationSample(
        question="What brand attributes are most associated with AcmeInsights among survey respondents who recognized the brand?",
        role="marketing",
        reference_answer=(
            "Among aware respondents, AcmeInsights is most associated with "
            "being 'easy to use' (61%), 'good for small and mid-sized "
            "retailers' (54%), having 'reliable customer support' (47%), and "
            "'advanced forecasting features' (33%) — with forecasting "
            "ranking lower than expected given it's a key product "
            "differentiator."
        ),
    ),
    EvaluationSample(
        role="marketing",
        question="How did new customer acquisition break down by region in 2024?",
        reference_answer=(
            "Of 120 new customers acquired in 2024, 79 (66%) came from "
            "Pakistan (Karachi, Lahore, Islamabad, and other cities), 35 "
            "(29%) came from the UAE (Dubai, Abu Dhabi), and 6 (5%) came "
            "from other remote/distributed regions. UAE acquisition grew "
            "from 14% of new customers in 2023 to 29% in 2024."
        ),
    ),
    EvaluationSample(
        role="marketing",
        question="What were the key results of the Q4 2024 'AcmeInsights for Retail Season' campaign?",
        reference_answer=(
            "The campaign ran for 6 weeks (Nov 1 - Dec 15, 2024) on a PKR "
            "18.5 million budget across LinkedIn Ads, Google Search, Email "
            "Nurture, and Regional Retail Trade Events. It generated 1,240 "
            "leads, 410 Marketing Qualified Leads, 96 Sales Qualified Leads, "
            "and 22 closed-won deals, at a customer acquisition cost of PKR "
            "84,000 per closed deal."
        ),
    ),
    
    EvaluationSample(
        role="hr",
        question="How many employees are in the records, and how many departments are represented?",
        reference_answer=(
            "The employee records contain 100 employees spread across 13 "
            "departments, with Technology being the largest (17 employees), "
            "followed by Finance (10), and Compliance, Operations, HR, and "
            "Risk each with 8."
        ),
    ),
    EvaluationSample(
        role="hr",
        question="Which department has the highest average salary?",
        reference_answer=(
            "Marketing has the highest average salary among departments, at "
            "approximately PKR 411,537, followed by Compliance at "
            "approximately PKR 357,678. The overall average salary across "
            "all employees is approximately PKR 311,908."
        ),
    ),
    EvaluationSample(
        role="hr",
        question="What is the average attendance percentage across all employees?",
        reference_answer=(
            "The average attendance percentage across all 100 employees is "
            "approximately 90.45%."
        ),
    ),
    EvaluationSample(
        role="hr",
        question="How are employee performance ratings distributed across the workforce?",
        reference_answer=(
            "Of the 100 employees, performance ratings break down as: 16 "
            "employees rated 1, 24 rated 2, 20 rated 3, 23 rated 4, and 17 "
            "rated 5, on what appears to be a 1-5 scale."
        ),
    ),
    EvaluationSample(
        role="hr",
        question="Which office location has the most employees, and how many are based there?",
        reference_answer=(
            "Karachi has the most employees at 17, followed by Faisalabad "
            "(15), Rawalpindi (14), Peshawar (14), Lahore (13), Dubai (11), "
            "Multan (10), and Islamabad (6)."
        ),
    ),
]