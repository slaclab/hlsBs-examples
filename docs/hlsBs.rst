hlsBs Examples and Tutorial
===========================

This tutorial shows how to use the HLS build and development system tools (**hlsBs**)
using 8 example HLS projects, labeled *ex0, ex1, ex2, ex3, ex4, ex5, ex6, ex7*. Each
highlights a particular feature of **hlsBs**.

.. list-table:: hlsBs Examples
   :header-rows: 1

   * - Ex
     - Demonstrates
   * - :ref:`ex0 <ex0-label>`
     - The basics
   * - :ref:`ex1 <ex1-label>`
     - ex0, targeting 2 FPGAs
   * - :ref:`ex2 <ex2-label>`
     - Chained processing, with FPGA0 feeding FPGA1
   * - :ref:`ex3 <ex3-label>`
     - Generating components by wildcarding include files
   * - :ref:`ex4 <ex4-label>`
     - Generating components with two different #define values
   * - :ref:`ex5 <ex5-label>`
     - Combines :ref:`ex3 <ex3-label>`'s includes + :ref:`ex4 <ex4-label>`'s defines
   * - :ref:`ex6 <ex6-label>`
     - ex5 with all defaults
   * - :ref:`ex7 <ex7-label>`
     - How to quickly modify command line parameters

A complete summary is :ref:`Example Description <example_descriptions-label>`.

Getting Started
---------------
The next few sections provide context and details. For the *let's
just try it* crowd, skip to
:ref:`Tutorial - Preliminaries <tutorial_preliminaries-label>` or even
further to
:ref:`Tutorial - The Annotated Version <tutorial_annotated_version-label>`,
then come back to here.  Documents like this are rarely linearly read.

Where is the code?
~~~~~~~~~~~~~~~~~~
The code is in the
`hlsBs-examples <https://github.com/slaclab/hlsBs-examples>`_ repository. It
uses `ruckus <https://github.com/slaclab/ruckus>`_ as a submodule, so specify
*\-\-recursive* or the more modern *\-\-recurse-submodules* when cloning it.

Vitis IDE/GUI Compatibility
~~~~~~~~~~~~~~~~~~~~~~~~~~~
**hlsBs** is designed to be compatible with the Vitis GUI/IDE. The
various steps may be mixed and matched, using whichever is the most
convenient or appropriate.

About the GUI
^^^^^^^^^^^^^
While the Vitis IDE/GUI has usability issues, it does have some nice features.
It is very cautious, which means sometimes unnecessary and time-consuming
steps are repeated, *just to be safe*.

Since **hlsBs** is a command line implementation of the steps found in the
*IDE/GUI*, for those new to *HLS* and depending on your personal style, the *IDE/GUI*
could be a reasonable starting point, a place to *learn the ropes*. Once
comfortable, the workflow of **hlsBs** will be recognizable.

Besides being able to script operations and streamline common tasks,
**hlsBs** deals with multi-component projects better than the GUI. Here
multi-components arise from:

- Making tweaks to the code/pragmas to study resource/performance trade-offs.
- A chain of FPGAs, where each receives data from the previous with different
  HLS processing on each FPGA in the chain.


The GUI has a very nice facility to compare multiple components for
resource/performance trade-offs. Even if **hlsBs** is used to produce
the output products, the GUI can be very helpful in comparing them.


For More Information
~~~~~~~~~~~~~~~~~~~~
This tutorial is just a starting point. See the
`hlsBs Reference Manual <https://slaclab.github.io/ruckus/hlsBs/index.html>`_ within the
`ruckus <https://github.com/slaclab/ruckus>`_ repository's documentation for
a more complete description of all of **hlsBs**'s capabilities. **hlsBs**
is more than a fancy *make*, it is meant to aid in the development of
HLS code, catering to specific HLS nuances and common usage patterns.


The 30,000ft / 9144m look at **hlsBs**
--------------------------------------
This illustrates a typical **hlsBs** workflow, covering the initial setup
and commonly used commands. Don't worry if some of it seems mysterious; that's
for the rest of this document.


Setup - Overview
~~~~~~~~~~~~~~~~
The following need only be done one time at each login.

.. code-block:: bash

   $ bash              # Spawn a clean shell
   $ hlsToolChain      # Define the site-specific search path for Vitis version settings script
   $ hlsBs-examples    # Setup the hlsBs examples tutorial, project-specific
                       # User-written projects would have something similar
   $ hlsVersion 2024.2 # Select Vitis Version 2024.2, uses the path established by hlsToolChain
   $ exSelect ex0      # Select the ex0 project, relevant because there are multiple examples

.. note::

   To make the **hlsBs** commands available to the shell, the **hlsBs**
   setup script, *setup_hls.sh* located in *hlsBs/scripts* subdirectory within
   `ruckus <https://github.com/slaclab/ruckus>`_, must be sourced.

   The **hlsBs** setup script can be sourced either

   - at shell login

     - there is nothing project- or Vitis-specific in **hlsBs**'s setup

   ..

   - as part of the project's setup -- here the project is **hlsBs-examples**.

     - Since `ruckus <https://github.com/slaclab/ruckus>`_,
       which **hlsBs** is a part of, is often a submodule
       of the project, its setup script can be conveniently located relative
       to the project's directory tree, thus removing the need for an absolute
       path to locate it.

   ..

   - The **hlsBs** setup script can be executed multiple times

     - it cleans up its context and is quick so neither is an issue.
     - implies no issue if working on multiple projects, each sourcing
       this setup script.

   If there are multiple projects under a common package (*e.g.*
   **hlsBs-examples**), then consider something similar to *exSelect*
   to select the current target project.  This is not common, so something
   like *exSelect* is generally unnecessary.

.. warning::

   **hlsBs** does not set up the Vivado license servers. This is so
   site-dependent that it was deemed out of **hlsBs**'s scope.

   Some, but not all, targeted FPGAs demand a license server when running
   the Vitis implementation stage. If so, the license server will have to
   be set up.

Command Flow - Overview
~~~~~~~~~~~~~~~~~~~~~~~
This is the general usage pattern of the main **hlsBs** commands.
The commands use the :ref:`Project File <project_file-label>` specific to
each example and a common set of C++ source code files, which together produce
the various *HLS* output products.

  The specifics of the :ref:`Project File <project_file-label>` are ignored in
  this section, focusing on the **hlsBs** commands.

hlsWs, hlsCfg
^^^^^^^^^^^^^
**hlsWs** & **hlsCfg** are one-time commands at:

- a new project creation or
- a structural change to the project (generally, just **hlsCfg**),

    - *e.g.* when adding a new or modifying an existing configuration.

.. code-block:: bash

   $ hlsWs  --create # Create the workspace
   $ hlsCfg --create # Create the configuration files and components

hlsRun
^^^^^^
This is the workhorse and is the **hlsBs** command used almost exclusively
after creating the workspace and configuration files/components.

.. code-block:: bash

   $ hlsRun --csim=make      # Make csim.exe
   $ hlsRun --csim=run       # Run csim.exe
   $ hlsRun --synthesis      # Create the synthesis
   $ hlsRun --cosim          # Run the CoSim
   $ hlsRun --package        # Create a .dcp
   $ hlsRun --implementation # Create the implementation (the .zip file)
   $ hlsRun --ip             # Rename the .dcp and augment the permissible FPGA families in the .zip

Any combination of these stages can be run with a single **hlsRun** command:

.. code-block:: bash

   $ hlsRun --csim=m,r                      # Do the csim make and run, abbreviations are allowed
   $ hlsRun --package --implementation --ip # Run these stages
   $ hlsRun --all --exclude=ip              # Run all but the ip stage

hlsExe, hlsGdb
^^^^^^^^^^^^^^
These are used to run/debug a specific component's *csim.exe*, most commonly
when developing, debugging, and verifying the code.

.. code-block:: bash

   $ hlsExe <component-name>  [options]
   $ hlsGdb <component-name>  [options]

They target a single component, thus differing from ``hlsRun --csim=run``
which can target one or many components and which has no ability to run *gdb*.

   They also offer the ability to modify the set of command line
   options, for example, changing the number of tests or the test vectors
   as opposed to ``hlsRun`` which always uses the *csim_argv* in the
   configuration file as the source of the command line parameters.

   See :ref:`ex7 <ex7-label>` for all the ways this can be done.

hlsVersion
^^^^^^^^^^
**hlsVersion** selects the Vitis version to use.  Since the products
(*workspace*, *configuration file*, *components*, *csim.exe*, *etc.*) are
Vitis version dependent, the previous steps, starting with **hlsWs**, must
be rerun if the workspace and/or configuration files have not already been
created for this new version.

   For this tutorial, changing versions is optional.  It is meant to
   illustrate how easy it is to work with different Vitis versions.

.. code-block:: bash

   # Change from Vitis Version 2024.2 -> 2025.1
   $ hlsVersion 2025.1


.. _tutorial_preliminaries-label:

Tutorial - Preliminaries
========================
Some of what is in this section is here to provide context -- *the
why things are done the way they are*. For the impatient, skip ahead to
:ref:`Tutorial - The Annotated Version <tutorial_annotated_version-label>` and
revisit this later.

What does the example code do?
------------------------------
While what the code actually does is unimportant, the terse description for
the interested is

- Copies an input stream -> temporary stream -> output stream, adding some
  constants during each copy.

Source Directory Layout
-----------------------
Every new *HLS* project starts with laying out the project's directory
structure. **hlsBs** is agnostic about the layout.

As a concrete example, **hlsBs-examples** uses the following directory
structure for the user written files:

.. code-block:: bash

   hlsBs-examples/
   └── firmware/
       ├── scripts/
       │   └── setup_env.sh
       ├── shared/
       │   ├── include/
       │   │   └── streams/           -- Shared common includes
       │   │       └── Streams.hh
       │   └── src/
       │       └── streams/           -- Shared common source code
       │           ├── StreamsTb.cc
       │           └── StreamsHls.cc
       ├── ex0/
       │   └── project/
       │       └── Streams.py         -- The ex0 Project File
       ├── ex1/
       │   └── project/
       │       └── Streams.py         -- The ex1 Project File
       ├── ex2/
       │   └── project/
       │       └── Streams.py         -- The ex2 Project File
       ├── ex3/
       │   └── project/
       │       └── Streams.py         -- The ex3 Project File
       ├── ex4/
       │   └── project/
       │       └── Streams.py         -- The ex4 Project file
       ├── ex5/
       │   └── project/
       │       └── Streams.py         -- The ex5 Project File
       ├── ex6/
       │   └── project/
       │       └── Streams.py         -- The ex6 Project File
       └── ex7/
           └── project/
               └── Streams.py         -- The ex7 Project File

