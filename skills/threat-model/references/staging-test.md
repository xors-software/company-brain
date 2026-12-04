# Test a threat model on staging

Use this after the threat model passes its check.

## Get permission first

Have all of these in writing from someone who can authorize testing, such as the client or the system's owner:

- the exact hosts in scope
- the start and end time
- what is off limits (for example load tests, real email or fax, and payments)
- a contact who can stop the test

The hosting provider and each vendor have their own testing rules. Check them too. If a host is not on the list, do not touch it.

## Set up

- Test staging, never production.
- Confirm that staging holds no real customer data and that its vendor accounts are sandboxes.
- Create two ordinary accounts in different customers, plus one for each role.
- Choose a tester who did not build the application.

## Test

Start with the open critical and high threats, then test every control marked `Mitigated`. For each one, try the attack path as written and record the request, the result and the time.

Always try these:

1. Call every API route with no session, then with the wrong role.
2. As customer A, read and change customer B's records by ID.
3. Reuse an expired or used link, token and session.
4. Upload an oversized file, a wrong file type and a file with a script in its name.
5. Put instructions to the AI in each document, message or page it reads.
6. Send the same money-moving or irreversible request twice at once.
7. Call internal services directly from the public internet.

Stop as soon as a finding is proven. Do not copy data out or go further into the system. If you reach real data or production, stop and call the contact.

## Record

Update each threat's status and evidence, and add a threat for anything new. Remove the test accounts and data. Retest every fix before production.
