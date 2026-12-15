// remark-math v6 treats `$$a^2 + b^2 = c^2$$` written on a single line as inline math.
// When such a formula is the only thing in a paragraph, this plugin turns it into display (block) math.
import { visit } from "unist-util-visit";

export default function remarkDisplayMath() {
  return (tree, file) => {
    const source = String(file.value ?? "");
    visit(tree, "paragraph", (node, index, parent) => {
      if (!parent || index === undefined) return;
      const children = node.children.filter((c) => !(c.type === "text" && !c.value.trim()));
      if (children.length !== 1 || children[0].type !== "inlineMath") return;
      const math = children[0];
      const start = math.position?.start.offset;
      if (start === undefined || source.slice(start, start + 2) !== "$$") return;

      parent.children[index] = {
        type: "math",
        value: math.value,
        position: node.position,
        data: {
          hName: "pre",
          hChildren: [
            {
              type: "element",
              tagName: "code",
              properties: { className: ["language-math", "math-display"] },
              children: [{ type: "text", value: math.value }],
            },
          ],
        },
      };
    });
  };
}