Most setups will only have one project, but this tutorial has 8. In a one-project
setup, the *ex\*/* and *shared/* directories are not necessary, moving their
subdirectories to be under firmware.

   Distinguish this directory structure from that of the eventual HLS
   :ref:`products directory <products_directory-label>`. Think of this as the
   *input* file layout and the *products* as the output file layout.

Creating your own project
-------------------------
The above is a suggested **hlsBs** layout for the project's source
code.  **hlsBs** can accommodate any directory structure, but
if you are at a loss where to start,
`ruckus <https://github.com/slaclab/ruckus>`_, the repository
that **hlsBs** lives in, contains a nice script to produce a very
similar directory layout. It is a great place to start and tailor to
your needs.

By default, **hlsBs** assumes the :ref:`Project File <project_file-label>`,
a file necessary to take full advantage of **hlsBs**'s capabilities, is
located in the **project/** directory directly under the *project* root.
The Project File name can be anything; select something meaningful,
not, for example *Project.py*.

.. note::

   To be technically correct, by default, **hlsBs** locates the project root
   as the parent directory of the Project File's directory. This means that
   the directory containing the Project File need not be named *project/*, but the
   name *project* is descriptive.

   The project root matters because file specifications (*e.g.* the source files,
   include path, even the output products) are typically located relative to the
   project root.

   The location and naming of the Project File is a convention, not a requirement
   of **hlsBs**. **hlsBs** can accommodate naming and placing it anywhere.


.. admonition:: Recommendation
   :class: tip

   - If you have more than one project under a common directory/repo, isolate
     the shared code as above.

   - Create a root directory for each project, here these are
     *ex0, ex1, ex2, ex3, ex4, ex5, ex6, ex7*.

   - Create a directory called *project/* under the project root directory to
     hold the Project definition file.

   - Create any project code specific directories in the same fashion as the
     shared code but under the project root, *i.e.* *ex0*, *ex1*, *etc.*

.. _products_directory-label:

Products Directory
~~~~~~~~~~~~~~~~~~
**hlsBs-examples** uses the **hlsBs** default layout of the products directory tree,
placing it under the project root directory tree, *i.e.*, the *ex\** directory tree

.. code-block:: bash

   hlsBs-examples/
   └── firmware/
       ├── ex0/
       │   └── products/
       │       ├── build/
       │       │   ├── cfg/2024.2/    -- The configuration files
       │       │   ├── include/       -- Special hlsBs includes
       │       │   ├── ip/2024.2/     -- ip log and journal files
       │       │   └── ws/2024.2/     -- Workspace, holds components
       │       └── ip/2024.2/         -- Final .dcp and .zip products
       ├── ex1/
       ├── ex2/
       ├── ex3/
       ├── ex4/
       ├── ex5/
       ├── ex6/
       └── ex7/

All products, except the special *include* directory, have a version-dependent
subdirectory.


..  admonition:: Recommendation
    :class: tip

    While **hlsBs** does not require this layout of the output products -- it
    provides simple ways to specify any layout -- there should be a good reason
    for not using it. Having conventions is good when others use your project.


.. _setup_details-label:

Setup
-----
This is one of many different ways to do the setup.  It comes down to personal
preference and project needs.  It is convenient and **hlsBs**
friendly. A design goal was to have as few references to absolute file paths
as possible and to have them well contained. **hlsBs** requires only two such
paths. These are the topics of the next section.


Define Site and Project Specifics
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~
There is one site-specific and one project-specific definition. Neither
can be part of the *hlsBs-examples* repository nor **hlsBs** itself,
since both contain absolute file paths specific to the site and the project.

- Site Specific - the Vitis installation directory tree(s)
- Project Specific - the project's setup script, here

  - *hlsBs-examples/firmware/scripts/setup_env.sh*

.. _hlsToolChain-label:

hlsToolChain
~~~~~~~~~~~~
This is bash function or alias defines the environment variable
**HLSBS_XILINX_SETUP** used by **hlsVersion** to locate and source the
settings script for a specified Vitis Version.

While this definition could be entered on the command line via an
``$ export HLSBS_XILINX_SETUP=<xxx>``, this is inconvenient at best.

- Need to remember the path to the site's Vitis installation.
- The syntax is awkward, with various characters needing to be escaped
  to avoid misinterpretation by the shell.

For these reasons it is recommended to capture this in a script that either

- directly does the export

  - here *hlsToolChain* could be the name of a script defining the environment variable
- defines an alias to do the export
- defines a shell function that does the export

Both of the last two just enter a name (here *hlsToolChain*) into the bash shell.
The shell function is the better option, avoiding the error-prone and
fragile escaping.

As a concrete example, this is what a bash shell function would be for SLAC.

 .. code-block:: bash

    hlsToolChain()
    {
       export HLSBS_XILINX_SETUP='/sdf/group/faders/tools/xilinx/${version}'
    }


- The variable **version** will be translated to the Vitis version when
  requested by **hlsVersion**.

  .. tip::

     Locating the correct *settings64.sh* script involves a file search.

     If the versions of Vitis at your site are not under a single directory path,
     different paths can be entered into a colon-separated list. Different paths
     may also avoid overly broad searches which can be slow.

.. _hlsBs_examples-label:

hlsBs-examples
~~~~~~~~~~~~~~
This will be used to source the project setup script.

.. code-block:: bash

   alias hlsBs-examples="source <path_to>/hlsBs-examples/firmware/scripts/setup_env.sh"

Defining this alias is not strictly necessary, it is more of a convenience
to avoid remembering and typing long file paths. If using an alias, as is done
here, name the alias after something related to your project.

   Cd'ing to the *hlsBs-examples/firmware* directory and sourcing
   *scripts/setup_env.sh* is perfectly acceptable. The aliases are useful if
   you deal with a number of projects scattered around the file system.

Recommendation
~~~~~~~~~~~~~~
To save typing and avoid needing to remember long file paths:

   - Since both **HLSBS_XILINX_SETUP** and project paths are relatively
     stable, create a shell script where all your personal aliases and
     bash shell functions are defined and enter **hlsToolChain** and
     the alias to the project's setup files (here **hlsBs-examples**) into it.

     - **hlsToolChain** is just the name chosen here to set the Vitis
       settings search path.
     - The name is a personal choice.

   ..

   - Source this alias defining script in your login script, making the
     aliases available for use.

     - Both are innocuous, basically just definitions, so entering them into
       the login script has minimal impact

       - Once properly typed, they cannot fail -- always a concern in a login script.

       - The only concern is possible name pollution in the shell.

         - The **hlsBs** commands are all prefixed by *hls* to help avoid name conflicts.

   ..

   - Alternatively, source it when needed.

   ..

   - Since typically `ruckus <https://github.com/slaclab/ruckus>`_ will
     be a submodule of the user's project's directory tree, it may be
     convenient to source the **hlsBs** setup script by a relative path within
     the project's setup script rather than a one-time source at the
     shell's login.


.. _tutorial_annotated_version-label:

Tutorial -- The Annotated Version
=================================
Presuming :ref:`hlsToolChain <hlsToolChain-label>` and
:ref:`hlsBs-examples <hlsBs_examples-label>` have been defined, this
begins a type-along tutorial, a bash karaoke. All the commands and their
expected outputs are presented here.


bash - Spawn a clean shell
--------------------------

.. code-block:: bash

   $ bash

..

This is to start with as clean a shell as possible.

.. note::

   The spawning of a new bash shell is strictly personal preference. It makes
   it easy to get back to a clean shell by simply exiting - the shell
   equivalent of *rm -rf* for files. Try it, you may find you like it.

   It is not perfect since environment variables and bash shell
   function names get carried over, so it is best to spawn the shell
   immediately on opening a new session.

..

hlsToolChain - Vitis Search Path
--------------------------------

.. code-block:: bash

   $ hlsToolChain

This defines the environment variable **HLSBS_XILINX_SETUP** which is
used by **hlsVersion** to locate and source the version-specific Vitis/HLS
setup script.

.. warning::

   Setting up the Vivado license server is a user responsibility.

hlsBs-examples - Project Setup
------------------------------

.. code-block:: bash

   $ hlsBs-examples

This sources the **hlsBs-examples** setup script.  This setup script itself
sources **hlsBs** setup script which makes the **hlsBs** command set available
to the shell.

  Cd'ing to the **hlsBs-examples** directory and sourcing the setup script
  directly is an alternative. When working with multiple projects, having an alias
  that is easy to remember, instead of a complete file path, can help.

Sourcing of the **hlsBs** setup script within the project's setup script
rather than at shell login time is purely personal preference. There are
pros and cons.

.. list-table:: Sourcing **hlsBs** setup script
   :header-rows: 1

   * - Which
     - Pros
     - Cons
   * - At shell login
     - | There is nothing Vitis-version or
       | package-specific, so **hlsBs** setup
       | can be a one-time at login thing.
     - | Issue is:
       | Where is **ruckus**, which contains **hlsBs**?
       |
       | Since the absolute path to the **hlsBs**
       | setup script is hard-coded into
       | whatever sources it, this somewhat
       | implies there is a single, central
       | checked-out version of **ruckus**.
       |
       | This is not common practice.
   * - | In the package's
       | setup script
     - | Since **ruckus** is commonly
       | a submodule of the project,
       | the **hlsBs** setup script can be
       | found relative to the project.
       |
       | Eliminates specifying an absolute path.
     - | If working on more than one project
       | this can result in unnecessarily
       | sourcing the **hlsBs** setup script
       | multiple times.
       |
       | Not serious,
       | **hlsBs** setup is quick, so
       |  - very small time penalty
       |  - it is careful to clean-up
       |  - does not accumulate context
       |

.. admonition:: Recommendation
   :class: tip

   Weighing the above pros and cons:

   While the absolute correct thing to do is source it once, usage patterns
   and convenience come down on the side of sourcing it as part of the
   project's setup script.

   Because of this, the **hlsBs** setup script is careful to not accumulate
   context if sourced multiple times, behaving as if each sourcing is the
   first.  Contrast this with the Vitis setup scripts that keep adding to
   various colon-separated environment variables.

      For example, the necessary paths in PYTHONPATH get appended with
      every sourcing. Particularly deadly if some paths are version
      dependent and one switches versions. This may be corrected in future
      releases after AMD/XILINX was notified of this. This is a problem
      **hlsVersion** must contend with.

hlsVersion - Set Vitis Version
------------------------------

.. code-block:: bash

   $ hlsVersion 2024.2
   Setting Xilinx to version = 2024.2

.. _ex0-label:

exSelect - Select ex0 Project
-----------------------------

.. code-block:: bash

   $ exSelect ex0
   ex = <path_to>/hlsBs-examples/firmware/ex0/project/Streams.py

.. note::

   This is not a usual part of the **hlsBs** workflow. It is here
   only because **hlsBs-examples** contains multiple projects. Such a step
   is only necessary if a user's directory tree also contains multiple
   projects.

One can select any of the *ex\** examples. Here, we have started with the simplest, *ex0*.

   This section focuses on using the **hlsBs** commands with *ex0* as a target. The
   remaining examples focus on the more involved and somewhat tedious
   :ref:`Project File <project_file-label>` which define the configuration and component
   file contents.

hlsWs - Workspace Creation
--------------------------
Before creating the workspace, check on its status

.. code-block:: bash

   $ hlsWs --status  # Check on the status of the workspace
   ==============================================================================
   Workspace - Status
   ------------------
   Workspace : <path_to>/hlsBs-examples/firmware/ex0/products/build/ws/2024.2
   State     : Does not exist
   ==============================================================================

As expected, the workspace does not exist, so we need to create it.

.. note::

   If for some reason the workspace does exist, say this tutorial was started,
   but you now wish to start over with a clean slate, it can be removed by
   ``$ hlsWs --remove``

Now create the workspace.

.. code-block:: bash

   $ hlsWs --create
   Vitis Server started on port '41429'.
   ==============================================================================
   Workspace - Create
   ------------------
   Workspace : <path_to>/hlsBs-examples/firmware/ex0/products/build/ws/2024.2
   State     : Created
   ==============================================================================
   Shutting down Vitis server running on port '41429'

The workspace has now been created.

.. note::
   The Vitis utilities doing the creation take a fair amount of time,
   The design of Vitis means starting a time-consuming Vitis server, even
   when asking for just the version number.

   For the interested, the server is IO limited. In the case
   of Vitis 2026.2, some 22,000 GETATTR were requested and 2,000 files
   were opened to create what seems to be an in memory representation of
   the attributes for all known FPGAs.

   An attempt was made (see
   `The Commands/hlsServer <https://slaclab.github.io/ruckus/hlsBs/index.html>`_) to amortize this by starting a persistent server. This was of limited
   success. Only ``hlsWs --create`` and ``hlsCfg --create | --replace`` are
   able to make use of this server. All stages that *hlsRun* invokes, start and
   stop their own server. Given that *hlsWs* and *hlsCfg* are very close to
   one-time project setup commands and the stages under *hlsRun* are run
   multiple times, the value of the starting a persistent server is limited.
   If one does *hlsWs* and *hlsCfg* many times, then the time can
   be reduced from ~30 seconds to < 2 seconds by doing ``hlsServer --start``.



hlsCfg - Configuration/Component Creation
-----------------------------------------
Before creating configuration files and components, check on their state.

   .. tip::

      Doing a ``-list`` or ``--dry-run`` is useful when doing more complex
      multi-component projects. It allows checking of the expected results
      before doing something unintended. For this simple, single component,
      it is not as useful.

      Almost all commands also have a ``--dry-run`` parameter to see what would have
      been done and many have a ``--list`` parameter.

.. code-block:: bash

   $ hlsCfg --list
   ==============================================================================
   Listing Configurations & Components
   -----------------------------------
   Workspace           : <path_to>/hlsBs-examples/firmware/ex0/products/build/ws/2024.2
   Vitis Version       : 2024.2
   Build time          : 20260625125755
   Project.Root        : <path_to>/hlsBs-examples/firmware/ex0
          .File        : <path_to>/hlsBs-examples/firmware/ex0/project/Streams.py
   Components          : *

   Existing
        None

   Missing
     1. Configuration  : <path_to>/hlsBs-examples/firmware/ex0/products/build/cfg/2024.2/streams.cfg
        Component      : <path_to>/hlsBs-examples/firmware/ex0/products/build/ws/2024.2/streams

   Cruft
        None
   ==============================================================================

After some global information about the project setup, the listing classifies the
configuration files and components into 3 categories:

.. list-table:: Component Categories
   :header-rows: 1

   * - Category
     - Meaning
   * - Existing
     - Configuration files/components that exist.
   * - Missing
     - Configuration files/components that are missing
   * - Cruft
     - Configuration files/components present, but not defined by the Project File.

The *Existing* and *Missing* are self-explanatory and, as expected, all are *Missing*.

The *Cruft* category has been found to be useful.  Sooner or later, via typos, not cleaning
up properly or changing the set in the Project File, *Cruft* creeps in. For simple projects
this is generally not an issue, but for multi-component projects it can be.

.. note::

   The listing can be trimmed by category and component name.

   - *--list* option can accept category qualifiers (*existing, missing, cruft*)

      - *e.g.* ``--list=missing,cruft`` or ``--list=e`` (abbreviations are accepted)

  ..

   - | Using a positional parameter, ``<component-names>`` or
     | the optional parameters ``--components=<component-names>``

     - where ``component-names`` can be specified as

       - an explicit string
       - a wildcard
       - list of any comma-separated combination of the above two

     In this simple example, the only component is *stream*.

   ..

   For details do ``$ hlsCfg --help``

..

   | If, for some reason, categories other than **Missing** are not empty, clean them with
   | ``$ hlsCfg '*' --clean``

Now create the configurations/components.

.. code-block:: bash

   $ hlsCfg --create
   Vitis Server started on port '46585'.
   ==============================================================================
   Creating Configuration + Component
   ----------------------------------
   Workspace     : <path_to>/hlsBs-examples/firmware/ex0/products/build/ws/2024.2
   Vitis Version : 2024.2
   Build time    : 20260625131240
   Project.Root  : <path_to>/hlsBs-examples/firmware/ex0
          .File  : <path_to>/hlsBs-examples/firmware/ex0/project/Streams.py
   Components    : *


   Creating Missing -> Existing
     1. Configuration : <path_to>/hlsBs-examples/firmware/ex0/products/build/cfg/2024.2/streams.cfg
        Component     : <path_to>/hlsBs-examples/firmware/ex0/products/build/ws/2024.2/streams
   ==============================================================================

The configuration file and component have now been created.

Two flags of interest can be added:

- *\-\-verbose*  Gives more complete information on the global context and
  contents.
- *\-\-dry-run*  Tells what would have happened, but does not do the action.

Additional actions are:

- *\-\-clean*    Removes configuration file(s) and component(s)
- *\-\-replace*  Replaces configuration file(s) and component(s)

All actions target a default category and component selection, but can be
explicitly specified:

- the categories by ``--<action>=<categories of interest>``
- the components by positional parameters or ``--components=<selection>``

The defaults are:

.. list-table:: Default Categories & Components By Action
   :header-rows: 1

   * - Action
     - Category
     - Component
   * - list
     - all
     - '\*'
   * - create
     - missing
     - '\*'
   * - replace
     - existing
     - '\*'
   * - clean
     - existing
     - no default

Example:

List only components in the *existing* category that match the wildcard
specifications *a\** and *s\**

.. code-block:: bash

   $ hlsCfg --list=existing --components=a*,s*

.. note::
   As a convenience one can create and replace all by

   .. code-block:: bash

      $ hlsCfg --replace=existing,missing
      # or
      $ hlsCfg --replace=e,m

hlsRun - Output Products Creation
---------------------------------
Once the workspace and configuration files and components have been
created, **hlsWs** and **hlsCfg** have done their work and recede into
the backwaters until needed again. **hlsRun** becomes the main command.

**hlsRun** runs the various product creation stages either
individually or in any combination that is permissible -- *e.g.*
*cosim* cannot be run before *synthesis*.

.. list-table:: Run Stages
   :header-rows: 1

   * - Stage
     - What
   * - csim
     - The C simulation (clean, make, run)
   * - synthesis
     - The synthesis
   * - cosim
     - The CoSimulation
   * - package
     - The packaging (.dcp)
   * - implementation
     - The bit file (generally .zip)
   * - ip
     - Modifications of the .dcp and .zip files that have been found to be useful

hlsRun \-\-csim
~~~~~~~~~~~~~~~
To create/make the csim.exe

.. code-block:: bash

   $ hlsRun --csim=make

The first time this is run on a new component, Vitis is needed to create the
make file.

.. note::

   The Vitis output is extensive and uninformative, so is not included here.

The *\-\-csim* qualifier accepts a list of *clean,make,run,all* to match your
needs. They can be abbreviated to one character (*c,m,r,a*). If no list is
specified, the default is *all*, *i.e.* *clean,make,run*.

Once the make file has been created, **hlsBs** just uses it. This is much
faster.  Try a *clean* and *make* just to observe. The *--verbose* flag was
added to show what happened.

.. code-block:: bash

   $ hlsRun --csim=c,m --verbose  # Clean, Make, Run may be abbreviated to single character
   ==============================================================================
   Workspace         : <path_to>/hlsBs-examples/firmware/ex0/products/build/ws/2024.2
   Component
   Vitis Version     : 2024.2
   Build time        : 20260625140702
   Project.Root      : <path_to>/hlsBs-examples/firmware/ex0
          .File      : <path_to>/hlsBs-examples/firmware/ex0/project/Streams.py

   Git    .repo      : hlsBs-examples
          .branch    : main
          .dirty     : Dirty

   Run CSim          : Clean,Make (fast)
   ----------------------------------------
     1. Component    : <path_to>/hlsBs-examples/firmware/ex0/products/build/ws/2024.2/streams
        Removing
        obj/StreamsTb.o
        obj/StreamsHls.o
        obj/../../../../../../../../../src/streams/StreamsTb.d
        obj/../../../../../../../../../src/streams/StreamsHls.d
        csim.exe
        --------------------
        Building:
        Compiling ../../../../../../../../../src/streams/StreamsTb.cc in debug mode
        Compiling ../../../../../../../../../src/streams/StreamsHls.cc in debug mode
        Generating csim.exe
   ==============================================================================

The next logical step is to run it.  Of course any combination of *clean*,
*make*, *run* can be used.  Since it was just made, only need *\-\-csim=run*.

.. code-block:: bash

   $ hlsRun --csim=r
   ==============================================================================
   Workspace         : <path_to>/hlsBs-examples/firmware/ex0/products/build/ws/2024.2
   Component
   Vitis Version     : 2024.2
   Build time        : 20260625141032
   Project.Root      : <path_to>/hlsBs-examples/firmware/ex0
          .File      : <path_to>/hlsBs-examples/firmware/ex0/project/Streams.py

   Run CSim          : Run (fast)
   ----------------------------------------
     1. Component    : <path_to>/hlsBs-examples/firmware/ex0/products/build/ws/2024.2/streams

   Stream.source = Internal
         .incval =   0
         .defval =   0
          ntests =   5 (Streams.py)

     0. Success
     1. Success
     2. Success
     3. Success
     4. Success

   INFO [HLS SIM]: The maximum depth reached by any hls::stream() instance in the design is 100
   ==============================================================================

.. warning::

   If the configuration composition substantially changes (*e.g.* a new source
   file was added or an existing one removed), the configuration file needs to
   be rebuilt.  When doing **hlsCfg \-\-replace**, the component will be removed,
   taking the make file with it, so that when **hlsRun \-\-csim** is executed,
   it will have to go through the slow Vitis method.

.. note::

   **hlsBs** has been designed to use the slow method when no make file exists
   and the fast method when it does.  If there is a corner case **hlsBs** has
   missed, one can force the slow method by adding *\-\-slow*.  The default is

    - *make* file exists -> Use the fast method
    - *make* file does not exist -> Use the slow method

How Fast is Fast?
^^^^^^^^^^^^^^^^^
These are the elapsed times for the 25 or so components in the SNL test suite. The
total time was approximately 1.5 minutes vs 11 minutes for a *make*.

.. list-table:: Run Slow vs Fast
   :header-rows: 1

   * - Action
     - Slow
     - Fast
     - Notes
   * - clean
     - 10s
     - .25s
     - |
       | Vitis (slow method) insists on doing a make after a clean.
       | Fast only does what it is told.
   * - make
     - 7.7s
     - 2.6s
     -
   * - make (no need)
     - 9.8s
     -  .26s
     - |
       | Vitis (slow method) always remakes the make file
       | The purpose of the make file is unclear.
       | Fast only does what it is told.
   * - run
     - 9.9s
     -  .24s
     -
   * - clean, make
     -  10s
     -   2.7s
     -
   * - clean,make,run
     - 10s
     -  2.5s
     -

The time savings is in avoiding the Vitis CSIM utility that starts and stops
the Vitis server, a ~30 second overhead for each invocation.


hlsRun [ --synthesis \| --cosim \| --package \| --implementation \|
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~
Can now create these products. Unfortunately there is no *fast* method. These
all invoke **Vitis** or **Vivado**, so get your favorite beverage.

.. admonition:: Recommendation

   While all can be combined in a single command, *i.e.*

   .. code-block:: bash

      $ hlsRun --syn --cosim --package --impl # Can abbreviate to uniqueness
       ...or...
      $ hlsRun --all --exclude=csim,ip

   it is not recommended unless this is a remake of the components in a known
   working project. The amount of output makes it very easy to miss warning/error
   messages. **hlsBs** tries to abort the sequence on error, but it never hurts
   to check.

hlsRun \-\-ip=zip,dcp
~~~~~~~~~~~~~~~~~~~~~

This stage selectively produces two output products that have been found to be
useful.  These products are modifications of the standard Vitis/Vivado *.dcp*
and *.zip* build products. The default is to produce both.

- Renaming the internal name carried in *.dcp* file (from the
  *\-\-implementation* stage)

  - The internal name of the standard *.dcp* file is fixed to a constant string.
  - This makes it difficult/impossible when the final FPGA image is composed
    of multiple *.dcp* files
  - This gives the ability to uniquely name it.

    - The default is after the component, but can be user determined.

..

- Modify the families of acceptable FPGAs this can run on contained in the
  *.zip* file (from the *\-\-package* stage).

  - At times the same FPGA image can be run on different families of FPGAs.
  - The knowledgeable user can set this set of families.
  - While *family* has a default, it may not be appropriate.

    - It is the one parameter here that likely should not be defaulted.

Given the time involved in producing the original *.dcp* and *.zip*, by just modifying
this file rather than creating multiple versions, this can save a lot of time. One is
also assured it is the same image with just a name change.

.. note::

   Using the default output directory structure, these files are placed outside
   the *build/* directory. The *build/* directory is generally **not** committed to
   *git*.  By being placed outside of the *build/* directory, unless an explicit
   entry is placed in *.gitignore*, these files will be committed to *git*.

   This is by design:

   - Time-wise, they are very expensive to produce.
   - Because of these files are large, make sure such files have the *lfs* attribute set.

Additional Commands
-------------------
These commands are less commonly used, but are very handy when they are needed.

hlsExe, hlsGdb
~~~~~~~~~~~~~~
These are used when developing, debugging or verifying *one* specific component
and, as such, differ from **hlsRun \-\-csim** which targets a user-specified *set*
of components.

   A very useful feature of these two commands is the ability to modify the
   command-line options, for example, changing the number of tests or the test
   vectors as opposed to ``hlsRun`` which always uses the *csim_argv* in the
   configuration file as the source of the command-line parameters.

   There is a lot more to this feature, see :ref:`ex7 <ex7-label>`.

Example: Change the default number of tests from 5 to 6.

.. code-block:: bash

   $ hlsExe streams --ntests=6

   Stream.source = Internal
         .incval =   0
         .defval =   0
          ntests =   6 (CommandLine)

     0. Success
     1. Success
     2. Success
     3. Success
     4. Success
     5. Success

**hlsGdb** works similarly, except it invokes gdb on *csim.exe*.

Example:

.. code-block:: bash

   $ hlsGdb streams --ntests=6
   .
   .
   .
   (gdb) start
   Temporary breakpoint 1 at 0x21e53d: file ../../../../../../../../../../src/streams/StreamsTb.cc, line 94.
   Starting program: <path_to>/hlsBs-examples/firmware/ex0/products/build/ws/2024.2/streams/streams/hls/csim/build/csim.exe --ntests=5 --ntests=6
   [Thread debugging using libthread_db enabled]
   Using host libthread_db library "/lib/x86_64-linux-gnu/libthread_db.so.1".

   Temporary breakpoint 1, main (argc=3, argv=0x7fffffffb4d8) at ../../../../../../../../../../src/streams/StreamsTb.cc:94
   94	   SrcStream srcStream;
   (gdb) c
   Continuing.

   Stream.source = Internal
         .incval =   0
         .defval =   0
          ntests =   6 (CommandLine)

   [New Thread 0x7ffff77ff640 (LWP 2361379)]
     0. Success
     1. Success
     2. Success
     3. Success
     4. Success
     5. Success

   INFO [HLS SIM]: The maximum depth reached by any hls::stream() instance in the design is 100
   [Thread 0x7ffff77ff640 (LWP 2361379) exited]
   [Inferior 1 (process 2361373) exited normally]
   (gdb) quit

hlsBs
~~~~~
Prints a manpage giving a brief summary and description of all the **hlsBs** commands.

.. code-block:: bash

   $ hlsBs

It is a highly condensed version of this document, but does document the
options for the simpler commands.

  - While condensed, it is still too extensive to be included here. Try it.

hlsBsInfo
~~~~~~~~~
Prints information about the version of **hlsBs** itself.

.. code-block:: bash

   $ hlsBsInfo --print

   HlsBs.version    : v1.1.0
        .author     : JJRussell
        .email      : russell@slac.stanford.edu
        .timestamp  : 1795033374
        .commit     : 2026-11-18 12:22:54

  $ hlsBsInfo --version
  v1.1.0

hlsCtx
~~~~~~
This displays the hidden context used by **hlsBs**, namely values of environment
variables it uses

.. parsed-literal::

   $ hlsCtx

   **HLSBS Project Environment Variables**
   HLSBS_ROOT           = <path_to>/hlsBs-examples/firmware/submodules/ruckus/vitis/hlsBs
   HLSBS_VERSION        = v1.1.0
   HLSBS_XILINX_SETUP   = <path_to>/tools/xilinx/${version}
   HLSBS_XILINX_VERSION = 2024.2
   HLSBS_PROJECT        = <path_to>/hlsBs-examples/firmware/ex0/project/Streams.py


hlsServer
~~~~~~~~~
Starts/Stops/Queries a persistent Vitis server.

.. code-block:: bash

   $ hlsServer --start
   hlsServer started: pid=3552688 port=49213 version=2024.2 log=~/.hlsBs/server-2024.2.log
   hlsServer warming up: triggering the server\'s one-time device-family init so it is paid now rather than on your first hlsCfg/hlsComp.
                     (~1-2 min on a cold node; use --no-warmup to skip)
   Vitis client connected to server already running on port '49213'.
   hlsServer warmup complete (22.9s).

   $ hlsServer --status

   hlsServer status:
     pid            : 3552688
     port           : 49213  (reachable)
     xilinx_version : 2024.2
     uptime         : 0h01m06s
     log            : ~/.hlsBs/server-2024.2.log

   $ hlsServer --stop
   hlsServer stopped: pid=3552688 port=49213

A persistent server reduces the time of *hlsWs* and *hlsCfg* creation from
~30 seconds < 2 seconds.  Unfortunately it is ignored by the various stages
the *hlsRun* invokes.  These stages all start and stop their own server.

.. tip::

   If used, periodically clean-up the *~/.hlsBs* directory. It can get quite
   large.

hlsGui
~~~~~~
Once the configuration files and components have been created, if desired,
the Vitis GUI can be activated by

.. code-block:: bash

   $ hlsGui

It will use the workspace as defined in this priority order:

- The command line parameter, ``--workspace=<workspace>``
- The environment variable, HLSBS_WORKSPACE
- The Project File

One can use the Vitis IDE/GUI as usual on the **hlsBs** created configuration
files and components.

.. _project_file-label:

The Project File
================
This important file contains all the information necessary to produce the
various products, *i.e.* the workspace, configuration files, components,
*etc.*, and where to place them in the directory structure.

The general features are documented in the
`hlsBs Reference Manual <https://slaclab.github.io/ruckus/hlsBs/index.html>`_
within the
`ruckus <https://github.com/slaclab/ruckus>`_ repository's documentation.
It is a Python file so, much as one cannot document all that a programming
language can do (it is open-ended), it is impossible to document all that
can be done with the Project File. There are many ways to *skin the cat*.
The fallback is to present a number of examples showing what is possible.

.. warning::

   Avoid shoehorning a complicated project into one of these fairly simple
   examples.

   **hlsBs**'s Project File, being Python, is capable of so much more. Hopefully
   concepts presented in these examples are simple and orthogonal, so
   that once they are understood, mixing and matching are straight-forward.

Rather than being annotated in this document, the *hlsBs-examples*'
Project Files have been extensively internally documented. Each example
illustrates and explains its new feature.

.. note::
   The `hlsBs Reference Manual <https://slaclab.github.io/ruckus/hlsBs/index.html>`_
   within the `ruckus <https://github.com/slaclab/ruckus>`_ repository's documentation
   more completely and formally documents all the features with an (non-working) example
   Project File.

The examples are:

.. _example_descriptions-label:

.. list-table:: Example Descriptions
   :header-rows: 1

   * - Project
     - What it does
   * - ex0
     - | Basic one component generator for a project with
       |
       | 1 test bench file
       | 1 hls synthesis file
       | 1 include path
       | 1 target FPGA
   * - :ref:`ex1 <ex1-label>`
     - | 2 components
       | Same code as ex0, but targeting 2 FPGAs
   * - :ref:`ex2 <ex2-label>`
     - | Daisy-chained project
       |
       | 2 different builds
       | Build 0, targets 2 FPGAs
       | Build 1, targets 1 FPGA
       | Yielding         3 components
   * - :ref:`ex3 <ex3-label>`
     - | Uses normal file wildcarding to coax the preprocessor into #including
       | these files into the test bench source code at compile time.
       |
       | Each wildcarded file produces a uniquely named component.
   * - :ref:`ex4 <ex4-label>`
     - | Uses values from lists to create two #define preprocessor macro names.
       |
       | Each value in the list produces a uniquely named component.
   * - :ref:`ex5 <ex5-label>`
     - | Combines
       |   - the wildcarding include file feature of ex3
       |   - the macro definitions of ex4
   * - :ref:`ex6 <ex6-label>`
     - | ex5 using defaults for many of the parameters
   * - :ref:`ex7 <ex7-label>`
     - | Demonstrates techniques of entering command line parameters
       |    - via an environment variable specified in the Project File
       |    - via a parameter file
       |    - directly on the command line


While the **hlsBs** commands for doing *ex0* were documented, its
`Project File <../../../firmware/ex0/project/Streams.py>`_ was
not covered in this documentation. The reader should take a moment to look at
that file before moving on to the *ex1* example.

.. _ex1-label:

ex1
---
The `ex1 Project File <../../../firmware/ex1/project/Streams.py>`_ is the
*ex0* Project File changed to have two FPGA targets for the same code. In this example,
only the FPGA clock speed is different.

#. Select this project

   .. code-block:: bash

      $ exSelect ex1

#. Create its workspace

   .. code-block:: bash

      $ hlsWs --create

#. | Before creating the configuration files, examine the Project File modifications.
   | This designates two FPGAs in the Project File.

   .. code-block:: python

      #                         Id                    Part  Clock   Uncertainty
      fpgas = ( Product.Fpga ('6ns', 'xcku115-flvb2104-2-i',   '6',        None),
                Product.Fpga ('5ns', 'xcku115-flvb2104-2-i',   '5',        None))

   ..

   The *uncertainty* specified as *None* implies *use the Vitis HLS defaults*.

#. | Form the set of contributors by binding the build definition and the FPGAs.
   | Identical to *ex0*, but here for continuity.

   .. code-block:: python

      contributors = Product.Contributors (Product.CtbBuilds ('build',  build),
                                           Product.CtbFpgas  ('fpga',   fpgas))

   ..


   There must be a *CtbBuilds* and a *CtbFpgas*, and they must be in that order.
   Of course one could use the keywords *ctb_builds=* and *ctb_fpgas=* to
   avoiding ordering conventions.

#. Modify the Component Name Template

   This defines the component template to produce a unique name using
   the *fpga.id* (*6ns* or *5ns*) to accomplish this and also to convey
   meaning to the component's name.

   .. code-block:: python

      # --------------------------------------------------
      # Component name template
      # Makes  <workspace>/{build_id}-{fpga.id}
      #  e.g.  products/build/ws/2024.2/streams-5ns
      # --------------------------------------------------
      cmp_template = Product.CmpTemplate (prefix   = 'cmp',
                                          template = '{build.id}-{fpga.id}')

   ..

   Two *Product Parameters* (a new important concept) have been used.

        .. note::

           A *Product Parameter* is effectively a variable holding the actual
           value for the product currently being built. The various
           contributors all define a set of *Product Parameters*, *e.g.* the
           :ref:`FPGA Product Parameters <fpga_product_parameters-label>`. The
           collection of all *Product Parameters* act much like a Python class
           that is pure data, no methods. See the
           `hlsBs Reference Manual <https://slaclab.github.io/ruckus/hlsBs/index.html>`_
           for more on *Product Parameters*.

   - {*build.id*}    - The identifier for the specific build that is being used.

      - The prefix, *build*, in *'{build.id}'* is user defined - it is the
        string '*build*', the first parameter, in the *Product.CtbBuilds*
        definition.

   - {*fpga.id*}     - The user-assigned identifier for the specific FPGA;
     think of it as a nickname.

     - The prefix, *fpga* on *'{fpga.id}'* is user defined - it is the string
       '*fpga*', the first parameter, in the *Product.CtbFpgas* definition.

   ..

   .. _fpga_product_parameters-label:

   - The complete set of FPGA Product Parameters is listed below and could
     also be used, provided they make the configuration file path unique.
     They also can be used to make the names more descriptive.

     .. list-table:: FPGA Product Parameters
        :header-rows: 1

        * - Prefix
          - Attribute
          - Product Parameter
          - Value0
          - Value1
        * - fpga
          - id
          - fpga.id
          - 6ns
          - 5ns
        * -
          - part
          - fpga.part
          - xcku115-flvb2104-2-i
          - xcku115-flvb2104-2-i
        * -
          - clock
          - fpga.clock
          - 6
          - 5
        * -
          - uncertainty
          - fpga.uncertainty
          - None
          - None

    In this example the configuration name is taken from the component name.
    It could be reversed. This ordering was chosen since the component name
    must be unique, whereas only the configuration path name need be unique.
    For example, the *fpga.id* could have been used as a directory with only
    the *build.id* specifying the configuration file name.

    Deriving the configuration file path from the component name seems more
    natural, but is personal preference.

    While the configuration name and component name are entirely independent,
    sanity suggests making them related.

    .. tip::

       While the *fpga.id* string can be anything, given that it is often used
       in composing file paths, it is recommended to stick with the usual
       alphanumerics and limit symbols to '-' and '_'. Because the
       *fpga.uncertainty* can contain *'+', '%', etc.*, it is not recommended
       for use in the *cfg_template*. Better to re-express it in a more
       canonical form in the *fpga.id*.


hlsCfg
~~~~~~
Assuming **hlsWs** has created the *ex1* workspace, create the two
configuration files and their respective components as follows.

.. code-block:: bash

   $ hlsCfg --create
   Vitis Server started on port '41953'.
   ==============================================================================
   Creating Configuration + Component
   ----------------------------------
   Workspace     : <path_to>/hlsBs-examples/firmware/ex1/products/build/ws/2024.2
   Vitis Version : 2024.2
   Build time    : 20260629124319
   Project.Root  : <path_to>/hlsBs-examples/firmware/ex1
          .File  : <path_to>/hlsBs-examples/firmware/ex1/project/Streams.py
   Components    : ['*']

   Creating Missing -> Existing
     1. Configuration : <path_to>/hlsBs-examples/firmware/ex1/products/build/cfg/2024.2/streams-5ns.cfg
        Component     : <path_to>/hlsBs-examples/firmware/ex1/products/build/ws/2024.2/streams-5ns

     2. Configuration : <path_to>/hlsBs-examples/firmware/ex1/products/build/cfg/2024.2/streams-6ns.cfg
        Component     : <path_to>/hlsBs-examples/firmware/ex1/products/build/ws/2024.2/streams-6ns
   ==============================================================================
   Shutting down Vitis server running on port '41953'

As expected, the two configuration files and components are created. Note how the
naming matches the templates.

hlsRun
~~~~~~

To demonstrate a feature of **hlsBs**, **hlsRun** can target a single component or
group of components. The following commands all create the make file and build
the *csim.exe* for the *streams-6ns* component.

.. code-block:: bash

   $ hlsRun streams-6ns --csim=m   # Explicit component name
   $ hlsRun '*-6ns' --csim=m       # Wildcard the component name. The '' prevents the shell from doing the wildcarding
   $ hlsRun --comp=*-6ns --csim=m  # Safer way to prevent the shell from doing the wildcarding
   ==============================================================================
   Workspace         : <path_to>/hlsBs-examples/firmware/ex1/products/build/ws/2024.2
   Component         : ['*-6ns']
   Vitis Version     : 2024.2
   Build time        : 20260629125145
   Project.Root      : <path_to>/hlsBs-examples/firmware/ex1
          .File      : <path_to>/hlsBs-examples/firmware/ex1/project/Streams.py
   Components        : ['*-6ns']

   Run CSim          : Make (fast)
   ----------------------------------------
     1. Component    : <path_to>/hlsBs-examples/firmware/ex1/products/build/ws/2024.2/streams-6ns
     .
     .
     .

Without the component specification, the default is to apply the specified action
(here ``--csim=m``) to all existing components.

Handy options to remember which configuration/components exist when the exact
component name is forgotten or mistyped are:

.. code-block:: bash

   $ hlsCfg --list           # Full listing of the existing, missing and cruft
   $ hlsCfg --list=existing  # Full listing of only the existing
   $ hlsRun --list           # Short listing of only the existing components names


In addition, **hlsRun** will provide both a complete list and a list of
suggestions which are close matches if a non-existent component name is used.
Useful when there are many components in the project and their name escapes you.

.. _ex2-label:

ex2
---
The `ex2 Project File <../../../firmware/ex2/project/Streams.py>`_ shows how to
use two separate *Product.Builds*, each paired with its own distinct FPGA(s).

   A potential use case would be a chained processing involving

   - one FPGA processing the input data
   - the next FPGA in the chain processing the output of the first, *etc.*

   with each FPGA using different *HLS* processing code.

   - The two builds can easily target any FPGA or set of FPGAs
   - The set of targeted FPGAs in the two builds are completely independent.

   The *ex2* project defines

   - 2 different builds (code sets)
   - First build targets 2 FPGAs
   - Second build targets 1 FPGA
   - Total of 3 components

#. Select the *ex2* project and create its workspace.

   .. code-block:: bash

      $ exSelect ex2
      $ hlsWs --create

   The relevant modifications in
   `ex2 Project File <../../../firmware/ex2/project/Streams.py>`_ are shown next.

#. Define the builds

   .. code-block:: python

      ctb_builds = (Product.CtbBuilds ('build', buildA),
                    Product.CtbBuilds ('build', buildB))

   These could have also been defined separately

   .. code-block:: python

      ctb_buildA = Product.CtbBuilds ('build', buildA)
      ctb_buildB = Product.CtbBuilds ('build', buildB)

   The advantage of the tuple definitions is that build references below have been
   indexed just like the *fpgas*.


#. Pair the builds with their targeted FPGAs

   .. code-block:: python

      contributors = ( Product.Contributors (ctb_builds[0], ctb_fpgas),
                       Product.Contributors (ctb_builds[1], ctb_fpgas[1]) )

   This illustrates that *build 0* targets both FPGA contributors and *build 1*
   only FPGA contributor #1.  Of course, there can be any number in the chain.
   In this example, there are 2. Using the tuple/list format allows one to
   construct arbitrary chains with a Python loop.  Admittedly, maybe not that
   interesting, since any real project likely has a fixed-length processing
   chain.

   .. note::
      Python lists also work.  Python tuples seem more appropriate since they
      are unmodifiable.

   The remainder of the Project File stays the same. The take-away -- the
   syntax of the Project File tries to make it easy to modify only what needs
   to be modified.


hlsCfg
~~~~~~
Assuming the workspace has been created, create the 3 components

.. code-block:: bash

   $ hlsCfg --create '*'
   Vitis Server started on port '43943'.
   ==============================================================================
   Creating Configuration + Component
   ----------------------------------
   Workspace     : <path_to>/hlsBs-examples/firmware/ex2/products/build/ws/2024.2
   Vitis Version : 2024.2
   Build time    : 20260925163018
   Project.Root  : <path_to>/sandbox/hlsBs-examples/firmware/ex2
          .File  : <path_to>/hlsBs-examples/firmware/ex2/project/Streams.py
   Components    : *

   Creating Missing -> Existing
   1. Configuration : <path_to>/hlsBs-examples/firmware/ex2/products/build/cfg/2024.2/streamA-5ns.cfg
      Component     : <path_to>/hlsBs-examples/firmware/ex2/products/build/ws/2024.2/streamA-5ns

   2. Configuration : <path_to>/hlsBs-examples/firmware/ex2/products/build/cfg/2024.2/streamA-6ns.cfg
      Component     : <path_to>/hlsBs-examples/firmware/ex2/products/build/ws/2024.2/streamA-6ns

   3. Configuration : <path_to>/hlsBs-examples/firmware/ex2/products/build/cfg/2024.2/streamB-5ns.cfg
      Component     : <path_to>/hlsBs-examples/firmware/ex2/products/build/ws/2024.2/streamB-5ns
   ==============================================================================
   Shutting down Vitis server running on port '43943'

..
   For some reason the sphinx render decided to make the following line bold
   The below is a hack to kill the bold
..


  | The 3 components are as expected, with
  |  - *buildA* targeting 2 FPGAs (#1 & #2)
  |  - *buildB* targeting 1 FPGA  (#3)

hlsRun
~~~~~~
Since component #3 uses a different build and targets a different FPGA, issues --
such as a bug in the code -- can arise, even when #1 and #2 succeed. This illustrates
how to explicitly target component #3:

.. code-block:: bash

   $ hlsRun --comp=streamB-5ns --syn --verbose

If you wish to just rebuild *csim.exe* for *streamA* variations

.. code-block:: bash

   $ hlsRun --comp=streamA* --csim=m

The selection of components (it can be any list of wildcards and explicit definitions)
is a general feature.

  The *--dry-run* option is available on most commands to see what would have happened.
  It is useful when a project has many targets as a quick check that the targeted
  components are as intended.


.. _ex3-label:

ex3
---
The `ex3 Project File <../../../firmware/ex3/project/Streams.py>`_ shows how a
generic piece of C++ code can be tailored by providing a file to be included at
compile time. In this example, in the *include/* directory is a subdirectory,
*seeds/*, holding two such include files,
`Seed1.hh <../../../firmware/shared/include/seeds/Seed1.hh>`_ and
`Seed2.hh <../../../firmware/shared/include/seeds/Seed2.hh>`_.

.. code-block:: bash

   include/
   └── seeds/
       ├── Seed1.hh
       └── Seed2.hh

In this toy example they only specify

- An integer used to seed the constants
- A message indicating the include file's name

.. admonition:: Recommendation
   :class: tip

   Create a dedicated directory, here *seeds*, to hold these and only
   such include files. It allows the wildcarding to be narrowly defined,
   reducing the odds of an unintended file being included.

   A dedicated directory is a common idiom to create a list of related files.

In the Project File, these pieces have been modified

#. Create the wildcard file path to the files to be included.

   .. code-block:: python

      # --------------------------------------------
      # Define the wildcard to select the Seed files
      # --------------------------------------------
      stream_seeds = os.path.join (include_path, "seeds", "Seed*.hh")

#. Generate the necessary *#defines* in *CFLAGS* to enable including the file.

   .. code-block:: python

      # -----------------------------------------------
      # These are included via a special #define
      # The 'defines' are only needed in the test bench
      # -----------------------------------------------
      defines     = Product.IncludeFile (name     = 'STREAM_SEED', # macro name
                                         inc_path ='{seed.path}',  # file path
                                         rel_path = include_path)  # relative path to file

   - *STREAM_SEED* is the macro name of the generated *#define*
   - *{seed.path}* is the file path of the file to be included for the target component
   - *rel_path*    instructs the generated file path to be relative to the include_path
   - Result is of the form for the first wildcarded file

     - | ``#define STREAM_SEED seeds/Seed1.hh``

#. Make the *#defines* available to the test bench source file, *i.e.* *tb_srcs*, but not
   **HLS** synthesis files, *i.e.* *syn_srcs*.

      - Good programming practice is to only include what is necessary.

   .. code-block:: python

      tb_srcs     = Product.Sources (root     = code_root,
                                     files    = 'src/streams/StreamsTb.cc',
                                     includes = includes,
                                     defines  = defines)

      syn_srcs    = Product.Sources (root     = code_root,
                                     files    = 'src/streams/StreamsHls.cc',
                                     includes = includes,
                                     defines  = None)

#. Modify the contributors specification to include these compile-time-loaded
   include files.

   .. code-block:: python

      # -------------------------------------------------------------------------
      # For the CtbFiles these attributes are defined
      #     seed.path          - Full path to the include file
      #     seed.dir           - The directory of the include file
      #     seed.name          - The file name of the include file
      #     seed.ext           - The file extension of the include file
      #
      # The 'defines' uses {seed.path} as the product parameter name for the include file
      # The 'cmp_template' uses {seed.name}
      #
      # Currently all Product.Ctb<Type> prefixes must be unique.
      # -------------------------------------------------------------------------
      contributors = Product.Contributors (Product.CtbBuilds ('build',  build),
                                           Product.CtbFpgas  ('fpga',   fpgas),
                                           Product.CtbFiles  ('seed',   stream_seeds))



#. Modify the *CfgTemplate* to include the file name of the included file,
   here *{seed.name}*. This will make the configuration name unique.

   .. code-block:: python

      # -----------------------------------------------------------------------
      # Construct the configuration file path template to create a unique name.
      # Including the include file's name, this will yield,
      #       e.g.  project.workspace/streamA--Seed1-6ns
      # -----------------------------------------------------------------------
      cfg_template = Product.CfgTemplate ('cfg',
                                         '{build.id}-{seed.name}-{fpga.id}')

      cmp_template = Product.CmpTemplate ('cmp', '{cfg.name}')

  Note:

  - Usually the configuration template is defined in terms of the configuration
    name. It was reversed here just to show that either ordering is acceptable.

  - This is not the default, which would be *{build.id}-{fpga.id}-{seed.name}'*,
    the order the contributors appear in the Product.Contributors constructor.
    Here it was felt that this was the better ordering - strictly up to the
    author's taste and judgement.

hlsCfg
~~~~~~
Assuming the *ex3* workspace has been created, now create the configurations/components.

.. code-block:: bash

   $ hlsCfg --create
   Vitis Server started on port '40481'.
   ==============================================================================
   Creating Configuration + Component
   ----------------------------------
   Workspace     : <path_to>/hlsBs-examples/firmware/ex3/products/build/ws/2024.2
   Vitis Version : 2024.2
   Build time    : 20260707141521
   Project.Root  : <path_to>/hlsBs-examples/firmware/ex3
          .File  : <path_to>/hlsBs-examples/firmware/ex3/project/Streams.py
   Components    : ['*']

   Creating Missing -> Existing
     1. Configuration : <path_to>/hlsBs-examples/firmware/ex3/products/build/cfg/2024.2/streams-Seed1-5ns.cfg
        Component     : <path_to>/hlsBs-examples/firmware/ex3/products/build/ws/2024.2/streams-Seed1-5ns

     2. Configuration : <path_to>/hlsBs-examples/firmware/ex3/products/build/cfg/2024.2/streams-Seed1-6ns.cfg
        Component     : <path_to>/hlsBs-examples/firmware/ex3/products/build/ws/2024.2/streams-Seed1-6ns

     3. Configuration : <path_to>/hlsBs-examples/firmware/ex3/products/build/cfg/2024.2/streams-Seed2-5ns.cfg
        Component     : <path_to>/hlsBs-examples/firmware/ex3/products/build/ws/2024.2/streams-Seed2-5ns

     4. Configuration : <path_to>/hlsBs-examples/firmware/ex3/products/build/cfg/2024.2/streams-Seed2-6ns.cfg
        Component     : <path_to>/hlsBs-examples/firmware/ex3/products/build/ws/2024.2/streams-Seed2-6ns
   ==============================================================================
   Shutting down Vitis server running on port '40481'

New components can be created just by adding more *.hh* files, *e.g.* *Seed3.hh*. This is a
selling point of using compile-time loaded include files -- new components can be created
without touching the base code. In some sense, the base code acts as a super-template to
construct variations.

hlsRun
~~~~~~
Make all the *csim.exe*'s with ``hlsRun --csim=m`` (not shown), then run only the
streams-Seed1-5ns component

.. code-block:: bash

   $ hlsRun '*Seed1-5ns' --csim=r --verbose
   ==============================================================================
   Workspace         : <path_to>/hlsBs-examples/firmware/ex3/products/build/ws/2024.2
   Component         : ['*Seed1-5ns']
   Vitis Version     : 2024.2
   Build time        : 20260707141709
   Project.Root      :<path_to>/hlsBs-examples/firmware/ex3
          .File      :<path_to>/hlsBs-examples/firmware/ex3/project/Streams.py

   Git    .repo      : hlsBs-examples
          .branch    : main
          .dirty     : Dirty

   Run CSim          : Run (fast)
   ----------------------------------------
     1. Component    : <path_to>/hlsBs-examples/firmware/ex3/products/build/ws/2024.2/streams-Seed1-5ns
        Running:

   Stream.source = <path_to>/hlsBs-examples/firmware/shared/include/seeds/Seed1.hh
         .incval =   1
         .defval =   0
          ntests =   5 (Default)

     0. Success
     1. Success
     2. Success
     3. Success
     4. Success

   INFO [HLS SIM]: The maximum depth reached by any hls::stream() instance in the design is 100
   ==============================================================================

In the output, just to illustrate the effect of the compile-time-include file,
the test bench has printed

- The name of the included file
- Its seed value *incval*

The *.defval* is the subject of the next example.


.. note::
   What was glossed over was *how the file got included* into the C++ code.
   Unfortunately, due to **HLS**'s inconsistent handling of quoted strings in *-D <value>*,
   the following must be added to any C++ file that wishes to include the file.

   .. code-block:: c++

      #include IMPORT_FILE(STREAM_SEED)

   See `StreamsTb.cc <../../../shared/src/streams/StreamsTb.cc>`_ for the
   exact usage in this example.

   Another thing to note is, because of potential ordering issues, **hlsBs**
   cannot *automatically* include the files. The user must have control of
   the ordering.

.. _ex4-label:

ex4
---
The `ex4 Project File <../../../firmware/ex4/project/Streams.py>`_ uses compile-time
*\#defines* to achieve results similar to the *ex3* example. Because there is no
equivalent of file wildcarding as in *ex3*, the wrinkle here is to define two lists of
*#define* macros.

#. Define the Set of Values

   This can be a single *Product.Value*, list, or tuple of *Product.Value*'s. To show
   how general this is, two sets, which will be associated with different
   :ref:`macro names <ex4_macro-label>` are created.

   .. code-block:: python

      values0   = ( Product.Value (id =  None, value = 20),
                    Product.Value (id = 'D30', value = 30) )

      values1   = ( Product.Value (id = 'X21', value = 21),
                    Product.Value (id = 'X31', value = 31) )


   Each *Product.Value* defines

   - An *id*

     - Generally used in configuration file path and/or component name
       construction to identify which *value* is being used in the component.

       In *Product.IncludeFile*, the include path's file name served this
       role.  There is no *natural* equivalent for *Product.Value*, so *id*
       must be user provided.


     - If specified as *None*, the *id* will be the *value*.
     - For simple cases, this may be sufficient, but if the value is complex, say
       *ap_fixed<10,7>* using this string in the configuration file path or component
       would make an unwieldy name and is not recommended.

   ..

   - A *value*

    - Can be any string that is a valid *\#define* target.

   .. note::

     It is easy to confuse the *id* which appears here with the *name*
     that appears in the :ref:`DefineValue <ex4_macro-label>` class.

       - The *id* is generally used in the component and/or configuration file
         template to uniquely name those entities. There is a unique *id*
         for each value.
       - The *name* is used as the macro's name in the *#define*. There is
         a unique macro *name* for each *set* of values.


#. Add to the List of Contributors

   Note that both *value0* and *value1* are used, illustrating that while there can
   only be one instance each of *Product.CtbBuilds* and *Product.CtbFpgas*, there
   can be as many *Product.CtbValues* and *Product.CtbFiles* as are needed.

   .. code-block:: python

      contributors = Product.Contributors (Product.CtbBuilds ('build',  build),
                                           Product.CtbFpgas  ('fpga',   fpgas),
                                           Product.CtbValues ('def',   value0),
                                           Product.CtbValues ('defx',  value1))


   The following product parameter names are defined for each generated configuration
   and component.

   .. list-table:: Value0 Product Parameters
      :header-rows: 1

      * - Prefix
        - Attribute
        - Product Parameter
        - Value0
        - Value1
      * - def
        - id
        - def.id
        - None -> 20
        - D30
      * -
        - value
        - def.value
        - 20
        - 30

   .. list-table:: Value1 Product Parameters
      :header-rows: 1

      * - Prefix
        - Attribute
        - Product Parameter
        - Value0
        - Value1
      * - defx
        - id
        - defx.id
        - X21
        - X31
      * -
        - value
        - defx.value
        - 21
        - 31

   ..

   There is a practical caveat:

   - The number of components is the product of all the contributors. This can
     get very large. In this example, the number of components would be

      - 1 Build * 1 FPGA * 2 Value0s * 2 Value1s = 4


        but it is easy to imagine:

      - 2  Builds, 2 FPGAs, 5 Value0's, 6 Value1's = 120 components

   ..

#. Construct the Component name

   Incorporate this into the component's template to ensure uniqueness
   and eventually the configuration's file path.

   .. code-block:: python

      cmp_template = Product.CmpTemplate ('cmp', '{build.id}-{def.id}-{defx.id}-{fpga.id}')

   Where:

   - The identifier of these *#define*'s has been referenced as *'{def.id}'* & *'{defx.id}'*
   - | This is the default if *cmp_template* is not specified or its parameters are *None* or omitted.

#. Provide the information needed to create the *CFLAGS*

   .. _ex4_macro-label:

   .. code-block:: python

      defines = ( Product.DefineValue (name = 'DEF_SEED', value =  '{def.value}'),
                  Product.DefineValue (name = 'DFX_SEED', value = '{defx.value}'))


   This will effectively add the following *define*'s to the C++ code

   .. code-block:: c++

      #define DEF_SEED <value0>
      #define DFX_SEED <value1>

#. Add to the Source's *#defines* *CFLAGS*

   .. code-block:: python

     tb_srcs = Product.Sources (root     = code_root,
                                files    = 'src/streams/StreamsTb.cc',
                                includes = includes,
                                defines  = defines)


hlsCfg
~~~~~~
Assuming the workspace for *ex4* has been created, now create the
configurations/components.

.. code-block:: bash

   $ hlsCfg --create
   Vitis Server started on port '45985'.
   ==============================================================================
   Creating Configuration + Component
   ----------------------------------
   Workspace     : <path_to>/hlsBs-examples/firmware/ex4/products/build/ws/2024.2
   Vitis Version : 2024.2
   Build time    : 20261002174023
   Project.Root  : <path_to>/hlsBs-examples/firmware/ex4
          .File  : <path_to>/hlsBs-examples/firmware/ex4/project/Streams.py
   Components    : *

   Creating Missing -> Existing
     1. Configuration : <path-to>/hlsBs-examples/firmware/ex4/products/build/cfg/2024.2/streams-20-X21-6ns.cfg
        Component     : <path-to>/hlsBs-examples/firmware/ex4/products/build/ws/2024.2/streams-20-X21-6ns

     2. Configuration : <path-to>/hlsBs-examples/firmware/ex4/products/build/cfg/2024.2/streams-20-X31-6ns.cfg
        Component     : <path-to>/hlsBs-examples/firmware/ex4/products/build/ws/2024.2/streams-20-X31-6ns

     3. Configuration : <path-to>/hlsBs-examples/firmware/ex4/products/build/cfg/2024.2/streams-D30-X21-6ns.cfg
        Component     : <path-to>/hlsBs-examples/firmware/ex4/products/build/ws/2024.2/streams-D30-X21-6ns

     4. Configuration : <path-to>/hlsBs-examples/firmware/ex4/products/build/cfg/2024.2/streams-D30-X31-6ns.cfg
        Component     : <path-to>/hlsBs-examples/firmware/ex4/products/build/ws/2024.2/streams-D30-X31-6ns

     5. Configuration : <path-to>/hlsBs-examples/firmware/ex4/products/build/cfg/2024.2/streams-20-X21-5ns.cfg
        Component     : <path-to>/hlsBs-examples/firmware/ex4/products/build/ws/2024.2/streams-20-X21-5ns

     6. Configuration : <path-to>/hlsBs-examples/firmware/ex4/products/build/cfg/2024.2/streams-20-X31-5ns.cfg
        Component     : <path-to>/hlsBs-examples/firmware/ex4/products/build/ws/2024.2/streams-20-X31-5ns

     7. Configuration : <path-to>/hlsBs-examples/firmware/ex4/products/build/cfg/2024.2/streams-D30-X21-5ns.cfg
        Component     : <path-to>/hlsBs-examples/firmware/ex4/products/build/ws/2024.2/streams-D30-X21-5ns

     8. Configuration : <path-to>/hlsBs-examples/firmware/ex4/products/build/cfg/2024.2/streams-D30-X31-5ns.cfg
        Component     : <path-to>/hlsBs-examples/firmware/ex4/products/build/ws/2024.2/streams-D30-X31-5ns
   ==============================================================================

New configurations/components can be created just by adding more *Product.Value*'s
to the *values* list.

   The use of *#defines* has the disadvantage of modifying the Project File. Contrast
   this with *ex3*'s *\#include* technique where files are just added to the */seeds*
   directory -- the Project File is not modified.

