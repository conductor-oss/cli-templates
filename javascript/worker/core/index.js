const { OrkesClients, TaskHandler } = require("@io-orkes/conductor-javascript");

const config = {
  serverUrl: "{{server_url}}",
{{#auth_key}}
  keyId: "{{auth_key}}",
  keySecret: "{{auth_secret}}",
{{/auth_key}}
};

async function main() {
  const clients = await OrkesClients.from(config);

  const taskHandler = new TaskHandler(clients, [
    {
      taskDefName: "{{taskname}}",
      execute: async (task) => {
        const message = "Hello world";
        return {
          outputData: { message },
          status: "COMPLETED",
        };
      },
    },
  ]);

  taskHandler.startPolling();
  console.log("Worker started, polling for tasks...");
}

main().catch(console.error);
