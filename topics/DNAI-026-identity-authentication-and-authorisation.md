# DNAI-026 — Identity, Authentication and Authorisation

**Part:** 2 — Understanding computers and software  
**Position:** Concept 26  
**Prerequisites:** DNAI-020 — Software, Applications and Services; DNAI-022 — APIs and Interfaces; DNAI-024 — Cloud Computing  
**Previous concept:** DNAI-025 — Containers and Serverless Computing  
**Next concept:** DNAI-027 — Files and Object Storage  
**Required visual header label:** `COMPUTERS & SOFTWARE • DNAI-026`  
**Planned image:** `assets/identity-authentication-and-authorisation-v01.png`  
**Status:** Teaching text and visual brief author-approved after integrated Pass 7 review. Eligible for isolated evaluation-pilot generation; book-wide production release remains pending.

## Purpose

Explain how computer systems identify users and other actors, verify claimed identities, and decide what actions they are allowed to perform. Establish the essential distinction between identification, authentication and authorisation, and introduce least privilege as a practical principle.

This is the final concept in Part 2. It should prepare readers to understand access to files, databases, cloud resources and AI tools without becoming a cybersecurity or cryptography lesson.

## Teaching responsibility

- **Teaching shape:** Foundational with a simple access-decision process.
- **Why this concept needs its own page:** Software, services and cloud resources need a way to distinguish who or what is making a request and determine which actions are permitted.
- **Central idea:** Authentication checks a claimed identity; authorisation decides what that authenticated identity may do.
- **Beginner explanation:** A system first needs to know which user or service is making a request, verify the claim, and then check whether that identity has permission for the requested action.
- **Why it matters:** Without reliable identity and access decisions, systems cannot safely control access to information and capabilities. Excessive permissions increase the damage that mistakes or compromised accounts can cause.

## Core teaching

### Identity: who or what is making the request?

A digital **identity** represents a user, device, application or service in a system. The identity gives the system a way to distinguish one actor from another. An **identifier** (such as an account name) is a value used to refer to that identity; it is not proof of the actor's identity.

A person may use an account name; a service may use its own machine identity. An identity label alone does not prove that the person or service presenting it is genuine.

### Identification: state the claimed identity

**Identification** is the step in which a person or service states which identity it is claiming, often by presenting an account name or another identifier. An identifier points to an identity; by itself, it does not prove who is presenting it.

### Authentication: verify the claimed identity

**Authentication** checks whether an actor is genuinely associated with the identity it claims. Common approaches include something the actor knows, has or is, often combined. Examples include passwords, security keys and biometric checks.

Do not imply one method is foolproof or that a successful login proves every later action is safe.

### Authorisation: decide what the identity may do

**Authorisation** determines which actions or resources an identity is permitted to access. Permissions may allow reading, creating, changing or deleting information, or invoking a service.

Authentication and authorisation answer different questions:
- **Identification:** Which identity are you claiming?
- **Authentication:** Can the system verify that claim?
- **Authorisation:** What is that identity allowed to do?

A successfully authenticated user may still be denied access to a particular file or action.

### Least privilege

The principle of **least privilege** means granting only the permissions needed for a role or task, for only as long as needed where practical. A person who only needs to view a record should not automatically receive permission to delete it. A service that reads data should not automatically be allowed to change or administer it.

Permissions should be reviewed as roles and needs change. Keep this as a principle, not a full access-control design.

## Essential limits and common confusion

- Identity is a representation of an actor; it is not proof by itself.
- Authentication verifies a claimed identity; authorisation determines allowed actions.
- Being authenticated does not mean having unrestricted access.
- Permissions can apply to people, devices, applications and services.
- Least privilege reduces unnecessary access but does not eliminate every security risk.
- Do not teach encryption, cryptographic protocols, network security, threat modelling or incident response; Part 9 owns security and threat modelling.
- Do not teach detailed identity federation, single sign-on, OAuth, OpenID Connect, SAML, IAM policy syntax or role-based access-control implementations.
- Do not imply biometrics or passwords alone guarantee identity.
- Do not confuse authentication with consent, fairness or governance.