.. note::

   With some straight-forward Python code plus some user creativity, these *ids* and
   *values* could be

   - read in from an external file
   - define the values in another Python file and import that file into the
     project script.

     - *e.g.* ``values = MyValues.get ()``


   Providing a method of reading the *ids* and *values* from a file was considered,
   but rejected due to the vagaries of what the file format should be. With some
   experience, perhaps a standard will emerge and it can be provided.


hlsExe
~~~~~~
After making all the *csim.exe*'s with ``hlsRun --csim=m``, run only the
streams-20-X21-6ns component using **hlsExe** instead of **hlsRun**.

**hlsExe**'s advantage is parameters can be modified on the command line.
Here the default of 5 tests was modified to 10 tests.

.. _command_line_demo-label:

.. code-block:: bash

   $ hlsExe streams-20-X21-6ns --ntests=10

   Stream.source = Internal
         .incval =   0
         .defval =  20
         .dfxval =  21
          ntests =  10 (CommandLine)

     0. Success
     1. Success
     2. Success
     3. Success
     4. Success
     5. Success
     6. Success
     7. Success
     8. Success
     9. Success

   INFO [HLS SIM]: The maximum depth reached by any hls::stream() instance in the design is 100

In the output, the test bench has printed

- The source of *incval* was *Internal*
- The *incval* seed was defaulted to 0
- The define seed value, *defval* is 20  -- from *#define DEF_SEED 20*
- The define seed value, *dfxval* is 21  -- from *#define DFX_SEED 21*
- The number of tests was 10

