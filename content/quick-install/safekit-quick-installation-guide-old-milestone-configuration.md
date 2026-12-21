---
title: "Legacy SafeKit configuration for Milestone"
description: "Previous step-by-step configuration of SafeKit for Milestone XProtect, including the virtual IP settings required for failover. Kept for reference."
canonical: "https://safekit.eviden.com/quick-install/safekit-quick-installation-guide-old-milestone-configuration/"
category: "quick-install"
lang: "en"
topics: "Old step by step configuration of the SafeKit / Milestone XProtect solution"
hashpart: "old-step-by-step-configuration-of-the-safekit--milestone-xprotect-solution"
image: "/images/en/safekit-high-availability-solutions-vms.jpg"
display_image: "/images/en/safekit-high-availability-solutions-vms.webp"
image_alt: "Video surveillance control room protected by SafeKit: video wall and cameras connected to two redundant servers with real-time replication"
primary_image: true
large_image_preview: true
socialImageWidth: 1200
socialImageHeight: 675
socialImageType: "image/jpeg"
twitterCard: "summary_large_image"
schemaType: "TechArticle"
---

# Legacy SafeKit configuration for Milestone {#legacy-safekit-configuration-for-milestone}

<div class="hero">

<div class="hero-copy">

Previous step-by-step configuration of SafeKit for Milestone XProtect, including the virtual IP settings required for failover. Kept for reference.

See the information below for further details.

</div>

![Video surveillance control room protected by SafeKit: video wall and cameras connected to two redundant servers with real-time replication](/images/en/safekit-high-availability-solutions-vms.webp)

</div>

![Legacy SafeKit configuration for Milestone](/images/en/safekit-milestone-xprotect-1024-legacy.svg "w:512")

## Old step by step configuration of the SafeKit / Milestone XProtect solution {#old-step-by-step-configuration-of-the-safekit--milestone-xprotect-solution}


![Warning](/images/en/warning-small.png)


Be careful, some specific steps are required to configure on the virtual IP address else the failover is not working.

### 1. Launch the SafeKit console {#1-launch-the-safekit-console}

  * Launch the web console in a browser on one cluster node by connecting to `http://localhost:9010`.
  * Enter `admin` as user name and the password defined during installation.


You can also run the console in a browser on a workstation external to the cluster.


![Warning](/images/en/warning-small.png)


The configuration of SafeKit is done on both nodes from a single browser.


![Note](/images/en/note.png)


To secure the web console, see Securing the SafeKit web console in the User's Guide.


![Start the SafeKit web console to configure the  cluster](/images/en/appli-1.png)


### 2. Configure node addresses {#2-configure-node-addresses}

  * Enter the node IP addresses.
  * Then, click on `Apply` to save the configuration.


![Warning](/images/en/warning-small.png)


If node1 or node2 background color is red, check connectivity of the browser to both nodes and check firewall on both nodes for troubleshooting.


![Note](/images/en/note.png)


This operation will place the IP addresses in the `cluster.xml` file on both nodes (more information in the training with the command line).


![Enter the nodes of the  cluster](/images/en/appli-3.png)


### 3. Choose the module {#3-choose-the-module}

  * In the Configuration tab, click on the .safe module.


![Note](/images/en/note.png)


The console finds xxx.safe in the 'Application_Modules/demo/' directory on the server side if you dropped a module there during installation.


![Choose the module for ](/images/en/appli-4.png)


### 4. Configure the module {#4-configure-the-module}

  * Choose an automatic start of the module at boot without delay.
  * Normally, you have a single heartbeat network on which the replication is made. But, you can define a private network if necessary.
  * Check that the replicated directories are installed on both nodes and contain the application data.  
Replication of data and also logs is required for a database.  
You can add new replicated directories as needed.
  * Enter a virtual IP address. A virtual IP address is a standard IP address in the same IP network (same subnet) as the IP addresses of both nodes.  
Application clients must be configured with the virtual IP address (or the DNS name associated with the virtual IP address).  
The virtual IP address is automatically switched in the event of a failure.
  * `start_prim` and `stop_prim` must contain starting and stopping of the application.  
You can add new services in these scripts.  
Check that the names of the services in these scripts are those installed on both nodes, otherwise modify them in the scripts.
  * Stop the services configured in `start_prim` on both nodes.
  * On Windows and on both nodes, with the Windows services manager, set `Boot Startup Type = Manual` for all the services registered in `start_prim` (SafeKit controls the start of services in `start_prim`).


