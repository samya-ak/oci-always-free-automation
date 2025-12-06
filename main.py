import oci
import time
import random
import os
from datetime import datetime
import config  # Import our config file

def create_instance_config():
    """Create instance configuration"""
    ssh_key_path = os.path.expanduser(config.SSH_PUBLIC_KEY_PATH)
    with open(ssh_key_path, 'r') as f:
        ssh_key = f.read()

    return {
        "availability_domain": None,
        "compartment_id": config.COMPARTMENT_ID,
        "shape": config.SHAPE,
        "shape_config": oci.core.models.LaunchInstanceShapeConfigDetails(
            ocpus=config.OCPUS,
            memory_in_gbs=config.MEMORY_IN_GBS
        ),
        "display_name": f"free-tier-instance-{int(time.time())}",
        "source_details": oci.core.models.InstanceSourceViaImageDetails(
            source_type="image",
            image_id=config.IMAGE_ID,
            boot_volume_size_in_gbs=50
        ),
        "create_vnic_details": oci.core.models.CreateVnicDetails(
            subnet_id=config.SUBNET_ID,
            assign_public_ip=True
        ),
        "metadata": {
            "ssh_authorized_keys": ssh_key
        }
    }

def try_create_instance(compute_client, identity_client, compartment_id, ad_name):
    """Attempt to create instance in specific availability domain"""
    try:
        instance_config = create_instance_config()
        instance_config["availability_domain"] = ad_name

        launch_details = oci.core.models.LaunchInstanceDetails(**instance_config)
        response = compute_client.launch_instance(launch_details)

        print(f"✅ SUCCESS! Instance created in {ad_name}")
        print(f"Instance OCID: {response.data.id}")
        return True

    except oci.exceptions.ServiceError as e:
        if "Out of capacity" in str(e) or "Out of host capacity" in str(e):
            print(f"⚠️  {ad_name}: Out of capacity")
            return False
        else:
            print(f"❌ {ad_name}: Error - {e.message}")
            return False

def main():
    """Main retry loop"""
    config_file = os.path.expanduser(config.CONFIG_FILE)
    oci_config = oci.config.from_file(config_file, config.CONFIG_PROFILE)
    compute_client = oci.core.ComputeClient(oci_config)
    identity_client = oci.identity.IdentityClient(oci_config)

    # Get all availability domains
    ads = identity_client.list_availability_domains(config.COMPARTMENT_ID).data
    ad_names = [ad.name for ad in ads]

    print(f"Starting instance creation attempts...")
    print(f"Availability domains: {', '.join(ad_names)}")
    print(f"Shape: {config.SHAPE} ({config.OCPUS} OCPUs, {config.MEMORY_IN_GBS} GB RAM)")
    print("-" * 60)

    attempt = 0
    base_delay = 60

    while True:
        attempt += 1
        print(f"\n[{datetime.now().strftime('%Y-%m-%d %H:%M:%S')}] Attempt #{attempt}")

        for ad_name in ad_names:
            if try_create_instance(compute_client, identity_client, config.COMPARTMENT_ID, ad_name):
                return

        delay = base_delay + random.uniform(0, 30)
        print(f"\n💤 All ADs out of capacity. Retrying in {delay:.0f} seconds...")
        time.sleep(delay)

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n\n⏹️  Stopped by user")
    except Exception as e:
        print(f"\n\n❌ Unexpected error: {e}")