This is an advertisement for the capability of *hlsExe* to modify the parameters. Here,
it is simply changing the number of tests, but it could be any command-line parameter
supported by *csim.exe*. See :ref:`ex7 <ex7-label>` for more ways to effect the
command-line parameters.

ex3 vs ex4
----------
It is worth noting the practical difference between the *#include* method of *ex3*
and the *#define* method of *ex4* to generate multiple variations of the same base
component.

    - The *#include* method is open-ended. Adding more include files that satisfy
      the wildcarding generates new components without touching any code or the
      Project File.

    ..

    - The *#define* often requires cooperation between the values defined in the
      Project File and the use of macro values in the code. This often means
      editing either one of both the Project File and the code to use new values.

      - Except for very simple use cases, it is hard to avoid littering the source
        code with *#if #elif #endif*'s, essentially switching on the macro value.

      - With some imagination, the Project File could read the values from a file.

    ..

    - The `hlsBs Reference Manual <https://slaclab.github.io/ruckus/hlsBs/index.html>`_
      makes a case that while both can accomplish almost all the same goals, the
      *#include* of a file is more flexible and easier to extend.  It also
      encourages an almost compile-time API on how the include file should be
      structured, essentially using the include files akin to a plug-in.

    ..

    - Both have their uses and can be used separately or in combination.

    ..

