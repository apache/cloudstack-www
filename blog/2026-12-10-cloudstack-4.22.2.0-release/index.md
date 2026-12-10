---
layout: post
title: Apache CloudStack 4.22.2.0 Release
tags: [announcement]
authors: [vladi]
slug: cloudstack-4.22.2.0-release
---

[![](ACS-4.22.2.0.png "Apache CloudStack 4.22.2.0 Release")](/blog/cloudstack-4.22.2.0-release)

# Apache CloudStack LTS Maintenance Release 4.22.2.0

The Apache CloudStack project is pleased to announce the release of CloudStack 4.22.2.0.

The CloudStack 4.22.2.0 release is a maintenance release as part of its 4.22.x LTS branch and contains around 200 fixes and improvements since the CloudStack 4.22.1.0 release. Some of the highlights include:

<!-- truncate -->

· SystemVM template updated to Debian 12.15

· Incremental NAS backup support for KVM

· Support for removing VMs from instance groups

· New VM detail for the KVM hint dedicated feature

· Ubuntu 26.04 support: removed requiretty from /etc/sudoers.d/cloudstack and fixed setup-sysvm-tmplt

· Improvements and fixes to the Netris plugin

· VM import improvements: RBD support, volume format, and cluster selection

· Project members can resolve their own project role

· Linstor: incremental snapshots on secondary storage and controller token authentication support

· Console proxy performance optimizations

· Improved performance of the listTemplates API

· Optimized batch reads for VM network statistics

· Additional metrics for virtual machine orchestration

· OpenTelemetry tracing instrumentation for the API layer

CloudStack LTS branches are supported for 24 months and will receive updates for the first 18 months and only security updates in the last 6 months.

Apache CloudStack is an open-source software system designed to deploy and manage large networks of virtual machines, as a highly available, highly scalable Infrastructure as a Service (IaaS) cloud computing platform. CloudStack includes an intuitive user interface and rich API for managing the compute nodes, networking software, and storage resources, that allows users to build feature-rich public and private cloud environments. The project became an Apache top-level project in March, 2013 and is currently deployed in thousands of organizations globally.

More information about Apache CloudStack can be found at: https://cloudstack.apache.org/

# Documentation

What's new in CloudStack 4.22.2.0: https://docs.cloudstack.apache.org/en/4.22.2.0/releasenotes/about.html

The 4.22.2.0 release notes include a full list of issues fixed, as well as upgrade instructions from previous versions of Apache CloudStack, and can be found at: https://docs.cloudstack.apache.org/en/4.22.2.0/releasenotes/

The official installation, administration, and API documentation for each of the releases are available on our documentation page: https://docs.cloudstack.apache.org/

# Downloads

The official source code for the 4.22.2.0 release can be downloaded from our downloads page:

https://cloudstack.apache.org/downloads.html

In addition to the official source code release, individual contributors have also made convenience binaries available on the Apache CloudStack download page, and can be found at:

https://download.cloudstack.org/el/8/

https://download.cloudstack.org/el/9/

https://download.cloudstack.org/el/10/

https://download.cloudstack.org/suse/15/

https://download.cloudstack.org/ubuntu/dists/

https://download.cloudstack.org/debian/dists/

https://www.shapeblue.com/cloudstack-packages/
