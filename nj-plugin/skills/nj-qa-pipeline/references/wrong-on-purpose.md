# Wrong on purpose: testing by a believable mistake

People correct a wrong guess faster than they answer a question. A good system does the same: give it a
believable mistake and it corrects you, at the right field, in words that tell you what to do. So every rule
is tested by breaking it once. A system that stays silent has told you something too.

## The probe

1. **List the rules of the screen:** required, length, format, range, two fields that must agree, who may do it, in what state.
2. **Write the prediction before typing:** the wrong value, and the correction a good system gives (which field, which words).
   A prediction written afterwards always matches.
3. **One mistake at a time,** everything else valid. Choose a near miss a real person makes, not gibberish.
4. **Read what comes back,** on the screen and in the server's reply.
5. **Correct the value:** the message must go away, the other fields must keep what was typed, and the form must work.

| What the system did | Verdict |
| --- | --- |
| Named the right field, said what is wrong and how to fix it | pass |
| Refused, but with no reason, a general error or a code | finding: unclear message |
| Blamed the wrong field, or gave the wrong rule | finding |
| Corrected only after sending, when the screen could have known | finding, minor |
| Changed the value silently | finding |
| Accepted it | finding: the rule is missing. Check the server too, not only the screen |
| Cleared what else was typed | finding |

**Near misses that find the most:** one digit short or long; a space before or after; Arabic digits ٠١٢ for 012; an end date
before the start; today for a date that must be past; zero and a negative quantity; a decimal where whole numbers count; a
file of the right name and wrong type; the same record twice; the right value in the neighbouring field; a licence that is
real but belongs to another holder; pressing twice; going back after sending.

## Where you got stuck is a finding

The tester is the first user. Pressing a button twice, going back, reading a label three times or looking for the next step
means a real user will too. Note the place, what you expected, and what would have told you.

## The same method on an unclear requirement

Do not ask "how should this work?". Write your honest best guess as a statement and ask to be corrected: "I read it as: the
fee is due before the committee. Is that right?" Never a guess you know is false, and never a verdict on a guess nobody confirmed.

## Limits

- Test environments and your own requests only. One probe per rule; this is not load or attack testing.
- Use the project's test data with one thing changed. Never a real person's number.
- An accepted mistake is not sent onward through other people's desks: record it, correct it, then continue.

Source of the idea: the "wrong guess method" reel, https://www.instagram.com/reel/Dg_DDDvy64b/. The reel sends customers false
guesses by email; that part is not used.