In this very simple usage, each include file or value defines a new seed
value that is added to a stream. A more sophisticated usage would be to define

   - Constants to set the values of pragmas
   - Provide different implementations of some algorithm

.. _ex5-label:

ex5
---
This example combines ex3's *#include* and ex4's *#define* techniques.
The modifications of the Project File are:

Add to the List of Contributors
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~
Provide both the include file and #define value contributors:

.. code-block:: python

   contributors = Product.Contributors (Product.CtbBuilds ('build',        build),
                                        Product.CtbFpgas  ('fpga',         fpgas),
                                        Product.CtbFiles  ('seed',  stream_seeds),
                                        Product.CtbValues ('def',         values))


Modify the Component Template
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

.. code-block:: python

   cmp_template = Product.CmpTemplate ('cmp',
                                       '{build.id}-{fpga.id}-{seed.name}-{def.id}')

The user should carefully consider the end goal when using multiple
*Product.CtbValues* and *Product.CtbFiles*.

   - Are these orthogonal, *i.e.* should each combination create a new component?

     - If so, multiple *Ctb<xxx>* contributors should be passed to the *Components*

   - Do these act as a coherent set

     - If so, the recommendation is to capture the coherent set of #defines and other
       parameters in a single include file. Include files are intuitive and offer
       fine-grained control of the parameter settings. The file name can be used
       as a descriptive identifier of the purpose, *e.g.* *Low-Resource.hh*,
       *Hi-Performance.hh*.


