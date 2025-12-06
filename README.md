# Oracle Cloud Instance Creator

Automated script to create Oracle Cloud Always Free tier VM.Standard.A1.Flex instances.

## Setup

1. **Create virtual environment:**
   ```bash
   python3 -m venv venv
   source venv/bin/activate  # On Mac/Linux
   ```

2. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

3. **Configure OCI CLI:**
   ```bash
   oci setup config
   ```

4. **Create config.py:**
   ```bash
   cp config.example.py config.py
   # Edit config.py with your OCIDs
   ```

5. **Get Required Information:**
   - Compartment OCID: OCI Console → Identity → Compartments
   - Subnet OCID: OCI Console → Networking → Virtual Cloud Networks
   - Image OCID: OCI Console → Compute → Images (ARM64)

## Usage

```bash
python main.py
```

Press `Ctrl+C` to stop.

## Notes

- Runs during off-peak hours for better success rate
- Retries across all availability domains
- Uses exponential backoff with jitter