## Boundaries and coherence

**This page teaches:** identity as the actor representation; authentication as verification; authorisation as permission; least privilege; people and services as identities.

**It does not teach:** cryptography, encryption, security architecture, detailed access-control models, privacy/consent, regulatory compliance or identity-provider configuration.

**Earlier ideas it relies on:** applications and services expose capabilities; APIs define interactions; cloud computing provides resources; containers/serverless provide execution abstractions.

**Later ideas it prepares for:** Part 3 introduces files, databases and data systems that need controlled access. Part 8 and Part 9 revisit permissions, human approval, security, privacy and governance in their own contexts.

**Related distinctions:**
- **DNAI-022 — APIs and Interfaces:** what interaction is requested; DNAI-026 concerns who may make it and what they may do.
- **DNAI-121 — Permissions, Sandboxes and Human Approval:** agent-specific tool permissions and approval boundaries; do not teach those mechanisms here.
- **DNAI-123 — Security and Threat Modelling:** broader threats, safeguards and security design.
- **DNAI-124 — Privacy, Consent and Data Minimisation:** appropriate handling of personal information, not simply access permission.

**Sequence check:** Part 2 ends by establishing the identity and permission concepts that data systems in Part 3 will rely on. The transition is from computing and software foundations to the storage and management of data.

## Approved visual brief — evaluation pilot

**One idea the image must teach:** A system verifies who is making a request, then separately checks whether that identity may perform the requested action.

**Main visual:** A garden application user requests permission to edit a plant record. Show the identity claim, authentication check and separate authorisation decision. A second small actor (a read-only service identity) may be included only if it clarifies that non-human services also have identities; default to one human example for clarity.

**Natural reading path:** actor identifies the claimed account → authentication verifies the claim → request names an action/resource → authorisation checks permission → allow or deny.

**Essential labels:**
- **IDENTITY — WHO / WHAT**
- **IDENTIFIER — NAME / ACCOUNT**
- **IDENTIFICATION — CLAIM IDENTITY**
- **AUTHENTICATION — VERIFY**
- **REQUESTED ACTION**
- **AUTHORISATION — CHECK PERMISSION**
- **ALLOW / DENY**
- **LEAST PRIVILEGE — ONLY WHAT IS NEEDED**

**Takeaway:** **Authentication checks who you are; authorisation checks what you may do.**

**Must show:** two separate checks; a successful authentication can still lead to denied access; least privilege as a concise principle.

**Must not imply:** authentication automatically grants access; one factor is infallible; least privilege removes all risk; access control equals all of security.

**Omit:** lock-and-key cliché as the only explanation, cryptography, token flows, OAuth/OIDC, IAM policy syntax, detailed threat diagrams.

**Density intention:** One request and two distinct decisions. Make the difference between authentication and authorisation the unmistakable visual centre.

## Companion reader page

Explain identities for users and services, authentication factors at a high level, permission examples (read/edit/delete), least privilege and why access can be denied after successful login. Connect to later security, privacy and agent-permission topics without pre-teaching them. Link to DNAI-022, DNAI-027, DNAI-121, DNAI-123 and DNAI-124.

## Integrated review — Pass 7

- Teaching text: Author-approved after integrated Part 2 review.
- Architecture, prerequisites, boundaries and sequence: Passed; no Part 2 topic additions, removals or reordering required.
- Visual brief: Author-approved for an isolated evaluation pilot.
- Part 2 series label: Confirmed — `COMPUTERS & SOFTWARE • DNAI-026`.
- Image: Not generated; no production asset exists. Individual evaluation-pilot eligibility does not release book-wide production.
- Reader page: To be created when an approved visual note is uploaded.
- Editorial approval date: 27 December 2026.

## Pass 7 integrated review notes

The topic was reviewed as part of the complete DNAI-019–DNAI-026 sequence. Its teaching responsibility, prerequisite assumptions, adjacent-topic boundary, example and visual composition were found coherent with the Part 2 learning journey. No architecture change is required.