The configuration file/component creation and the rest follow exactly as in the
previous examples.



.. _ex6-label:

ex6
---
This is just *ex5* where all the defaults have been used.

.. code-block:: python

   # ------------------------------------------------------------------------------
   def get_products(project):

      Product       = project.Product
      code_root     = os.path.join (project.root, '../shared')
      include_path  = os.path.join (code_root,   'include')
      includes      = Product.IncludePaths (root  = None,
                                            paths = include_path)

       defines      = ( Product.IncludeFile (name     = 'STREAM_SEED',
                                             inc_path = '{seed.path}',
                                             rel_path = include_path),

                        Product.DefineValue (name     = 'DEF_SEED',
                                             value    = '{def.value}') )

       tb_srcs  = Product.Sources (root     = code_root,
                                   files    = 'src/streams/StreamsTb.cc',
                                   includes = includes,
                                   defines  = defines)

       syn_srcs = Product.Sources (root     = code_root,
                                   files    = 'src/streams/StreamsHls.cc',
                                   includes = includes,
                                   defines  = None)

       build    = Product.Build   (id         = 'stream',
                                   top        = 'doit',
                                   tb         =  tb_srcs,
                                   syn        =  syn_srcs,
                                   csim_argv  = '--ntests=5',
                                   cosim_argv = '--ntests=10')

       fpgas    = Product.Fpga(None, 'xcku115-flvb2104-2-i', '6',  None)


       stream_seeds = os.path.join (include_path, "seeds", "Seed*.hh")

       values       = ( Product.Value (id = 'D10', value = 10),
                        Product.Value (id = 'D20', value = 20) )

       contributors = Product.Contributors (
                              Product.CtbBuilds('build',        build),
                              Product.CtbFpgas ('fpga',         fpgas),
                              Product.CtbFiles ('seed',  stream_seeds),
                              Product.CtbValues('def',         values))

       # ---------------------------------------------------------
       # Default:
       #   cmpTemplate
       #   cfgTemplate
       # ---------------------------------------------------------
       components   = Product.Components (contributors = contributors)

       # ---------------------------------------------------------
       # Default
       # version = git.tag or git.hash_msg (if a git repo)
       #           '--None--' (if not a git repo)
       # library = None -> 'hls'
       # ---------------------------------------------------------
       package_ip   = Product.Package.Ip(name   = '{cmp.name}',
                                         vendor = 'SLAC')

       # ---------------------------------------------------------
       # Defaulting:
       #  Package.output
       #  Vivado
       #
       # Both can be set to None or omitted
       # ---------------------------------------------------------
       return Product(project    = project,
                      components = components,
                      package    = Product.Package(ip = package_ip))
   # ------------------------------------------------------------------------------