![Warning](/images/en/warning-small.png)


If SQL is on the management server:

  * The [SQL system databases](<https://learn.microsoft.com/en-us/sql/relational-databases/databases/system-databases>) (like master.mdf and mastlog.ldf) must be located in the same directories on both nodes. The directories must be configured as replicated.
  * SQL must be also installed at the same location in the file system on both nodes because the read-only [SQL resource database](<https://learn.microsoft.com/en-us/sql/relational-databases/databases/resource-database>) is located in the binary and is required for the failover. This database does not need to be replicated.
  * The SQL Milestone databases (.mdf and .ldf) must be located in the same directories on both nodes. The directories must be configured as replicated. Milestone databases are as follows according this [article](<https://doc.milestonesys.com/xprotect/xprotect-management-client/2026r1/en/change-the-location-and-name-of-a-sql-server-database.html>).


![Warning](/images/en/warning-small.png)


Note that if a process name is displayed in Process Checker, it will be monitored with a restart action in case of failure. Configuring a wrong process name will cause the module to stop right after its start.


![Note](/images/en/note.png)


The "Apply" button will report the configuration in the `userconfig.xml`, `start_prim`, `stop_prim` files on both nodes (more information in the training with the command line).


![Enter the  module settings](/images/en/appli-7-1.png)


### 5. Verify successful configuration {#5-verify-successful-configuration}

  * Check the success message (green) on both nodes and click Next.


![Check the  module configuration success](/images/en/appli-9-2.png)


### 6. Do not start anything and click on the Close button {#6-do-not-start-anything-and-click-on-the-close-button}


![Warning](/images/en/warning-small.png)


Do not start anything and click on the Close button because special configuration is required on the virtual IP address before starting


![Select the  node with the up-to-date data](/images/en/appli-10-1.png)


### 7. Go to desktop of node 1 and set the virtual IP address in internal Milestone files {#milestone-files}


![Note](/images/en/note.png)


Since Milestone 2022 R3, this step is not useful and will be made automatically with "Server Configurator - Registering servers - http://virtual-IP" in a next step.

In a Powershell command line as Administrator, execute on node 1 this script:
    
    
    c:/safekit/modules//bin/UpdateAuthServerUri.ps1


![Note](/images/en/note.png)


This script sets the virtual IP address in 2 internal Milestone files:
    
    
    C:\ProgramData\Milestone\XProtect Management Server\ServerConfig.xml
    
    
        <AuthorizationServerUri>http://**< virtual-ip>**/IDP</AuthorizationServerUri>
    
    
    C:\Program Files\Milestone\XProtect Management Server\IIS\IDP\appsettings.json
    
    
        "Authority": "http://**< virtual-ip>**/IDP"


![Warning](/images/en/warning-small.png)


We assume at this step that the virtual IP address has been correctly configured in the previous steps (the script uses the virtual IP address entered in the SafeKit console and stored in `userconfig.xml`).


![Note](/images/en/note.png)


### 8. Start node 1 as primary in the console, the node with up-to-date data {#8-start-node-1-as-primary-in-the-console-the-node-with-up-to-date-data}

We assume since Step 7 that node 1 has the up-to-date replicated directories.

Force the start of node 1 as primary. When node 2 will be started, all data from node 1 will be copied to node 2.


![Warning](/images/en/warning-small.png)


If you make the wrong choice, you run the risk of synchronizing outdated data on both nodes.


![Warning](/images/en/warning-small.png)


It is also assumed that the application is stopped on node 1 so that SafeKit installs the replication mechanisms and then starts the application in the `start_prim` script.


![Force the start as primary of the  node with the up-to-date data](/images/en/appli-11-bis.png)


### 9. Wait for the transition to ALONE (green) {#9-wait-for-the-transition-to-alone-green}

  * Node 1 should reach the ALONE (green) state, which means that the `start_prim` script has been executed on node 1.


![Warning](/images/en/warning-small.png)


If the status is ALONE (green) and the application is not started, check output messages of `start_prim` in the Application Log of node 1.


![Warning](/images/en/warning-small.png)


If node 1 does not reach ALONE (green) state, analyze why with the Module Log of node 1.


![Warning](/images/en/warning-small.png)


If the cluster is in `WAIT (red) not uptodate - STOP (red) not uptodate` state, stop the WAIT node and force its start as primary.


![The first  node starts as primary and becomes ALONE](/images/en/appli-11-bis-bis.png)


### 10. In the desktop of node 1, stop, then register on the vitual IP address and restart the Milestone Management Server {#10-in-the-desktop-of-node-1-stop-then-register-on-the-vitual-ip-address-and-restart-the-milestone-management-server}

Execute the following bullets on node 1 according the menu in the image:

  * Right-click on the **Milestone Management Server** icon in the taskbar.
  * **Stop Management Server Service**
  * Then choose **Server Configurator...** and register the virtual IP address.
  * **Start Management Server Service**


![Note](/images/en/note.png)


This procedure registers the node 1 management server in the SQL database (running on node 1) through a connection to the virtual address.


![Warning](/images/en/warning-small.png)


Before Milestone 2022 R3 version, the registration may have deleted the virtual IP address configuration in the internal Milestone files. In this case, repeat [Step 7](#milestone-files).


![Note](/images/en/note.png)


Note: To register a version before Milestone 2020 R2, use **Change encryption settings...**


![Register the management server in Milestone 2020+](/images/en/milestone-management-server-register-2020.png)


### 11. In the desktop of node 1 with Milestone Management Client, set the virtual IP address in URLs for services and network {#11-in-the-desktop-of-node-1-with-milestone-management-client-set-the-virtual-ip-address-in-urls-for-services-and-network}


![Note](/images/en/note.png)


Since Milestone 2022 R3, this step is not useful and has been made automatically with "Server Configurator - Registering servers - http://virtual-IP".

According the image:

  1. Start **Milestone XProtect Management Client** on node 1.
  2. In the **Tools** menu, select **Registered Services**. 
     * In the **Add/Remove Registered Services** window, select a service in the list and click on **Edit**.
     * In the **Edit Registered Service** window, change the URL address of the service with the same URL address but containing the virtual IP address.
     * Repeat these steps for all services listed in the window.
  3. In the same window, click on **Network**. 
     * In the **Network Configuration** window, change the URL address of the server with the same URL address but containing the virtual IP address.


![Set the virtual IP address in the URLs and in the Milestone Management Client](/images/en/milestone-url-vip.png)


### 12. In the desktop of node 1 with Milestone Management Client, set the administrator roles to ensure a correct failover {#role}


![Note](/images/en/note.png)


If Milestone "Windows authentication" has been configured with an Active Directory, the user/password will be retrieved in the external AD on the secondary node after a failover, so there is no special configuration.

When you start the Milestone XProtect Management Client, you have to authenticate either with "Windows authentication" or "Basic authentication" ([click here to see the screenshot](</images/en/milestone-management-server-connect.png>)).

Open **Milestone XProtect Management Client** and in **Security / Roles** (see image)

  * Set the Windows group **BUILTIN\Administrators** . Thus an administrator user on the secondary will be able to connect to Milestone on the secondary with "Windows authentication".
  * Create a user with a "Basic authentication" (**Admin** in the image) to be sure to re-authenticate on the secondary node after a failover. For "Basic authentication", the user/password is stored in the SQL database and will be retrieved on the secondary node after a failover.


![Warning](/images/en/warning-small.png)


By setting the BUILTIN\Administrators group, you will be able to authenticate on the seconday node with a local Windows administrator.

Else no authentication will be possibe with a local Windows account on the secondary after a failover.

It's because the BUILTIN\Administrators group has the same SID on both nodes. For other local groups or local users, authentication will not be possible on the secondary because SIDs are different between both nodes even if they have the same name.


![Set roles in the Milestone Management Client](/images/en/milestone-management-server-roles.png)


### 13. Go to the desktop of node 2 and set the virtual IP address in internal Milestone files {#milestone-files-2}


![Note](/images/en/note.png)


Since Milestone 2022 R3, this step is not useful and will be made automatically with "Server Configurator - Registering servers - http://virtual-IP" in a next step.

In a Powershell command line as Administrator, execute on node 2 this script:
    
    
    c:/safekit/modules/milestone/bin/UpdateAuthServerUri.ps1


![Note](/images/en/note.png)


This script sets the virtual IP address in 2 internal Milestone files:
    
    
    C:\ProgramData\Milestone\XProtect Management Server\ServerConfig.xml
    
    
        <AuthorizationServerUri>http://**< virtual-ip>**/IDP</AuthorizationServerUri>
    
    
    C:\Program Files\Milestone\XProtect Management Server\IIS\IDP\appsettings.json
    
    
        "Authority": "http://**< virtual-ip>**/IDP"

### 14. In the desktop of node 2, register the management server on the vitual IP address {#14-in-the-desktop-of-node-2-register-the-management-server-on-the-vitual-ip-address}

  * Choose **Server Configurator** in the taskbar of node 2 and register it on the virtual IP address (see image).
  * Then **Stop Management Server Service**.


![Warning](/images/en/warning-small.png)


The account of the user executing the registration on node 2 must have the administrator role in Milestone on node 1.

If it is the local administrator on node 2 who makes the registration, the built-in Windows group `BUILTIN\Administrators` must have been set in Management Client / Security / Roles at [Step 12](#role). Else the registration will not work.


![Note](/images/en/note.png)


This procedure registers the node 2 management server in the SQL database (running on node 1) through a connection to the virtual address.


![Warning](/images/en/warning-small.png)


With a version of Milestone before 2022 R3, the registration may have deleted the virtual IP address configuration in the internal Milestone files. In this case, repeat [Step 13](#milestone-files-2).


![Register the management server with Milestone 2020+](/images/en/milestone-management-server-register-2020.png)


### 15. Start node 2 {#15-start-node-2}

  * Start node 2 with its contextual menu.
  * Wait for the SECOND (green) state.


![Note](/images/en/note.png)


Node 2 stays in the SECOND (magenta) state while resynchronizing the replicated directories (copy from node 1 to node 2).

This may take a while depending on the size of files to resynchronize in replicated directories and the network bandwidth.

To see the progress of the copy, see the Module Log of node 2 with the verbose option without forgetting to refresh the window.


![The first  node starts as primary and becomes ALONE](/images/en/appli-11.png)


### 16. Verify that the cluster is operational {#16-verify-that-the-cluster-is-operational}

  * Check that the cluster is green/green with services running on the PRIM node and not running on the SECOND node.


Only changes inside files are replicated in real time in this state.


![Warning](/images/en/warning-small.png)


Components that are clients of services must be configured with the virtual IP address. The configuration can be done with a DNS name (if a DNS name has been created and associated with the virtual IP address).


![The second  node starts as SECOND](/images/en/appli-12.png)


### 17. Configure the virtual IP address in recording servers {#17-configure-the-virtual-ip-address-in-recording-servers}

  * Either install the recording servers, specifying the virtual IP address in the installation URL.
  * Or, on the recording servers side, set the virtual IP address in the following fields of 
        
        C:\ProgramData\Milestone\XProtect Recording Server\RecorderConfig.xml
        
            <server><address>
        
            <server><authorizationserveraddress>

  * Connect the Milestone Management Client and the Milestone Smart Client on the virtual IP address.


### 18. Management Client and Smart Client are not functioning properly after node switch {#18-management-client-and-smart-client-are-not-functioning-properly-after-node-switch}

In a clustered XProtect® Management Server setup, Smart Client and Management Client show various issues after a node switch. The issue is related to tokens being generated on different nodes before and after the node switch, and to problems accessing certain certificates needed for token validation. A solution is available (for versions 2022 R3 to 2023 R2, see Milestone KB).

The issue is solved in Milestone 2023 R3.

### 18. Testing {#18-testing}

  * Stop the PRIM node by scrolling down its contextual menu and clicking Stop. **Do not use swap for a first test** (see why below).
  * Verify that there is a failover on the SECOND node which should become ALONE (green).
  * And with Microsoft Management Console (MMC), check the failover of services (stopped on node 1 in the `stop_prim` script and started on node 2 in the `start_prim` script).


![Warning](/images/en/warning-small.png)


If your system is PRIM-SECOND and everything is functioning properly, perform a stop on the PRIM and verify that everything is working correctly on node2, which becomes ALONE.If everything is okay, initiate a start on node1, which will resynchronize the replicated directories from node2.

If things go wrong, stop node2 and force the start as primary of node1, which will restart with its locally healthy data at the time of the stop.

The swap involves a stop-start of the PRIM, which will resynchronize the data from node2 immediately after its stop, leaving no chance for a restart on healthy data if there is a replication configuration issue.


![Warning](/images/en/warning-small.png)


If the application is not started on node 2 while the state is ALONE (green), check output messages of the `start_prim` script in the Application Log of node 2.


![Warning](/images/en/warning-small.png)


If ALONE (green) is not reached, analyze why with the Module Log of node 2.


![Note](/images/en/note.png)


More information on tests in the User's Guide


![Stop the  module on the PRIM server](/images/en/appli-19-2022.png)