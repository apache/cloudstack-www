---
layout: post
title: Apache CloudStack 4.22.2.0 Release
description: The Apache CloudStack project is pleased to announce the release of CloudStack 4.22.2.0.
tags: [announcement]
authors: [vladi]
slug: cloudstack-4.22.2.0-release
---

[![](ACS-4.22.2.0.png "Apache CloudStack 4.22.2.0 Release")](/blog/cloudstack-4.22.2.0-release)

## Apache CloudStack LTS Maintenance Release 4.22.2.0

The Apache CloudStack project is pleased to announce the release of CloudStack 4.22.2.0.

The CloudStack 4.22.2.0 release is a maintenance release as part of its 4.22.x LTS branch and contains around 170 fixes and improvements since the CloudStack 4.22.1.0 release. Some of the highlights include:

{/* truncate */}

· **SystemVM template updated to Debian 12.15** – The template used for virtual routers, console proxy and secondary storage VMs is now built on Debian 12.15, so system VMs get the latest Debian fixes and security updates.

· **Ubuntu 26.04 LTS support** – Management servers and KVM hosts can now run on Ubuntu 26.04 LTS. The Debian packages have also been updated to work with Java 21.

· **Incremental NAS backups for KVM** – After the first full backup, the NAS backup provider can back up only the data that changed since the previous backup. For large VMs this means much smaller backups and much shorter backup windows. The feature is enabled per zone with `nas.backup.incremental.enabled`, and a new full backup is taken every 10 backups by default (`nas.backup.full.every`).

· **OpenTelemetry tracing for the API** – When the OpenTelemetry Java agent is attached to the management server, every API call is traced and labelled with the API command name, with database queries and outgoing HTTP calls shown as part of the same trace. This makes it much easier to see where a slow API call spends its time. Without the agent nothing changes and there is no overhead.

· **Additional metrics for VM orchestration** – The management server now publishes its internal metrics over JMX, and plugins can register metrics of their own. Operators can watch them with the JMX monitoring tools they already use.

· **Import VM improvements** – KVM VMs can now be imported from disks on Ceph RBD primary storage, just as data volumes already could. Imported volumes keep the disk format the hypervisor reports, and the import always runs on a host that can reach the chosen storage pool, which avoids failures in zones with several clusters.

· **Removing VMs from instance groups** – A VM can now be taken out of its instance group simply by updating it with an empty group. Previously this was only possible by editing the database or removing the VM.

· **KVM "hint dedicated" VM setting** – The new `kvm.hint.dedicated` VM setting tells the guest OS that its vCPUs run on dedicated physical CPUs, so the guest kernel can apply optimisations meant for that setup. This helps latency-sensitive workloads that use CPU pinning.

· **Netris network plugin improvements and fixes** – The Netris integration gains support for L2 networks, CloudStack Kubernetes Service clusters, redundant VPC virtual routers, VPN on NATted offerings, autoscale groups and NAT/port forwarding on secondary IPs, together with a number of fixes.

· **Linstor storage plugin improvements** – Linstor volumes now support incremental snapshots on secondary storage and incremental NAS backups, and CloudStack can authenticate to the Linstor controller with an API token. Live migration with storage into Linstor and snapshots of encrypted Linstor volumes have also been fixed.

· **Console proxy performance optimizations** – Opening many console sessions at the same time is now more reliable, and closing a console tab now also closes the VNC connection on the KVM host. An optional reconnection window (`consoleproxy.session.reconnection.window`) lets a dropped console session reconnect.

· **Faster template listing** – A new optimised query path for `listTemplates` skips the heavy template database view. In clouds with many templates this greatly reduces response times and database load. It is off by default and can be turned on with `template.list.bypass.view`.

· **Optimised network statistics collection** – VM network statistics are now collected with a few batched database queries per VM, instead of two queries for every NIC. This lowers the database load in large environments.

CloudStack LTS branches are supported for 24 months and will receive updates for the first 18 months and only security updates in the last 6 months.

Apache CloudStack is an open-source software system designed to deploy and manage large networks of virtual machines, as a highly available, highly scalable Infrastructure as a Service (IaaS) cloud computing platform. CloudStack includes an intuitive user interface and rich API for managing the compute nodes, networking software, and storage resources, that allows users to build feature-rich public and private cloud environments. The project became an Apache top-level project in March, 2013 and is currently deployed in thousands of organizations globally.

More information about Apache CloudStack can be found at: https://cloudstack.apache.org/

## Documentation

What's new in CloudStack 4.22.2.0: https://docs.cloudstack.apache.org/en/4.22.2.0/releasenotes/about.html

The 4.22.2.0 release notes include a full list of issues fixed, as well as upgrade instructions from previous versions of Apache CloudStack, and can be found at: https://docs.cloudstack.apache.org/en/4.22.2.0/releasenotes/

The official installation, administration, and API documentation for each of the releases are available on our documentation page: https://docs.cloudstack.apache.org/

## Downloads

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

##### A Word from the Community

<div className="row">
<div className="col col--3">

![](/img/authors/vladi.jpg "Vladimir Petrov")

</div>
<div className="col col--9">
<div className="fst-italic">
“Apache CloudStack 4.22.2.0 is the result of a community-wide effort. As release manager, I’d like to thank everyone who reported issues, contributed fixes and improvements, reviewed changes, and tested the release candidates. Your work helped to bring new features, 170+ fixes and improvements to the 4.22 LTS branch.

The new Ubuntu 26.04 LTS support expands deployment options, while incremental NAS backups for KVM reduce the amount of data backed up after the initial full backup. The support for OpenTelemetry tracing and additional VM orchestration metrics make it easier to diagnose issues in your CloudStack environment. The release also gives CloudStack users more flexibility when importing VMs and improves the performance of console access, template listings, and network statistics collection.”
</div>

\- Vladimir Petrov, CloudStack PMC Member, 4.22.2 Release Manager
</div>
</div>
