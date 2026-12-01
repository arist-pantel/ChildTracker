# Team Effort Log
*In this section, add a heading for each team member, and under it add the sub headings "Sprint 1, Sprint 2, ..., Sprint N", as illustrated below.  Each team member can be responsible for writing their own section.*

## Delyth Nwakuna

*Edit the name above to match the name of the team member.  That team member is then responsible for this section.*

### Sprint 1 (e.g. University Week 3):
* *Include a URL to the most siginificant Tuleap tasks assigned to you in sprint 1, and state when (or whether) it was completed, and the hours spent.*
* https://csee-tuleap.essex.ac.uk/plugins/tracker/?aid=24095 This was the first task assigned to me, which is the insertion of data into the child tracker application
* *Example: “Task 2: [link to Tuleap task]. Assigned and completed in Sprint 1. I spent 1 hour implementing and testing the login validation. Relevant commit: [permalink].”*
* *Summarise up to three significant Tuleap tasks assigned to you in this sprint. For each, include a task link, your contribution, its completion status, and the actual hours you spent. Keep the full record of your tasks in Tuleap.*
* *Include relevant coding and non-coding contributions, such as requirements analysis, design, testing, documentation and team coordination. For coding contributions, include permalinks to the relevant commits in your Tuleap Git repository. For non-coding contributions, link to supporting records or documents where available.*
* *Include the relevant university week number(s) in each sprint subheading, using your team’s actual sprint schedule. Week 2 starts on 12th Oct 2026*

### Sprint 2 (e.g. University Week 4):

*Do the same for each fully completed sprint.*

## Aristomenis Pantelopoulos

### MVP storage task — University Weeks 4–6

My main task is [#24681 — MVP design requirement-Store data](https://csee-tuleap.essex.ac.uk/plugins/tracker/?aid=24681), which is assigned to me. I created it on 28 October 2026 and it is still **In Progress**. I have spent approximately **20 hours in total** on my contributions so far.

#### Database storage and testing

- I set up SQLite storage for child profiles and sleep records. I added the database tables and functions for saving entries, with checks for missing values, invalid dates and incorrect child IDs.
- I added an interactive storage demo so I could enter a sleep session and read the saved records back.
- I committed the child and sleep storage on 7 November 2026.
- I then worked on connecting the existing sleep input and child deletion code to the same database. I committed these changes on 11 November 2026.
- I added nappy storage with the options wet, soiled, mixed and dry. Each entry includes the child ID and the date and time of the change.
- I added temperature storage for Celsius and Fahrenheit readings, keeping the value and unit entered by the user. I also updated child deletion to include the new record types.
- I checked the storage using a temporary database. The checks covered saving and reading records after reopening the database, rejecting invalid entries and removing a child's related records.
- I committed the nappy and temperature changes on 12 November 2026. These storage changes are implemented, but the overall task is still In Progress because the application still needs further integration.

Relevant commits in the team's Tuleap Git repository

- [4f24cfbfe7 — Child profiles and sleep storage — 7 November 2026](https://csee-tuleap.essex.ac.uk/plugins/git/g201053/main?a=commit&h=4f24cfbfe78f7f8599dc80dcc894f434777c2217)
- [a1180bd53e — Shared database integration — 11 November 2026](https://csee-tuleap.essex.ac.uk/plugins/git/g201053/main?a=commit&h=a1180bd53eb0b61b10e10fcd3dd029a5db7e7727)
- [4744143c75 — Nappy and temperature storage — 12 November 2026](https://csee-tuleap.essex.ac.uk/plugins/git/g201053/main?a=commit&h=4744143c7532f0404dc48af20900ce56a88b3d06)

#### Design documentation

- I added the team's design document to the repository on 4 November 2026 so it was available alongside the code.
- The document covers the planned features and how users would move through the app.

[af00780c80 — Design document commit — 4 November 2026](https://csee-tuleap.essex.ac.uk/plugins/git/g201053/main?a=commit&h=af00780c803652d39c221693a0a5669c75e94b1d)

### Report preparation — University Week 9

- I put together the requirements and risk assessment using our planning document and Tuleap records.
- I included the six user stories, functional and non-functional requirements, a use case and feeding entry rules.
- I added the three risks with their owners, ratings and current statuses.

[Requirements and Risk Assessment](RequirementsAndRiskAssessment_2026.md)

### Time spent

I estimate that I have spent about 20 hours across these contributions. I have not recorded a separate hour total for each activity.



## Daniel Little

### MVP Design Requirement - Withdrawing data - University week 3 - 9

* I was tasked with the [#24094 MVP Design Requirement - Withdrawing Data](https://csee-tuleap.essex.ac.uk/plugins/tracker/?aid=24094)
* This task is still being worked on and I have spent 10 hours on this project so far.

### Child deletion feature - University Week 4 - 9

* I designed a delete file. I added a connection to the database to allow the child data to be selected and deleted.
* I added an input feature to allow for specific child ids to be searched for. This feature was tested and exception
  arguments were added for if the id doesn't exist or if the input is not an integer.
* I added the delete executions that would delete the child data from the database if it matched the inputted id.
* I committed this file on 10th November 2026.
* After the database feature were completed I updated my delete file to also delete additional child data rom the database.
* I committed thus change on 1st December 2026.

### Design Documentation - University Week 3

* I created a design document where I researched the feature and looked at similar ones from other apps.
* This allowed us to gather an idea as to how our feature would look in the app.

### Tuleap Commits

* [28c29ba3c4 - Added basic method for deleting and withdrawing data for children and sleep records - 10 November 2026](https://csee-tuleap.essex.ac.uk/plugins/git/g201053/main?a=commit&h=28c29ba3c4fbeea92cab3439e3cf030d0acb78f6)

* [5de0de855e - Updated delete feature to include feeding, nappy and temperature records - 1 December 2026](https://csee-tuleap.essex.ac.uk/plugins/git/g201053/main?a=commit&h=5de0de855ed8f3b378637a1b4e2d3ab3d7f62933)
