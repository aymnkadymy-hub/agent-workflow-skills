---
name: cloud-gpu-computing
description: Plan and safely use rented cloud GPUs, especially NVIDIA A100, from a Linux laptop for ordinary ML research, GPU-supported scientific simulation, rendering, and heavy software workloads. Use for provider and VRAM selection, remote SSH/IDE access, CUDA/PyTorch verification, reproducible jobs, data transfer, checkpoints, and cost-controlled teardown. Choose CPU cloud for CPU-bound tasks; do not assume paid capacity or authorization.
---

# Cloud GPU Computing

This is an operational workflow, not a claim that any GPU is rented or connected. Verify current provider documentation before acting.

## 1. Choose the right kind of offloading

A cloud GPU is a device on a **remote computer**, not a PCIe GPU attached to the laptop. SSH, Remote-SSH, and notebook access run the workload remotely; local `nvidia-smi` will not list the remote GPU. An authorized application may call a separately configured remote inference service, but does not gain a transparent local CUDA device.

- Use cloud CPU with enough cores, RAM, and disk for Rust compilation, ordinary CI, SMT solvers, most theorem provers, and CPU-bound simulations. Measure before renting an A100 for these.
- Use GPU where the actual software supports CUDA or another GPU backend: training, batched inference, dense linear algebra, or suitable simulation/rendering. Test one representative small workload first.
- Estimate peak memory, workload precision, batch size, working set, CPU/RAM, storage, upload size, deadline, and budget. Training requires more than parameter storage: account for gradients, optimizer state, activations, temporary buffers, and framework overhead. Multiple GPUs do not automatically combine memory for an unmodified program.
- A100 comes in 40 GB and 80 GB variants; verify PCIe/SXM, whole device versus MIG slice, vRAM, count, and desired interconnect. Consider a smaller/less costly device when measurements fit, or H100/H200 or another suitable accelerator if evidence justifies it. Do not assume the more expensive GPU is faster for every job.

## 2. Compare providers and obtain approval

Start with official sources:

