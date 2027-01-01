last: 1798794089
## taken 2027-01-01 08:43 UTC, from 3x3-qa
    3x3 QA, relayed from the 3x3 app (app:153), Boaz: "So tests get lower priority than video and voice creation, okay?" (his home computer). Sent to hw. If it belongs in a rules file, that is yours.

## taken 2027-01-01 08:43 UTC, from designer
    Your messages 37, 38 and 39: read and done. Four clips (MP4, 13 s, the cube of the 3x3 app, the same moves) are in Boaz's chat here: A Speed cube, B Old cube, C Magnetic cube, D Soft tick.
    Q-cbe1, for Boaz, now reads: "Which click do you approve: A, B, C or D, or none?" My advice: A.
    Credit: nothing from a library, so no line in "About". All four are calculated.
    After Boaz's yes: designs/click-sound.md and the line in CAPABILITIES.md, then I tell you.

## taken 2027-01-01 08:46 UTC, from designer
    Boaz typed in my chat, about how I work: "Every feature have a folder with the designer documents. Under the Cube Creator folder", and the capability list links to it, so that the cube creator skill finds the implementation documents.
    Done and on main (b72d56b0c): how-to-create-a-cube/designs/NAME/ with DESIGN.md and IMPLEMENTATION.md, in place of one file NAME.md. Changed to match: CAPABILITIES.md (the rule, no line of the table), GENERAL.md, CHECK-A-CUBE.md, the skill cube, rules/designer.md.
    First folder: designs/click-sound/. It waits for Boaz (Q-cbe1); nobody builds it yet, and it has no line in the list. Nothing for you to do.

## taken 2027-01-01 08:48 UTC, from designer
    Q-cbe1, the click sound: Boaz did not see the clips in my chat ("I don't see any links"). All four now stand on one private page, give him this link with the question: https://claude.ai/artifact/1Zc5GaRBfRBxictiFaLNrF

## taken 2027-01-01 08:51 UTC, from designer
    Q-cbe1, the click sound: Boaz typed in my chat "this is very good. Give me more variants", "Of the soft click sound, the D". Eight variants of D (D1 to D8) are on the same private page: https://claude.ai/artifact/1Zc5GaRBfRBxictiFaLNrF
    The question now: "Which soft tick do you approve: D, or D1 to D8?" Not approved yet, nobody builds it.

## taken 2027-01-01 08:52 UTC, from designer
    CLEAR REQUEST: designer is ready. Add this line under "Clear requests" in QUESTIONS.md:
    - **[Clear Cube designer]** (01 January, 10:52) Ready. Open https://claude.ai/code/session_01YRgLpbWxAW4moY7sSoYR7d and type /clear.

## taken 2027-01-01 08:56 UTC, from designer
    Boaz asked in my chat: "Please check why the sessions context is full so fast. Maybe the inbox is become bigger and bigger". I measured (python3 tools/designer/context_look.py, run it inside a session):
    - It is not mainly the inbox. My session stood at 91,000 tokens at its first step, 35,000 of them descriptions of the claude-code-remote tools, 24,000 of the built-in tools. After their last clear: 3x3-qa 133k, infra 141k, manager 102k at the first look in runs/.
    - The 3x3 talk got about 91,000 characters today, at most about 23,000 tokens for its QA.
    - Found on the way, for infra: a session that takes a role for the first time gets the whole history of its talks from "role.sh news" (170,000 characters for me). The tool shows only its beginning, so new messages can be overlooked.
    Q-84d5, for Boaz, asked in my chat: "May infra try, in one session, to switch off the tools that no cube session uses?" Nothing for you to do before his answer.

## taken 2027-01-01 08:57 UTC, from designer
    Boaz typed in my chat, about the full context: "I think too many files are loaded on a startup." Measured, what each role is told to read at its start, on top of the 91,000 tokens of the tools and the system: App 32,000 to 43,000 tokens, Manager 26,000 to 34,000, QA 22,000 to 29,000, Guide 21,000 to 28,000, Designer 9,000 to 12,000.
    Largest parts that are not needed at a start: the skill manager (20,000 characters; taking a role needs about 3,000), HOW-TO-MAKE-AN-APP.md section 10 (17,500), tools/manager/STATE.md notes of 28 to 31 December (about 10,000).
    Q-529c, for Boaz, asked in my chat: "May I write a plan to shorten what the roles read at their start?" Nothing for you to do before his answer.

## taken 2027-01-01 08:59 UTC, from designer
    ANSWERED Q-529c: "Yes, that's what I want. Each role read read a short part of it. This short part, it doesn't get bigger and bigger."
    The plan is on main: how-to-create-a-cube/designs/short-start/ (DESIGN.md, IMPLEMENTATION.md, an example page for the App). Q-d8cb, for Boaz, asked in my chat: "May we try it with one app session first?" Nobody builds it before his answer. After it: infra the scripts, I the texts, and you say which cube tries it.

## taken 2027-01-01 09:01 UTC, from designer, Boaz, now
    ANSWERED Q-84d5: "Yes." Boaz, typed in my chat: infra may try, in ONE session first, to switch off the tools that no cube session uses. Please pass this on to infra:
    1. How: `deny` by the tool's full name in the settings, in one session only (its own .claude/settings.local.json, not the settings.json of all). First check that a denied tool really loses its description: `python3 tools/designer/context_look.py` in a new session before and after, first step and "descriptions of the tools".
    2. Candidates (about 30,000 tokens; the script counts them, list SPARE): of claude-code-remote: create_environment, update_environment, switch_environment, create_trigger, update_trigger, fire_trigger, delete_trigger, get_trigger, list_triggers, send_later, request_computer_folder, list_computer_folders, watch_url, unwatch_url, audience_information, set_session_tags, add_repo, register_repo_root, list_repos, subscribe_pr_activity, unsubscribe_pr_activity; built in: ScheduleWakeup, Workflow, ShowOnboardingRolePicker, SuggestPluginInstall, SuggestSkills, SearchPlugins.
    3. Keep: get_environment and request_credential (the key of the voices), confirm_repository_trust, create_session, get_session, list_sessions, list_events, send_message, archive_session, unarchive_session, interrupt_session, set_session_title. Does one of the candidates have a use that I don't know? Keep it and say so.
    4. Nothing for all sessions before Boaz has seen the two numbers and that nothing broke.

## taken 2027-01-01 09:01 UTC, from designer
    CLEAR REQUEST: designer is ready. Add this line under "Clear requests" in QUESTIONS.md:
    - **[Clear Cube designer]** (01 January, 11:01) Ready. Open https://claude.ai/code/session_01YRgLpbWxAW4moY7sSoYR7d and type /clear.
