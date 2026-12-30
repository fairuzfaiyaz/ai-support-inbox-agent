# Set it up

1. Make a new Gmail account for this project. Do not use your personal one: new inbox emails go to the AI, and Google can use free-tier data [to improve its products](https://aistudio.google.com/docs/pricing).
2. Start an [n8n Cloud trial](https://docs.n8n.io/deploy/use-n8n-cloud/start-your-free-trial). It lasts 14 days with 1,000 runs.
3. Create a new workflow, open the **…** menu, choose the import from file option, and pick `support-inbox-agent.json`.
4. Open the **Gemini** box and choose Gateway credits in the credential field, if your n8n Cloud plan offers it. Otherwise, create a free API key in Google AI Studio and add it as a new credential.
5. Next to **Execute**, choose **Run accuracy test** and run it. It takes a few minutes, because it waits between emails to stay inside the free limit. It also creates the two tables that the agent writes to.
6. Open **Accuracy report** and read the numbers.
7. Open **Company info (edit me)** and put your email address in `owner_email`.
8. Open each of the four Gmail boxes and connect the new account. On n8n Cloud this is [one Sign in with Google button](https://docs.n8n.io/integrations/builtin/credentials/google/oauth-single-service/).
9. Click **Publish**, then email the new account from another address. The approval email should arrive in a minute or two.


## Demo page

The **Demo page** box also gives you a public web page where visitors can try the agent. It sends no email, but each visit uses your n8n runs and Gemini limit.