.. _ex7-label:

ex7
---
This example shows how to use **hlsBs** -- **hlsExe** in particular -- to
modify the run-time command line parameters of an existing *csim.exe* without
rebuilding *csim.exe*. This is valuable for multiple reasons:

- Testing corner cases with different input parameters.
- Debugging a specific problem-child data set or parameter setting.
- A formalized testing program which tests the exactly the same *csim.exe*
  against many sets of test vectors.

It aims to overcome Vitis/HLS's rigid method of setting the input parameters
only by modifying the configuration file specification.  When all that is
needed is to run *csim.exe* with a different set of parameters, this not only
bypasses unnecessarily repeating many time-consuming steps, but, because
modifying the *.cfg* and rebuilding could result in a very different image
(perhaps by inadvertently using some *new* code), also helps (but does not
guarantee), that the same *csim.exe* is used.

Techniques
~~~~~~~~~~

There are 3 techniques to modify the input command line parameters at run-time.

.. list-table:: Command Line Parameters - Entry Options
   :header-rows: 1

   * - Technique
     - Use Case
     - Pros
     - Cons
   * - Command line
     - | - Ad-hoc interactive exploration
       | - Scripting a set of commands
     - | - Easy to do
     - | Unless captured in a script, they
       |  - are easily forgotten
       |  - have no formal record/history
   * - Parameter File
     - | - Capture a set of test
       | parameters in an appropriately
       | named file
     - | - Can capture a coherent set
       | of parameters
       |  - e.g. A set of input and
       |         output data files
       | - Permanency, the file persists
       | - File name adds description
     - More formal/overhead
   * - | Environment Variable
     - | - GUI  marginally more flexible
       | - Command line much more
       |   flexible.
     - | - Easy and familiar
     - | An unset environment variable
       | results in mysterious behavior

