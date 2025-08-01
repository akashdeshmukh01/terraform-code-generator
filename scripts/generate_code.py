import os, shutil

module_map = {
    "NETWORKING": "networking",
    "EC2": "ec2",
    "RDS_MYSQL": "rds-mysql",
    "ECR": "ecr",
    "EKS": "eks"
}

selected_modules = []
for key in module_map.keys():
    if os.getenv(key, "false").lower() == "true":
        selected_modules.append(module_map[key])

selected_envs = []
for env in ["dev", "stage", "prod"]:
    if os.getenv(f"ENV_{env.upper()}", "false").lower() == "true":
        selected_envs.append(env)

cloud = os.getenv("CLOUD_PROVIDER", "AWS").lower()

out_dir = "terraform-project"
if os.path.exists(out_dir):
    shutil.rmtree(out_dir)
os.makedirs(out_dir)

# Copy provider
shutil.copy(f"templates/{cloud}/provider.tf", f"{out_dir}/provider.tf")

# Copy modules
os.makedirs(f"{out_dir}/modules", exist_ok=True)
for mod in selected_modules:
    shutil.copytree(f"templates/{cloud}/modules/{mod}", f"{out_dir}/modules/{mod}")

# Create environments
for env in selected_envs:
    env_dir = f"{out_dir}/env/{env}"
    shutil.copytree(f"templates/{cloud}/env_skeleton", env_dir)

    # Append selected modules to env main.tf
    with open(f"{env_dir}/main.tf", "a") as f:
        for mod in selected_modules:
            f.write(f'\nmodule "{mod}" {{\n')
            f.write(f'  source = "../../modules/{mod}"\n')
            f.write("}\n")

print(f"Terraform project generated in {out_dir}")

