// Handles vscode://local.aoc-helper/puzzle?year=2026&day=7
// and opens that puzzle in the Integrated Browser, to the side of the code.
const vscode = require("vscode");

function activate(context) {
  context.subscriptions.push(
    vscode.window.registerUriHandler({
      handleUri(uri) {
        if (uri.path !== "/puzzle") {
          return;
        }
        const query = new URLSearchParams(uri.query);
        const year = query.get("year") ?? "";
        const day = query.get("day") ?? "";
        // Only build Advent of Code URLs, so other links cannot open arbitrary sites.
        if (!/^\d{4}$/.test(year) || !/^\d{1,2}$/.test(day)) {
          vscode.window.showErrorMessage(`AoC Helper: bad puzzle link ${uri.toString()}`);
          return;
        }
        return vscode.commands.executeCommand("workbench.action.browser.open", {
          url: `https://adventofcode.com/${year}/day/${Number(day)}`,
          openToSide: true,
          reuseUrlFilter: "https://adventofcode.com",
        });
      },
    }),
  );
}

function deactivate() {}

module.exports = { activate, deactivate };
