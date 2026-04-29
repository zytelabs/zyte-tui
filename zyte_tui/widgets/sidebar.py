"""Sidebar widget — command group tree navigation."""

from textual.widgets import Tree
from textual.message import Message


# Command structure mirroring zyte-cli
COMMANDS = {
    "Extract": [
        "product",
        "product-list",
        "product-navigation",
        "article",
        "article-list",
        "article-navigation",
        "page",
        "forum-thread",
        "job-posting",
        "job-navigation",
        "serp",
    ],
    "Cloud": [
        "jobs list",
        "jobs count",
        "jobs cancel",
        "jobs tags",
        "jobs metadata",
        "run",
        "spiders",
        "activity",
        "items",
        "logs",
        "requests",
        "deploy",
    ],
    "Fetch": ["fetch"],
    "Render": ["render"],
    "Screenshot": ["screenshot"],
}


class CommandSelected(Message):
    """Emitted when a command is selected in the sidebar."""

    def __init__(self, group: str, command: str) -> None:
        super().__init__()
        self.group = group
        self.command = command


class CommandSidebar(Tree):
    """Tree-based command navigation sidebar."""

    def __init__(self) -> None:
        super().__init__("Commands", id="sidebar")
        self.guide_depth = 3

    def on_mount(self) -> None:
        self.root.expand()
        for group, commands in COMMANDS.items():
            branch = self.root.add(group, expand=group == "Extract")
            for cmd in commands:
                branch.add_leaf(cmd, data={"group": group, "command": cmd})

    def on_tree_node_selected(self, event: Tree.NodeSelected) -> None:
        if event.node.data:
            self.post_message(
                CommandSelected(
                    group=event.node.data["group"],
                    command=event.node.data["command"],
                )
            )
