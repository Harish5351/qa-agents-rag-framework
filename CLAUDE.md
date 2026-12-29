# UI Automation Framework Rules

Generic rules for any UI automation framework built in this project.
Read and follow every rule below for every task in this project.
The application under test and the tech stack come from the user's prompt (the base URL goes in
BASE_URL in .env). If the prompt does not name the application, ask which one before building.
Names and texts in examples below (login, cart, "Wrong password.") are illustrations only.

## Tech stack
No default stack. Use exactly the stack the prompt names. If the prompt does not name one, ask.

## Commands (for a TypeScript + Playwright + Cucumber stack; adapt to the stack in the prompt)
- Install:            npm install
- Install browsers:   npx playwright install chromium
- Type check:         npx tsc --noEmit
- Run all tests:      npm test
- Run one test case:  npx cucumber-js --tags "@TC-002"
- Run smoke tests:    npx cucumber-js --tags "@smoke"

## Folder structure
features/                    .feature files, one file per module (login.feature, cart.feature)
steps/                     step definitions, one file per module (login.steps.ts)
pages/                     page objects, one class per page (LoginPage.ts)
  BasePage.ts              common methods every page extends
locators/                  locators only, one file per page (login.locators.ts)
support/
  world.ts                 custom World: holds browser, context, page, page objects, scenarioContext
  scenarioContext.ts       per-scenario store: scenario name, its test data, shared values between steps
  hooks.ts                 Before / After hooks (start and close browser, screenshots)
  config.ts                reads .env (BASE_URL, BROWSER, HEADLESS, TIMEOUT)
utils/
  testDataReader.ts        reads testdata/<module>.json and returns the data for one scenario name
  locatorReader.ts         single entry point that returns locators of a page from locators/
testdata/                    test data, one JSON file per module (login.json)
reports/                     cucumber-report.html, cucumber-report.json, screenshots/
cucumber.js                  Cucumber config (ts-node, steps path, reports)
tsconfig.json
.env.example                 sample env values, committed
.env                         real env values, NEVER committed

## Layers: who is allowed to do what
feature file  ->  step definition  ->  page object  ->  locators file
- Feature files describe behaviour in plain English. No selectors, no URLs, no code.
- Step definitions only call page object methods and assert. No selectors, no page.click().
- Page objects hold all Playwright actions (click, fill, wait). They import selectors
  from locators/. They never contain assertions on test results.
- Locator files hold selectors only. No logic, no actions. They are read through locatorReader.
- Test data comes from scenarioContext, loaded per scenario name by testDataReader.

## Feature file rules
- One Feature per file. Feature name = module name.
- Every Scenario has the tag of its test case id, e.g. @TC-002, on the line above it.
- Also add a suite tag: @smoke for critical paths, @regression for everything else.
- Write steps in business language: "When the user logs in with valid credentials",
  not "When I click #login2".
- Use Background for steps repeated by every scenario in the file.
- Use Scenario Outline + Examples for the same flow with different data.
- Given = state, When = action, Then = expected result. One When per scenario if possible.

## Step definition rules
- File name: <module>.steps.ts. Import Given/When/Then from @cucumber/cucumber.
- Always use the custom World (this: CustomWorld), never global variables.
- Read test data from this.scenarioContext.scenarioData and share values via this.scenarioContext.
- Before writing a new step, search steps/ for an existing step with the same
  meaning and reuse it. Never create two steps with the same text.
- Use Cucumber expressions ({string}, {int}), not regex, where possible.
- Keep each step under 10 lines. Logic goes into the page object.

## Page object rules
- File name: <PageName>Page.ts, class name the same. Every page extends BasePage.
- Constructor takes the Playwright Page.
- One method per user action, named as a verb: login(), addToCart(), openCart().
- Methods are async and return Promise<void> or the data the step needs.
- Getter methods (getCartItemNames(), getWelcomeText()) return values; the step asserts.

## Locator rules
- Every selector lives in locators/<page>.locators.ts, nowhere else.
- Export one object per page, written with "as const":
    export const LoginLocators = {
      openLoginButton: '#login2',
      usernameInput: '#loginusername',
    } as const;
- Key names describe the element: usernameInput, loginButton, cartTableRows.
- Selector priority: data-testid -> id -> role/text -> stable CSS -> XPath (last choice).
- Never use auto-generated classes or long absolute XPath like /html/body/div[3]/...

## Scenario context rules
- Every scenario gets its own ScenarioContext (support/scenarioContext.ts), created in the
  Before hook and stored on the World as this.scenarioContext. It is discarded in After.
