# Copy this file to config.py and fill in your details

COMPARTMENT_ID = "ocid1.compartment.oc1..your-compartment-id"
SUBNET_ID = "ocid1.subnet.oc1..your-subnet-id"
IMAGE_ID = "ocid1.image.oc1..your-image-id"

# Shape configuration (Always Free Tier limits)
SHAPE = "VM.Standard.A1.Flex"
OCPUS = 4  # Max 4 for always free
MEMORY_IN_GBS = 24  # Max 24 GB for always free

# OCI config
CONFIG_FILE = "~/.oci/config"
CONFIG_PROFILE = "DEFAULT"

# SSH key path
SSH_PUBLIC_KEY_PATH = "~/.ssh/id_rsa.pub"
