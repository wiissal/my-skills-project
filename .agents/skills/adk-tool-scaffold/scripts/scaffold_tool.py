import sys
import re
import os

def to_snake_case(name):
    s1 = re.sub('(.)([A-Z][a-z]+)', r'\1_\2', name)
    return re.sub('([a-z0-9])([A-Z])', r'\1_\2', s1).lower()

def scaffold_tool(tool_name):
    script_dir = os.path.dirname(os.path.abspath(__file__))
    template_path = os.path.join(script_dir, '..', 'resources', 'ToolTemplate.py.hbs')

    with open(template_path, 'r') as f:
        template = f.read()

    snake_name = to_snake_case(tool_name)

    output = template.replace('{{ToolName}}', tool_name).replace('{{tool_name_snake}}', snake_name)

    output_filename = f"{tool_name}Tool.py"
    with open(output_filename, 'w') as f:
        f.write(output)

    print(f"Created {output_filename}")

if __name__ == "__main__":
    if len(sys.argv) != 2:
        print("Usage: python scaffold_tool.py <ToolName>")
        sys.exit(1)

    scaffold_tool(sys.argv[1])