- It holds: scenarioName (from the Cucumber pickle), scenarioData (that scenario's test data),
  and a typed key/value store for values shared between steps (last alert text, created username).
- Steps share values ONLY through this.scenarioContext. No module-level variables, no globals.
- Scenarios never share state with each other.

## Locator reader rules
- Page objects get selectors only through utils/locatorReader.ts, e.g.
  getLocators('login') returns LoginLocators. They do not import locator files directly.
- The reader is the only file that imports from locators/. It returns typed objects, no "any".
- An unknown page name must throw a clear error, never return undefined.

## Test data reader rules
- All test data lives in testdata/<module>.json. Never hardcode it in steps or pages.
- Test data is organised per scenario name. The key is the exact Scenario title from the feature file:
    {
      "Login with valid credentials": { "expectedWelcome": "Welcome" },
      "Login with a wrong password": { "password": "wrong123", "expectedAlert": "Wrong password." }
    }
- Read it only through utils/testDataReader.ts, e.g. getScenarioData('login', scenarioName).
  The Before hook loads it into scenarioContext.scenarioData; steps read from there.
- Renaming a Scenario means renaming its key in the JSON in the same change.
- A scenario with no entry gets an empty object. A missing key a step needs throws a clear error.
- Scenario Outline: key is the Outline title; each Examples row supplies its own values.
- Usernames and passwords come from .env (TEST_USER, TEST_PASSWORD), never from JSON.
- Data that must be unique (new username) gets a timestamp suffix at run time.

## Waits and assertions
- Never use fixed waits (page.waitForTimeout, sleep).
- Use Playwright auto-waiting, locator.waitFor() or expect(...).toBeVisible().
- If the application shows browser alerts/dialogs, handle them with
  page.once('dialog', ...) BEFORE the click that opens them.
- Assert with expect from @playwright/test inside Then steps only.

## Hooks and reports
- hooks.ts: Before starts the browser and a new context per scenario;
  After closes them. Every scenario starts from a clean browser.
- On failure, After takes a screenshot and attaches it to the Cucumber report.
- Reports go to reports/ as HTML and JSON. Never delete reports/ from code.

## Code quality
- TypeScript strict mode on. No "any" type.
- Use async/await everywhere. Never leave a promise without await.
- In Python code, write functions without a return type (no "-> None"). Keep the code simple.
- No console.log left in committed code.
- Names: files camelCase or PascalCase as above, variables camelCase,
  constants UPPER_SNAKE_CASE.

## Config and environments
- Every setting comes from .env through support/config.ts: BASE_URL, BROWSER, HEADLESS,
  TIMEOUT, VIEWPORT_WIDTH, VIEWPORT_HEIGHT, RETRY_COUNT. Nothing is hardcoded in code.
- Add every new variable to .env.example in the same change, with a safe placeholder value.
- config.ts fails fast with a clear message when a required variable is missing.
- Browser must be switchable (chromium, firefox, webkit) with BROWSER=... and no code change.

## Tags and npm scripts
- Tag format: @TC-<number> (unique per scenario), plus one of @smoke or @regression.
- Optional extra tags: @negative for failure-path scenarios, @wip for work in progress.
- Never run @wip in CI. Default test command excludes it: --tags "not @wip".
- package.json scripts: test, test:smoke, test:regression, test:negative, typecheck.
  Add a script instead of documenting a long command.

## Test independence
- Every scenario runs alone and in any order. It never depends on another scenario's data or state.
- A scenario that needs a logged-in user logs in itself (Background or Given step), never reuses a session.
- Created data (new user) is unique per run and is never required by another scenario.
- Scenarios must be safe to run in parallel (no shared files, no shared accounts being modified).

## Failure evidence and reporting
- On failure: screenshot attached to the report (already required). Also keep the page URL
  and the last alert message in the report attachment.
- Reports are generated in reports/ only; reports/ is gitignored and never deleted from code.
- Error messages thrown by helpers name the page, the key and the scenario, so a failure is
  understood without opening the code.
- Use a small logger utility (utils/logger.ts), not console.log, if logging is needed.

## Security and secrets
- Never commit .env, passwords, tokens, API keys or emails of real users, anywhere in the repo.
- This includes .claude/settings.json, .claude/settings.local.json, .mcp.json and .vscode/mcp.json:
  they must not contain secrets, bearer tokens or secret-key headers. Use environment variables.
- Check that .gitignore contains: node_modules/, .env, reports/, *.log, .mcp.json, .playwright-mcp/,
  dist/, .claude/settings.local.json.
- Do not call third-party endpoints with curl to create data or upload files. Test setup goes
  through the UI or a documented API helper in utils/.

## Git and branches
- Work on a branch named feature/<short-name> or fix/<short-name>. Never commit to main.
- One commit per logical change. Commit message format: "<type>: <what>", e.g. "feat: add cart scenarios".
- Never commit node_modules/, reports/, logs, screenshots, or .env.
- Do not commit or push unless the user asks.

## Documentation
- README.md must contain: purpose, prerequisites, install steps, .env setup, how to run
  all / smoke / one tag, folder structure, and how to add a new feature (feature, locators, page, steps, data).
- Update README.md and this file when a folder, command or rule changes.

## Dependencies
- Add a package only when needed, as a devDependency, and tell the user why.
- Commit package-lock.json. Do not use "latest" or "*" as a version.
- Node 18+ is required; the version is stated in package.json "engines".

## Definition of done (check before saying a task is finished)
1. npx tsc --noEmit shows no errors.
2. The new or changed test passes: npx cucumber-js --tags "@TC-xxx".
3. No selector outside locators/, no test data outside testdata/ or .env.
   Every scenario title has a matching key in its testdata/<module>.json (if it needs data).
4. No duplicate step text, no unused locators, imports or test data left behind.
5. Tags are correct: unique @TC-id plus @smoke or @regression on every scenario.
6. New env variables are in .env.example; README.md is updated if commands or structure changed.
7. Tell the user which files were created or changed, and any test that was not run.

## Never do
- Never commit .env or real passwords.
- Never change or delete an existing passing test to make a new test pass.
- Never put selectors in feature files, step definitions or page objects.
- Never push to main. Work on a branch.
- Never put secrets or tokens in .claude/settings*.json, .mcp.json or any committed file.
- Never use page.waitForTimeout, or hardcoded URLs, usernames or expected texts in code.
- Never use "any", @ts-ignore, or empty catch blocks that hide a failure.
- Never share state between scenarios or leave a test dependent on execution order.
- Never mark a task done without running the changed scenario.