This was a lot of verbiage, much of it stating the obvious. In practice, usage
is intuitive. Look at the example command lines before despairing.


Precedence
^^^^^^^^^^
These can be used separately or in any combination. If the same parameter is
specified by more than one method or more than one time, the precedence order
from highest to lowest is:

- Explicit specification on the command line or from an explicitly named parameter file
- Parameter file specified by the environment variable **HLSBS_PF**

  - This method is not available when running within the GUI

- Value from the project/configuration file, either an explicit value or an
  environment variable's translated value.

This is basically from the most informal to the most formal -- last
specification wins.

Project File Modification
~~~~~~~~~~~~~~~~~~~~~~~~~
*ex7* is a simple extension of *ex0*, redefining the ``csim_argv`` string as
an environment variable, whose translation is deferred until runtime.

To specify an environment variable or environment variables in strings to be
deferred until runtime for translation, in the Project File:

.. code-block:: python

   csim_argv  = ( '--ntests=' + Product.EnvString.preserve ('NTESTS') +
                 ' --source=ProjectFile')
   cosim_argv = csim_argv

   # or

   # The environment variables must be expressed as ${NTESTS}, not $NTESTS
   csim_argv  = Product.EnvString.preserveAll('--ntests=${NTESTS} --source=ProjectFile')
   cosim_argv = csim_argv

.. note::

   Due to Vitis/HLS mishandling of environment variables, directly using
   *${NTESTS}* does not work. The *preserve* and *preserveAll* methods are
   an unpleasant workaround to this limitation.

The test bench C++ code needs a helper method to do the translation to enable
the same functionality within the GUI as at the command line.

.. code-block:: C++

   #include "hlsHelpers/ExpandEnvs.hh"

   // Within the command line parameters parsing, one needs to translate
   // these modified environment variables
   expanded_string = hlsHelpers::expand_envs (<string>)

Note that *expand_envs* will expand **all** environment variables in *string*.


Environment Variable
~~~~~~~~~~~~~~~~~~~~

This uses the translated value of the *NTESTS* environment variable.

.. code-block:: bash

   # Presumably set previously, possibly in a setup script, set NTESTS
   $ export NTESTS=3
   .
   .
   .
   $ hlsExe streams

   Stream.source = Internal
         .incval =   0
         .defval =   0
          ntests =   3

     0. Success
     1. Success
     2. Success

   INFO [HLS SIM]: The maximum depth reached by any hls::stream() instance in the design is 100

..

See :ref:`Implementation Details <implementation_details-label>` for
a more complete explanation.

.. warning::

   If running *csim.exe* within the GUI, be aware that the translated value of
   any environment variable is the value it had when the GUI was launched.

   It is very easy to forget this and think of its value as it currently is
   in the shell it was launched from. It certainly could have changed since
   the GUI was launched.

   Changing the value of the environment variable does not change the value in
   the GUI. LINUX provides no means to modify the values of environment
   variables in a spawned process, such as the GUI. Only a custom
   Vitis-provided interface in the GUI could modify a value.

   **Bottom Line**: Be wary of using all but the most stable environment
   variables in the configuration file specification when using the GUI.
   They can be used, but know the limitations of the GUI.  Using **hlsRun**,
   **hlsExe**, or **hlsGdb** to run *csim.exe* will behave as expected since
   no spawned process is involved.


Command Line Specification
~~~~~~~~~~~~~~~~~~~~~~~~~~

This has already been demonstrated in :ref:`ex4 <command_line_demo-label>`, but
for completeness.

.. code-block::

   $ hlsExe streams --ntests=6

   Stream.source = Internal
         .incval =   0
         .defval =   0
          ntests =   6

     0. Success
     1. Success
     2. Success
     3. Success
     4. Success
     5. Success

   INFO [HLS SIM]: The maximum depth reached by any hls::stream() instance in the design is 100

Parameters from the configuration file, which includes the
``--ntests=${NTESTS}``, by Vitis conventions, are always presented on the
command line as the first parameters. Therefore, the explicit specification of
``--ntests=6``, being the last specification, overrides the value of the
environment variable NTESTS.


Parameter Files
~~~~~~~~~~~~~~~

A parameter file is simply a means of capturing command line parameters in
a file. It is a direct mimic of Python's *argparse* feature. Functionally,
the result is as if the file has been replaced by its contents.

In this example a file, *NTests8.txt* has been created. It has the single line

.. code-block:: text

   --ntests=8

One can use this in two ways:

- Directly

  .. code-block:: bash

     $ hlsExe streams @ex7/prms/NTests8.txt

- The value of the environment variable **HLSBS_PF**

  .. code-block:: bash

     # Perhaps set in a setup script
     $ export HLSBS_PF=ex7/prms/NTests8.txt
     .
     .
     # ------------------------------------------
     # With HLSBS_PF being defined is as if
     # $ hlsExe streams @HLSBS_PF
     # So saves typing at the expense of clarity
     # ------------------------------------------
     $ hlsExe streams

  ..

When using **HLSBS_PF**, the command line parameters from the parameter file
are the first set of parameters **after** the *\-\-csim_argv* parameters.
Since functionally the *file* is replaced by its contents, this affects
precedence.

  - **HLSBS_PF**

    - Since its parameters appear before any explicit command line parameter
      they will be overridden by any subsequent specification of the same
      parameter.

  - Explicit

    - Since the file can appear anywhere on the command line, the winner
      is whichever is last. This can be either from the parameter file or
      an explicit specification, *i.e.* ``--ntests=9``, whichever is last.

Parameter File Format
^^^^^^^^^^^^^^^^^^^^^
The file format is very simple, perhaps too simple. These are adopted to
maintain full compatibility with *argparse*.

- No blank lines
- No trailing space
- No include mechanism

The first two are annoyances. An include mechanism would allow multiple files to
be bound into a single coherent set. As a workaround:

- Multiple separate parameter files can be specified by

  - Capturing in an environment variable

    .. code-block:: bash

       $ export MyPrms="@FILE1 @FILE2 @FILE3"
       .
       $ hlsExe streams $MyPrms

- A colon-separated list

    .. code-block:: bash

       $ hlsExe streams @FILE1:FILE2:FILE3

  - Using an environment or shell variable with a descriptive name set to the
    colon-separated list adds meaning, particularly when looking
    back at the shell's history.

    .. code-block:: bash

       $ ProblemChild=@ProblemData:ProblemParameters
       .
       .
       .
       $ hlsExe ${ProblemChild}

    This is almost equivalent to the *MyPrms* above, it is just different syntax.

C++ Helper
^^^^^^^^^^

Unlike Python's *argparse*, which natively recognizes parameter files, *getopt* does
not. A helper method is provided to be used in the testbed's C++ code.

.. code-block:: c++

   #include "hlsHelpers/expand_args.hh"
   .
   .

   // Expand any and all parameter files
   hlsHelpers::ExpandArgs cl (argc, argv);

   // Use the expanded argc and argv exactly as the originals
   Parameters  prms (cl.m_argc, cl.m_argv)


.. _implementation_details-label:

Environment Variables - Implementation Details
----------------------------------------------
The *preserve* method converts the string into a form that defers its translation
until runtime. If not converted, it would be translated by ``hlsCfg --create``. In
addition to the *preserve* method there is

-  Product.EnvString.preserveAll

   - This preserves any and all instances of environment variables specified as
     *${<ENV>}*.
   - *e.g.* *csim_argv=${TEST_ROOT}/input.data ${TEST_ROOT}/output.data*

Unfortunately, even if one did pass an environment variable *as is* into the
configuration file, HLS, in its infinite wisdom, will

- Sometimes translate it immediately
- Sometimes preserve it, but then have one of csim, cosim or synthesis reject it

  - It depends on the escaping of special shell characters. It's a mess.

To get around this, the Python method converts the syntax

- from ${ENV}
- to   %ENV%

  - Some will recognize this as the Windows convention
  - Had to pick something.

An option would have been for the **hlsBs** commands to affect translation of
an environment variables. This would have made this process transparent -- no
user code.  However, a stated goal of **hlsBs**
is compatibility with the GUI/IDE. Unfortunately, this means the translation must
occur within (usually) the test bench's C++ code, by a simple method provided by
**hlsBs** to expand all modified forms of the environment variables and get their
values. There is no *hook* routine in the GUI/IDE to do the translation.

Final Word
==========

**hlsBs** will happily accept multiple builds, FPGAs, includes, and
defines combined in any mix. This can produce tens, if not many tens, of
components. The limiting factor is likely the user's capacity to avoid
being overwhelmed.

**hlsBs** has attempted to provide the tools to create, categorize, and track
multiple components, but the burden is still on the user to create a development
roadmap.  For example, it may be that, instead of a single workspace,
multiple workspaces are used in a single package to help separate different
development paths, many of which are exploratory and will not be kept.

Think about your workflow.  If features to assist can be added to **hlsBs**, make
them known. For as much as **hlsBs** was an attempt to simplify the mechanics of
building HLS components, it was also an attempt to help the user implement a
sensible workflow.