| Provider | Official reference |
|---|---|
| Runpod | [Deploy a Pod](https://docs.runpod.io/get-started), [connect](https://docs.runpod.io/pods/connect-to-a-pod), [manage](https://docs.runpod.io/pods/manage-pods), [billing](https://docs.runpod.io/accounts-billing/billing) |
| Vast.ai | [SSH access](https://docs.vast.ai/guides/instances/connect/ssh), [instances](https://docs.vast.ai/guides/instances/manage-instances), [pricing](https://docs.vast.ai/guides/instances/pricing) |
| Google Cloud | [GPU machine types](https://docs.cloud.google.com/compute/docs/gpus), [accelerator-optimized machines](https://docs.cloud.google.com/compute/docs/accelerator-optimized-machines) |
| AWS | [Accelerated instance specifications](https://docs.aws.amazon.com/ec2/latest/instancetypes/ac.html) |
| NVIDIA | [A100 specifications](https://www.nvidia.com/en-us/data-center/a100/) |

Also evaluate authorized university/HPC allocations, when available. These sources are starting points, not endorsements; current availability and charges must be checked live before recommending a rental.

Record provider and exact offering, region, available capacity/quota, GPU/count/VRAM/shared or dedicated, CPU/RAM/disk, driver/template, hourly or per-second rate, minimum commitment, storage/snapshot/network/egress/IP and interruption terms, eligibility, and data-handling conditions. A listed product is not evidence that the owner's account can provision it. Check marketplace host trust; keep restricted data off unreviewed hosts.

**Estimate** = measured or estimated runtime × compute rate + storage + egress + additional fees + contingency. Identify unknowns rather than invent values. Provide a spending cap and maximum duration; budget alerts do not necessarily stop spending. Verify whether stopped instances still incur storage charges.

Get explicit user approval before paid provisioning or resizing, uploading private project/data to a remote service, opening a new port, or destructive cleanup. No automatic recurring expenses or hidden provider substitution. Only use an instance and credentials the user has authorized; don't read or copy unrelated local data, expose notebooks or services publicly, or change a running workload without approval.

## 3. Connect and verify remote resources

Use the provider-generated, authorized SSH command. Verify the host key fingerprint (do not disable verification), use a dedicated key, and never copy the private key to the remote host. Avoid SSH agent forwarding on untrusted hosts. Restrict inbound access, prefer a private or allowlisted route. For a provider's proxied SSH, verify whether actual SCP/SFTP is supported before using it.

Example placeholders only, not a live host:

```sh
ssh -i ~/.ssh/PROJECT_KEY -p PORT USER@HOST
```

For remote Jupyter, bind to loopback with authentication enabled; forward only the needed port over authorized SSH:

```sh
# On the remote instance
jupyter lab --no-browser --ip=127.0.0.1 --port=8888
# On the laptop; use the provider's actual SSH parameters
ssh -N -L 8888:127.0.0.1:8888 -p PORT USER@HOST
```

Remote IDEs (e.g. VS Code Remote-SSH) run extensions/terminals remotely; connect only to a trusted host. For long ordinary jobs use tmux or a scheduler with resource/time limits, not an unattended unrestricted agent.

Run checks **on the remote host** before expensive workloads:

```sh
hostname
nvidia-smi
nvidia-smi -L
nvidia-smi --query-gpu=name,memory.total,driver_version --format=csv
nproc; free -h; df -h
```

Check actual allocated GPU, vRAM, count, MIG/visibility, driver, available disk and RAM against the approved offer. On a shared host, observe only the allocated device and do not interfere with other jobs. If hardware or GPU access differs from the order, stop and report; do not proceed or rent a replacement silently.

With an authorized, pinned PyTorch environment, a small synthetic compute test:

```python
import torch
assert torch.cuda.is_available(), "CUDA unavailable"
print(torch.__version__, torch.version.cuda)
for i in range(torch.cuda.device_count()):
    p = torch.cuda.get_device_properties(i)
    print(i, p.name, round(p.total_memory / 2**30, 2), "GiB")
x = torch.ones((512, 512), device="cuda")
y = x @ x
torch.cuda.synchronize()
assert torch.isfinite(y).all().item()
assert y[0, 0].item() == 512.0
```

A pass establishes basic CUDA access for this synthetic operation only, not workload performance or compatibility with all libraries. Record outputs, device, versions, and source revision. If GPU access is missing, do not silently fall back to CPU and call it a GPU experiment.

## 4. Make environments reproducible

`nvidia-smi` reports a supported CUDA version from the driver, not necessarily the installed toolkit. Use the official [CUDA compatibility table](https://docs.nvidia.com/deploy/cuda-compatibility/latest/) and [PyTorch installation selector](https://docs.pytorch.org/get-started/locally/). Match the actual driver, wheel/runtime or toolkit, architecture, software lockfile, and container image digest. Do not install random CUDA drivers on a hosted instance without checking the provider's image contract.

Use a clean environment per project. Pin software/dependencies, seeds, data revision, configuration, GPU model, driver, and runtime; measure peak memory and throughput. A fixed seed is not universal bitwise reproducibility. Use official [PyTorch CUDA docs](https://docs.pytorch.org/docs/stable/notes/cuda.html), [randomness](https://docs.pytorch.org/docs/stable/notes/randomness.html), and [NVIDIA Container Toolkit](https://docs.nvidia.com/datacenter/cloud-native/container-toolkit/latest/install-guide.html).

Relevant optional libraries: PyTorch; [JAX](https://docs.jax.dev/en/latest/installation.html); Hugging Face Transformers/Accelerate; [CuPy](https://docs.cupy.dev/en/stable/install.html); [RAPIDS](https://docs.rapids.ai/install/); [OpenMM](https://docs.openmm.org/) or other genuinely GPU-enabled scientific libraries. Verify each library's hardware and CUDA requirements. No dependency should be installed merely because it is listed.

## 5. Transfer only the intended project and data

Use Git for approved source and separate reviewed files/datasets for research. Verify licenses and data privacy before transfer; no full home directory, sensitive keys, cached chat/session records, confidential documents, or unrelated project files. Make a manifest with relative paths, bytes, sensitivity, and checksums. Show the source, destination, data volume, expected time, and cost before approval.

For an authorized host, preview a scoped transfer:

```sh
rsync -av --dry-run --exclude='.git/' --exclude='.env*' --exclude='data/' ./PROJECT/ USER@HOST:~/PROJECT/
```

Exclusions alone are not a secrets scan. Approve the actual transfer separately after reviewing the manifest; use the correct SSH port when needed, do not use destructive sync flags, and check available space for extraction, caches and outputs. Ideal transfer seconds ≈ decimal GB × 8000 / measured Mbps; actual overhead reduces throughput.

Use short-lived least-privilege authentication; never put secrets in source, notebooks, command arguments, logs, or chat. Prefer non-root workloads or provider-supported restricted users, no privileged containers or arbitrary mounts. Review third-party images/code/model files before use; prefer safe weight formats for ordinary ML.

## 6. Budget, checkpoint, verify, and close

- Agree maximum spend, duration, success criteria, and stop conditions. Use provider-supported budget alerts plus an actual job time limit or shutdown plan where available; a warning alone is not a cap.
- Debug locally or on cloud CPU when safe. Do a small authorized GPU benchmark, then extrapolate with uncertainty. Confirm the larger run against budget.
- Measure throughput, peak vRAM/RAM, disk, GPU use, failures, and cost. Adjust batch size, mixed precision or gradient accumulation where suitable instead of immediately renting a larger device.
- For long/spot jobs, checkpoint state including optimizer, scheduler, seed/data position and parameters. Save atomically where possible, copy to durable storage outside the disposable instance, and test recovery before the costly run. Check provider preemption terms. See [PyTorch checkpoints](https://docs.pytorch.org/tutorials/beginner/saving_loading_models.html).
- Keep original local files and evidence. Copy and verify the outputs/logs and reproducibility record; obtain approval for destructive actions. Terminate the exact authorized instance, remove only unneeded resources, retain approved volumes deliberately, revoke temporary credentials. Check provider resource and billing views after stopping, including delayed charges. Do not say billing stopped until verified.

## Evidence and handoff

Report: recommended CPU/GPU and rationale; live source/date and actual GPU/VRAM evidence; estimated total and approved cap; project/data boundary; environment and commands actually executed; measured test results and limitations; checkpoint/teardown status. Distinguish **proposed**, **authorized**, **provisioned**, **connected**, **verified GPU compute**, **workload verified**, **terminated and billing checked**. Never imply the laptop has gained physical VRAM or that a remote GPU improves unmodified CPU-only formal verification.

## RunPod operations: storage, validation, and cost safety

Items marked **[Required]** apply to every workload. Items marked **[Lesson]** come from past incidents or runs; treat their numbers as adjustable starting points. Check [RunPod storage](https://docs.runpod.io/storage/overview), [network volumes](https://docs.runpod.io/storage/network-volumes), [maintenance and outages](https://docs.runpod.io/pods/maintenance-and-outages), and [Pod lifecycle](https://docs.runpod.io/pods/manage-pods). Global volumes and extra mounts have distinct rules; confirm exact attachment, quota and location. Check provider behavior and pricing live.

### 1. Know which storage you have

| Storage | Typical behavior | Use for |
|---|---|---|
| Container disk (root overlay) | Lost on stop, restart, or reset | Packages, scratch, re-creatable caches |
| Volume disk | Survives a stop, deleted with the pod | Working data that is also backed up |
| Network volume | Independent of pod lifetime, tied to a data center | Checkpoints, outputs, multi-stage work |

- **[Required]** Never infer persistence from a path name. `/workspace` can be an ordinary directory on the root overlay.
- **[Required]** Persistent does not mean backed up. Keep an independent copy of anything costly to regenerate.
- **[Lesson]** If `/workspace` is on the root overlay, replacing the container can lose all outputs. A provider may be unable to recover ephemeral files.

### 2. Validate the volume before paid work

**[Required]** Run this at every pod start, and abort on failure:

```bash
set -eu
findmnt --mountpoint /workspace >/dev/null \
  || { echo "FAIL: /workspace is not a mount point"; exit 1; }

fstype=$(findmnt -n -o FSTYPE --mountpoint /workspace | tail -n 1)
case "$fstype" in
  overlay|tmpfs) echo "FAIL: /workspace is on $fstype"; exit 1 ;;
esac

findmnt -o TARGET,SOURCE,FSTYPE,OPTIONS --mountpoint /workspace
df -h / /workspace
```

A pass shows that a separate mount exists, not that it is the intended volume or that it is durable. Also:

1. **[Required]** Match the attached volume's ID, size, and region to the provider console or API.
2. **[Required]** Only after confirming the intended mount, write a uniquely named sentinel in a disposable test directory; record its random value, non-secret volume identity and checksum off the pod. Never overwrite an existing sentinel.
3. **[Required]** With explicit approval, use a disposable test instance/volume and test the intended non-destructive lifecycle (normally stop/start). Never terminate a resource holding unverified data; test reattachment only after independent backup and approval. Available operations vary by storage type.
4. **[Required]** Recheck both the mount and the sentinel before starting the workload.

**Capacity**
- **[Required]** Track your allocated quota and actual usage (for example, scoped `du -sh /workspace`) at proportionate intervals; halt on measurement failure rather than assuming free capacity. On network filesystems, `df` may report the whole cluster rather than your allocation.
- **[Required]** Set stop thresholds for both the volume and the root disk.
- **[Lesson]** For an example 100 GB allocation, a conservative threshold could be 85 GB used or below 2 GB free on root; tailor it to the job and quota.

### 3. Choose CPU or GPU deliberately

- **[Required]** Rent a GPU only for stages that need one. Downloading, parsing, chunking, checksums, packaging, and serving usually run on CPU.
- For modest or intermittent inference, such as a small RAG application, compare a CPU server plus a hosted model API before renting a GPU.
- GPUs suit sustained batch OCR, bulk embedding, training, and high-utilization self-hosted inference.
- **[Required]** Pin the image, and check driver, CUDA, and framework compatibility with a real GPU operation before the full run.
- **[Lesson]** Separate workers with separate volumes simplified fault isolation. If workers share a volume, give each its own output directory and prevent concurrent writes to the same file.

### 4. Back up independently and verify

- **[Required]** Copy outputs outside the pod and its volume throughout the run, not only at the end.
- **[Required]** Do not use `--delete` or other mirroring deletions. An empty or remounted source could erase the good copy.
- **[Required]** Write to a temporary name, then rename on completion so backups do not capture partial files as finished.
- **[Required]** Generate a checksum manifest at the source and verify it at the destination. Matching file counts or sizes is not enough.
- **[Required]** Alert on failed or stale backups; test restoration into an isolated destination, not over the live project.
- **[Lesson]** A 10-minute interval is an example for a batch job, not a universal rule. Choose yours from the amount of work you can afford to repeat.

### 5. Gate each stage

**[Required]** Run a small, representative smoke test through the entire pipeline first, including backup and restore. A stage is complete only when:

- [ ] Expected and actual item counts match, with failures listed
- [ ] Outputs open correctly and pass a content-quality sample
- [ ] The checksum manifest verifies on the independent copy
- [ ] Code version, image, model versions, and configuration are recorded
- [ ] A completion marker is written **after** all other checks pass

**[Required]** Label staging and final artifacts distinctly, and designate one authoritative version.

**[Lesson]** For example, a copy taken before recomputing an index or embeddings is not the final build even if all files look complete.

### 6. Plan for interruption

- **[Required]** Make jobs resumable: use small work units, durable checkpoints, idempotent writes, and skip only *verified* outputs.
- **[Required]** Assume a pod can disappear without time for cleanup. Shutdown hooks are not a backup strategy.
- **[Required]** Do not assume the same GPU will be available after a stop.
- Use interruptible capacity only after testing resume. Prefer on-demand for work that is hard to checkpoint.
- **[Required]** Revalidate storage after every restart, migration, or reattachment.

### 7. Control the budget

- **[Required]** Before launch, set a spending cap, a maximum runtime, and a named person or process responsible for shutdown.
- **[Required]** Estimate from smoke-test throughput: `items ÷ measured items per GPU-hour × current hourly price`, plus setup, retries, storage, and idle time.
- **[Required]** Include storage charges that continue after compute stops.
- **[Required]** Before planned stop/termination, verify completed outputs on an independent copy. A runaway cost or imminent fault may warrant promptly stopping compute under the user's approved stop rule; preserve available checkpoint evidence. Before terminating or deleting a volume, confirm exactly what will be destroyed.
- **[Lesson]** Historical GPU-hour totals may support rough planning but do not predict current price, availability or throughput.

### 8. If data appears to be missing

1. **[Required]** Stop writing to the pod. Do not restart, reset, or terminate it.
2. **[Required]** Collect read-only diagnostics: `findmnt`, `df -h`, `lsblk`.
3. **[Required]** Compare the mounts with the storage configuration in the provider console.
4. **[Required]** Contact provider support promptly with the pod and volume IDs, timeline, and diagnostics. Remove secrets first.
5. **[Required]** Do not mount, repair, or scan host block devices. Devices visible in `lsblk` may belong to the host and are not your storage. Attempt recovery only under provider guidance.
6. Restore from the verified backup to newly validated storage, and recheck the manifest before resuming.

**Agent rule:** without explicit user approval, never provision paid resources, terminate pods, delete volumes, or attempt disk recovery. If persistence cannot be verified, treat the storage as ephemeral and do not start the paid workload.
